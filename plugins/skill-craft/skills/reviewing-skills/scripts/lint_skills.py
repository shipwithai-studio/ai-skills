#!/usr/bin/env python3
"""Lint Agent Skills against the spec and best-practice rules.

Usage:
    lint_skills.py PATH [PATH ...]   # a skill folder, or any folder containing skills
    lint_skills.py --strict PATH     # treat warnings as errors

Finds every SKILL.md under each PATH and prints one line per finding:
    ERROR   path/SKILL.md  rule-id  message
    WARN    path/SKILL.md  rule-id  message
Exit code: 0 clean (warnings allowed), 1 errors found, 2 bad usage.

Standard library only, so it runs anywhere Python 3.8+ does.

Rules come from https://agentskills.io/specification and
https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
Template folders whose name or description still contain "TODO" skip the
name/description checks so the templates themselves pass.
"""
import os
import re
import sys

# Limits from the Agent Skills specification.
NAME_MAX = 64
DESCRIPTION_MAX = 1024
COMPATIBILITY_MAX = 500
# "Keep the SKILL.md body under 500 lines" - spec and Anthropic guide.
BODY_MAX_LINES = 500
# Below this a description almost never says both what and when.
DESCRIPTION_MIN_USEFUL = 40
# Anthropic: reference files over 100 lines should start with a contents list.
REFERENCE_TOC_LINES = 100

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
RESERVED = ("anthropic", "claude")
PORTABLE_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
CLAUDE_CODE_KEYS = {
    "when_to_use", "argument-hint", "arguments", "disable-model-invocation",
    "user-invocable", "disallowed-tools", "model", "effort", "context", "agent",
    "background", "hooks", "paths", "shell", "version",
}
FIRST_SECOND_PERSON = re.compile(r"\b(I|I'm|I'll|me|my|you|your|you're)\b")
WHEN_CLAUSE = re.compile(r"\b(use (it |this )?(when|for|to|if|whenever|before|after)|when (the )?user|run only when|trigger)", re.I)
XML_TAG = re.compile(r"<[A-Za-z/][^>]*>")
MD_LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")


def parse_front_matter(text):
    """Return (dict of top-level keys -> raw string value, body, error)."""
    if not text.startswith("---"):
        return None, text, "SKILL.md must start with '---' YAML front matter"
    end = text.find("\n---", 3)
    if end == -1:
        return None, text, "front matter is not closed with '---'"
    raw = text[3:end].strip("\n")
    body = text[end + 4:].lstrip("\n")
    fm, key = {}, None
    for line in raw.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m and not line.startswith((" ", "\t")):
            key = m.group(1)
            fm[key] = m.group(2).strip()
        elif key is not None:
            fm[key] = (fm[key] + " " + line.strip()).strip()
    for k, v in fm.items():
        if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
            fm[k] = v[1:-1]
    return fm, body, None


