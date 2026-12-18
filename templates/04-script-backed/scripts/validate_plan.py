#!/usr/bin/env python3
"""Validate (and optionally apply) a bulk-rename plan.

Usage:
    validate_plan.py plan.json            # validate only
    validate_plan.py plan.json --apply    # validate, rename, write undo.json

Plan format:
    {"root": "folder", "moves": [{"from": "a.txt", "to": "b.txt"}, ...]}

The script handles its own errors and prints one actionable line per problem,
so the agent can fix the plan without guessing ("solve, don't defer").
"""
import json
import os
import sys

# Refuse plans larger than this without splitting. Large batches are where a
# single wrong pattern does the most damage, and 500 is still a full folder.
MAX_MOVES = 500


def load_plan(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f), []
    except FileNotFoundError:
        return None, [f"Plan file not found: {path}. Write the plan first (step 1)."]
    except json.JSONDecodeError as e:
        return None, [f"plan.json is not valid JSON: line {e.lineno} col {e.colno}: {e.msg}"]


def validate(plan):
    problems = []
    if not isinstance(plan, dict):
        return ["Top level must be an object with 'root' and 'moves'."]
    root = plan.get("root")
    moves = plan.get("moves")
    if not isinstance(root, str) or not root:
        problems.append("Missing 'root': the folder the moves are relative to.")
    elif not os.path.isdir(root):
        problems.append(f"root '{root}' is not a folder. Folders here: {sorted(d for d in os.listdir('.') if os.path.isdir(d))[:10]}")
    if not isinstance(moves, list) or not moves:
        problems.append("'moves' must be a non-empty list of {\"from\", \"to\"} objects.")
        return problems
    if len(moves) > MAX_MOVES:
        problems.append(f"{len(moves)} moves is over the {MAX_MOVES} limit. Split into several plans.")
    if problems:
        return problems

    sources, targets = set(), set()
    for i, m in enumerate(moves):
        where = f"moves[{i}]"
        if not isinstance(m, dict) or "from" not in m or "to" not in m:
            problems.append(f"{where}: needs both 'from' and 'to'.")
            continue
        src, dst = m["from"], m["to"]
        for label, p in (("from", src), ("to", dst)):
            if "\\" in p:
                problems.append(f"{where}.{label}: use forward slashes, got '{p}'.")
            if p.startswith("/") or ".." in p.split("/"):
                problems.append(f"{where}.{label}: '{p}' leaves root. Use a path inside '{root}'.")
        if not os.path.exists(os.path.join(root, src)):
            problems.append(f"{where}.from: '{src}' does not exist in '{root}'.")
        if src in sources:
            problems.append(f"{where}.from: '{src}' is moved twice.")
        if dst in targets:
            problems.append(f"{where}.to: two files would both become '{dst}'.")
        if os.path.exists(os.path.join(root, dst)) and dst not in {x.get('from') for x in moves if isinstance(x, dict)}:
            problems.append(f"{where}.to: '{dst}' already exists and would be overwritten.")
        sources.add(src)
        targets.add(dst)
    return problems


def apply(plan):
    root = plan["root"]
    # Two-phase rename through temporary names so swaps (a->b, b->a) work.
    temp = []
    for i, m in enumerate(plan["moves"]):
        t = os.path.join(root, f".rename-tmp-{i}")
        os.rename(os.path.join(root, m["from"]), t)
        temp.append((t, m))
    for t, m in temp:
        dst = os.path.join(root, m["to"])
        os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
        os.rename(t, dst)
    undo = {"root": root, "moves": [{"from": m["to"], "to": m["from"]} for m in plan["moves"]]}
    with open("undo.json", "w", encoding="utf-8") as f:
        json.dump(undo, f, indent=2)


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    plan, problems = load_plan(argv[1])
    if not problems:
        problems = validate(plan)
    if problems:
        print(f"FAILED: {len(problems)} problem(s)")
        for p in problems:
            print(f"- {p}")
        return 1
    print(f"OK: {len(plan['moves'])} moves")
    if "--apply" in argv:
        apply(plan)
        print("Applied. Reverse with: validate_plan.py undo.json --apply")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
