---
name: reviewing-skills
description: Reviews an Agent Skill (a folder with SKILL.md) against the Agent Skills spec and authoring best practices, runs a bundled linter, scores it, and fixes the problems it finds. Use when the user asks to review, audit, improve, lint or debug a skill, or says a skill is not triggering or loads at the wrong time.
license: MIT
---

# Reviewing skills

Copy this checklist and tick each step:

```text
Progress:
- [ ] 1. Run the linter
- [ ] 2. Review what the linter can't see
- [ ] 3. Report the score and findings
- [ ] 4. Fix (if the user wants fixes) and re-lint
```

## 1. Run the linter

Run (do not read) the bundled linter on the skill folder or a folder of skills:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/lint_skills.py <skill-folder>
```

Outside Claude Code, use the path to this skill's folder instead of `${CLAUDE_SKILL_DIR}`. It needs only Python 3.8+.

Each line is `LEVEL path rule message`. ERROR breaks the spec or a hard rule; WARN is a best-practice miss; INFO is a note (for example, Claude Code-only keys that claude.ai will reject).

## 2. Review what the linter can't see

Read `SKILL.md` and every file it links. Score each item 0 (missing), 1 (partly) or 2 (solid):

| # | Check |
| --- | --- |
| 1 | Description says what **and** when, with words a user would type |
| 2 | One job; would not fire on unrelated tasks |
| 3 | No explanations of things the model already knows |
| 4 | Detail lives in `references/`, linked one level deep |
| 5 | Freedom matches fragility: exact commands for fragile steps, principles for judgment calls |
| 6 | One default method, not a menu |
| 7 | Multi-step work has a checklist; quality-critical work has a validate → fix loop |
| 8 | Scripts handle their own errors, constants are explained, dependencies listed, run vs read is clear |
| 9 | Concrete examples (input → output) where style matters |
| 10 | Consistent terms; no dates that will go stale |
| 11 | Side-effect skills are manual-only (`disable-model-invocation: true`) |
| 12 | Has test prompts (an `evals/` folder or equivalent) |

Skip items that don't apply (e.g. 8 for a skill with no scripts) and score out of the rest.

## 3. Report

Lead with the score and the single most important fix. Then:

```markdown
**Score:** N / M  ·  Linter: X errors, Y warnings

**Fix first:** [the one change with the biggest effect, usually the description]

| Check | Score | Finding | Suggested fix |
| --- | --- | --- | --- |
| ... | ... | ... | ... |
```

For a skill that doesn't trigger, the cause is almost always the description: quote it and propose a rewrite.

## 4. Fix

If the user asks for fixes, edit the files, rerun the linter, and repeat until it prints `0 error(s)`. Show a short before → after of the description if you changed it.