def lint_skill(skill_md, findings):
    folder = os.path.dirname(skill_md)
    folder_name = os.path.basename(os.path.abspath(folder))

    def add(level, rule, msg):
        findings.append((level, skill_md, rule, msg))

    with open(skill_md, encoding="utf-8") as f:
        text = f.read()
    fm, body, err = parse_front_matter(text)
    if err:
        add("ERROR", "front-matter", err)
        return

    name = fm.get("name", "")
    desc = fm.get("description", "")
    is_template = "TODO" in name or "TODO" in desc

    if not is_template:
        if not name:
            add("ERROR", "name-required", "missing 'name'")
        else:
            if len(name) > NAME_MAX:
                add("ERROR", "name-length", f"name is {len(name)} chars (max {NAME_MAX})")
            if not NAME_RE.match(name):
                add("ERROR", "name-format", f"'{name}': use lowercase a-z, 0-9 and single hyphens, not at the start or end")
            if name != folder_name:
                add("ERROR", "name-matches-folder", f"name '{name}' must match folder '{folder_name}'")
            for word in RESERVED:
                if word in name:
                    add("ERROR", "name-reserved", f"name must not contain reserved word '{word}'")
        if not desc:
            add("ERROR", "description-required", "missing 'description'")
        else:
            if len(desc) > DESCRIPTION_MAX:
                add("ERROR", "description-length", f"description is {len(desc)} chars (max {DESCRIPTION_MAX})")
            if len(desc) < DESCRIPTION_MIN_USEFUL:
                add("ERROR", "description-vague", f"description is only {len(desc)} chars; say what it does AND when to use it")
            if FIRST_SECOND_PERSON.search(desc):
                add("ERROR", "description-third-person", "write the description in the third person (no I/you/your)")
            if not WHEN_CLAUSE.search(desc):
                add("WARN", "description-when", "add a 'Use when ...' clause so the agent knows when to load it")
    for key in ("name", "description"):
        if XML_TAG.search(fm.get(key, "")):
            add("ERROR", "no-xml", f"'{key}' must not contain XML tags")
    if "compatibility" in fm and len(fm["compatibility"]) > COMPATIBILITY_MAX:
        add("ERROR", "compatibility-length", f"compatibility is over {COMPATIBILITY_MAX} chars")

    unknown = set(fm) - PORTABLE_KEYS - CLAUDE_CODE_KEYS
    for k in sorted(unknown):
        add("WARN", "unknown-key", f"unknown front matter key '{k}'")
    cc_only = sorted(set(fm) & CLAUDE_CODE_KEYS)
    if cc_only:
        add("INFO", "claude-code-only", f"uses Claude Code-only keys {cc_only}; claude.ai and the API will reject this skill")

    lines = body.count("\n") + 1
    if lines > BODY_MAX_LINES:
        add("ERROR", "body-length", f"body is {lines} lines (keep under {BODY_MAX_LINES}; move detail to references/)")

    prose = strip_code(body)
    for m in MD_LINK.finditer(prose):
        target = m.group(1)
        if "://" in target or target.startswith("mailto:"):
            continue
        if "\\" in target:
            add("ERROR", "forward-slashes", f"link '{target}' uses backslashes")
            continue
        path = os.path.normpath(os.path.join(folder, target))
        if not os.path.exists(path):
            add("ERROR", "broken-link", f"link target '{target}' does not exist")
        elif path.endswith(".md"):
            lint_reference(path, folder, add)
    for m in re.finditer(r"(?<![\w\\])((?:scripts|references|assets)\\[\w.\\-]+)", body):
        add("ERROR", "forward-slashes", f"path '{m.group(1)}' uses backslashes")


def strip_code(text):
    """Drop fenced code blocks so example links inside them are not checked."""
    return re.sub(r"^(```|~~~).*?^\1", "", text, flags=re.S | re.M)


def lint_reference(path, folder, add):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    rel = os.path.relpath(path, folder)
    for m in MD_LINK.finditer(strip_code(text)):
        target = m.group(1)
        if "://" not in target and target.endswith(".md"):
            add("WARN", "nested-reference", f"{rel} links to {target}; link every reference directly from SKILL.md")
    n = text.count("\n") + 1
    if n > REFERENCE_TOC_LINES and not re.search(r"^#+\s*(contents|table of contents)", text, re.I | re.M):
        add("WARN", "reference-toc", f"{rel} is {n} lines; add a 'Contents' list at the top")


def find_skills(path):
    if os.path.isfile(path) and os.path.basename(path) == "SKILL.md":
        yield path
        return
    for dirpath, dirnames, filenames in os.walk(path):
        dirnames[:] = [d for d in dirnames if not d.startswith(".") and d != "node_modules"]
        if "SKILL.md" in filenames:
            yield os.path.join(dirpath, "SKILL.md")


def main(argv):
    strict = "--strict" in argv
    paths = [a for a in argv[1:] if not a.startswith("--")]
    if not paths:
        print(__doc__)
        return 2
    findings, count = [], 0
    for p in paths:
        if not os.path.exists(p):
            print(f"ERROR   {p}  path-missing  no such file or folder")
            return 2
        for skill in sorted(find_skills(p)):
            count += 1
            lint_skill(skill, findings)
    for level, path, rule, msg in findings:
        print(f"{level:<7} {path}  {rule}  {msg}")
    errors = sum(1 for f in findings if f[0] == "ERROR" or (strict and f[0] == "WARN"))
    warns = sum(1 for f in findings if f[0] == "WARN")
    print(f"\n{count} skill(s) checked: {errors} error(s), {warns} warning(s)")
    if count == 0:
        print("No SKILL.md found. Point this at a skill folder or a folder of skills.")
        return 1
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
