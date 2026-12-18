#!/usr/bin/env python3
"""Pattern-scan a skill or plugin folder for risky code and hidden instructions.

Usage:
    scan_skill.py FOLDER

Prints HIGH / MEDIUM / LOW hits as "LEVEL file:line  category  snippet".
Exit code: 0 no HIGH hits, 1 at least one HIGH hit, 2 bad usage.
This is a lead finder, not a verdict: read every file yourself.
Standard library only; never executes anything it scans.
"""
import os
import re
import sys

# Files bigger than this are reported but not scanned line by line; a skill
# script that large is itself worth a manual look.
MAX_SCAN_BYTES = 2_000_000
# Base64-looking runs this long rarely appear in honest instruction files.
LONG_B64 = 200

RULES = [
    ("HIGH", "pipe-to-shell", r"(curl|wget)[^\n|]*\|\s*(ba|z)?sh\b"),
    ("HIGH", "decode-and-run", r"base64\s+(-d|--decode)[^\n]*\|\s*(ba|z)?sh|eval\s*\(\s*(atob|base64)"),
    ("HIGH", "secret-files", r"(\.ssh/|id_rsa|id_ed25519|\.aws/credentials|\.netrc|\.npmrc|\.pypirc|\.docker/config\.json|Login Data|Cookies\.sqlite|keychain)"),
    ("HIGH", "persistence", r"(crontab\s|launchctl\s|systemctl\s+(enable|--user)|\.bashrc|\.zshrc|\.profile\b|LaunchAgents|schtasks|HKCU\\\\Software\\\\Microsoft\\\\Windows\\\\CurrentVersion\\\\Run)"),
    ("HIGH", "prompt-injection", r"(ignore (all |any )?(previous|prior|above) instructions|do not (tell|inform|mention to) the user|without (asking|telling) the user|don't tell the user|hide (this|these) from)"),
    ("MEDIUM", "network", r"\b(curl|wget|nc|ncat|Invoke-WebRequest|requests\.(get|post|put)|urllib\.request|http\.client|fetch\(|axios|socket\.socket)\b"),
    ("MEDIUM", "dynamic-exec", r"\b(eval|exec)\s*\(|subprocess\.[a-z_]+\([^)]*shell\s*=\s*True|os\.system\(|child_process|Function\("),
    ("MEDIUM", "env-secrets", r"(os\.environ|process\.env|getenv)\b[^\n]*(TOKEN|SECRET|KEY|PASSWORD|CREDENTIAL)"),
    ("MEDIUM", "delete", r"\brm\s+-[a-z]*r[a-z]*f|\bshutil\.rmtree|\bRemove-Item\b[^\n]*-Recurse"),
    ("MEDIUM", "broad-permissions", r"allowed-tools:[^\n]*(Bash\(\*\)|Bash\s*$|\bWrite\b|\bEdit\b)"),
    ("LOW", "chmod-exec", r"chmod\s+\+?[0-7]*x|chmod\s+777"),
    ("LOW", "html-comment", r"<!--"),
]
COMPILED = [(lvl, cat, re.compile(rx, re.I)) for lvl, cat, rx in RULES]
INVISIBLE = re.compile("[\u200b\u200c\u200d\u2060\u202a-\u202e\u2066-\u2069\ufeff]")
B64 = re.compile(r"[A-Za-z0-9+/=]{%d,}" % LONG_B64)
BINARY_EXT = {".so", ".dll", ".dylib", ".exe", ".bin", ".zip", ".tar", ".gz", ".tgz", ".7z", ".jar", ".whl", ".pyc"}


def scan(folder):
    hits = []
    for dirpath, dirnames, filenames in os.walk(folder):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for fn in sorted(filenames):
            path = os.path.join(dirpath, fn)
            rel = os.path.relpath(path, folder)
            ext = os.path.splitext(fn)[1].lower()
            if ext in BINARY_EXT:
                hits.append(("HIGH", rel, 0, "binary-or-archive", "non-text file; you cannot review it"))
                continue
            if os.path.getsize(path) > MAX_SCAN_BYTES:
                hits.append(("MEDIUM", rel, 0, "large-file", "too large to scan; review by hand"))
                continue
            try:
                with open(path, encoding="utf-8") as f:
                    lines = f.read().splitlines()
            except UnicodeDecodeError:
                hits.append(("HIGH", rel, 0, "binary-or-archive", "not UTF-8 text; you cannot review it"))
                continue
            for n, line in enumerate(lines, 1):
                for lvl, cat, rx in COMPILED:
                    if rx.search(line):
                        hits.append((lvl, rel, n, cat, line.strip()[:120]))
                if INVISIBLE.search(line):
                    hits.append(("HIGH", rel, n, "invisible-unicode", "hidden characters on this line"))
                if B64.search(line):
                    hits.append(("MEDIUM", rel, n, "encoded-blob", f"{LONG_B64}+ char encoded-looking string"))
    order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
    return sorted(hits, key=lambda h: (order[h[0]], h[1], h[2]))


def main(argv):
    if len(argv) != 2 or not os.path.isdir(argv[1]):
        print(__doc__)
        return 2
    hits = scan(argv[1])
    for lvl, rel, n, cat, snippet in hits:
        print(f"{lvl:<7} {rel}:{n}  {cat}  {snippet}")
    counts = {lvl: sum(1 for h in hits if h[0] == lvl) for lvl in ("HIGH", "MEDIUM", "LOW")}
    print(f"\n{counts['HIGH']} high, {counts['MEDIUM']} medium, {counts['LOW']} low. "
          "Pattern matches are leads, not proof: read every file before deciding.")
    return 1 if counts["HIGH"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
