#!/usr/bin/env python3
"""Repo entry point for the skill linter.

The real linter ships inside the reviewing-skills skill so it installs with the
plugin. This wrapper runs it, defaulting to the whole repo.

    python3 tools/lint_skills.py [--strict] [PATH ...]
"""
import os
import runpy
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LINTER = os.path.join(ROOT, "plugins", "skill-craft", "skills", "reviewing-skills", "scripts", "lint_skills.py")

if __name__ == "__main__":
    args = sys.argv[1:]
    if not [a for a in args if not a.startswith("--")]:
        args += [os.path.join(ROOT, "plugins"), os.path.join(ROOT, "templates")]
    sys.argv = [LINTER] + args
    runpy.run_path(LINTER, run_name="__main__")
