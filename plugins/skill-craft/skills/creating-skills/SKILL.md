---
name: creating-skills
description: Turns a repeated workflow, prompt or team convention into a well-structured Agent Skill (SKILL.md plus optional references and scripts), following the Agent Skills spec and authoring best practices. Use when the user asks to create, write, scaffold or package a skill, or says they keep repeating the same instructions to the AI.
license: MIT
---

# Creating skills

Copy this checklist and tick each step:

```text
Progress:
- [ ] 1. Pin down the job and the trigger
- [ ] 2. Write three test prompts
- [ ] 3. Pick a pattern
- [ ] 4. Write the description
- [ ] 5. Write the body
- [ ] 6. Lint and fix
- [ ] 7. Test with the three prompts
```

## 1. Pin down the job and the trigger

Ask, only if the conversation doesn't already say:

- What one job should the skill do? (One job per skill. If there are two, make two skills.)
- What would a user type when they need it? Collect their real words.
- What does the model get wrong today without it? That gap is the only thing worth writing down.
- Will it have side effects (deploy, send, delete)? Then it must be manual-only.
- Where will it run: Claude Code only, or also claude.ai and the API?

If the user just did the task with you in this conversation, mine it: the corrections and context they gave you are the skill.

## 2. Write three test prompts

Before writing the skill, write three prompts a user would really send: two that should load the skill, one near-miss that should not. Save them to `evals/` in the format in [references/patterns.md](references/patterns.md#eval-file).

## 3. Pick a pattern

Read [references/patterns.md](references/patterns.md) and pick the smallest pattern that closes the gap: instructions only, checklist workflow, reference library, script-backed, or plan-validate-execute. Default to instructions only.

## 4. Write the description

This is the trigger; get it right first.

- Third person: "Generates…", "Reviews…". Never "I" or "you".
- Sentence 1: what it does, with concrete nouns (file types, tools).
- Sentence 2: "Use when …" with the user's real words from step 1.
- 1–1,024 characters, no XML tags.

## 5. Write the body

- Folder name = `name` = lowercase-hyphenated, gerund form preferred (`writing-release-notes`). No `claude` or `anthropic`.
- Only include what the model could not know. Cut explanations of basics.
- Keep `SKILL.md` under 500 lines. Move detail to `references/<topic>.md`, each linked **directly** from `SKILL.md`.
- One default method plus one escape hatch, never a menu.
- Fragile step? Give the exact command. Judgment call? Give principles.
- Multi-step? Add a copyable checklist and a validate → fix → re-validate loop.
- Deterministic work goes in `scripts/` that handle their own errors; say "Run" vs "Read".
- Forward slashes in every path. No dates that will go stale.
- Portable skills use only `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`. For Claude Code-only features (manual `/command`, `$ARGUMENTS`, forked subagent) see the Claude Code section of [references/patterns.md](references/patterns.md#claude-code-only-features).

## 6. Lint and fix

If the `reviewing-skills` skill is installed, run its linter:

```bash
python3 <path-to-reviewing-skills>/scripts/lint_skills.py <new-skill-folder>
```

Fix every ERROR and rerun until clean. Otherwise check the rules in step 5 by hand.

## 7. Test

Run each prompt from step 2 in a **fresh** session with the skill installed. If a should-load prompt doesn't load it, fix the description. If the near-miss loads it, narrow the description. If it loads but does the job badly, fix the body. Then tell the user where the skill is and how to install it:

- Claude Code, all projects: `~/.claude/skills/<name>/`
- Claude Code, one project: `.claude/skills/<name>/`
- claude.ai: zip the folder and upload it in Skills settings
