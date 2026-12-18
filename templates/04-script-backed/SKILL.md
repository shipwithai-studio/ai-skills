---
name: TODO-skill-name
description: TODO what it does, in the third person. Use when TODO trigger words. (Working example as shipped - renames many files safely from a reviewed plan. Use when the user asks to bulk rename, reorganize or move files.)
---

# TODO Skill title

This template ships as a working example: **safe bulk file renames**. Replace the scripts and steps with your own operation, and keep the shape: **plan → validate → execute → verify**.

Copy this checklist and tick each step:

```text
Progress:
- [ ] 1. Write plan.json
- [ ] 2. Validate the plan (script)
- [ ] 3. Show the plan to the user and get a yes
- [ ] 4. Apply the plan (script)
- [ ] 5. Verify
```

## 1. Write plan.json

Write the intended changes to `plan.json` in the working directory. Do not touch any file yet.

```json
{
  "root": "photos",
  "moves": [
    {"from": "IMG_0001.jpg", "to": "2026-12-01-beach.jpg"}
  ]
}
```

Paths in `moves` are relative to `root`. Use forward slashes.

## 2. Validate the plan

Run (do not read) the validator:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/validate_plan.py plan.json
```

It prints `OK: N moves` or one line per problem. Fix `plan.json` and run it again until it prints `OK`. **Never skip this step.**

## 3. Get a yes

Show the user a short table of the moves (first 20, then a count) and wait for confirmation.

## 4. Apply

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/validate_plan.py plan.json --apply
```

`--apply` re-validates, then renames, then writes `undo.json` so the change can be reversed with the same script.

## 5. Verify

List the root folder and confirm every `to` file exists and no `from` file remains. Tell the user where `undo.json` is.

## Requirements

Python 3.8+, standard library only. `${CLAUDE_SKILL_DIR}` is set by Claude Code; elsewhere use the path to this skill's folder.
