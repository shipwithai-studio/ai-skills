# Skill pattern catalog

Eight patterns cover almost every skill. Each has a template you can copy. Patterns combine: a script-backed skill usually has a checklist too.

## Contents

- [Instructions only](#1-instructions-only)
- [Checklist workflow](#2-checklist-workflow)
- [Reference library](#3-reference-library)
- [Script-backed](#4-script-backed)
- [Plan, validate, execute](#5-plan-validate-execute)
- [Output template](#6-output-template)
- [Examples (few-shot)](#7-examples-few-shot)
- [Conditional router](#8-conditional-router)
- [Choosing a pattern](#choosing-a-pattern)

---

## 1. Instructions only

**Shape:** `SKILL.md` alone, under 100 lines.
**Use for:** house style, naming rules, a team convention the model can't guess.
**Template:** [`01-minimal`](../templates/01-minimal/)

The cheapest skill there is. If you keep pasting the same paragraph into chats, it belongs here.

## 2. Checklist workflow

**Shape:** numbered steps plus a copyable checklist the agent ticks off.
**Use for:** multi-step jobs where a skipped step causes real damage (releases, migrations, research with citations).
**Template:** [`02-checklist-workflow`](../templates/02-checklist-workflow/)

```text
Task progress:
- [ ] 1. Gather inputs
- [ ] 2. Draft
- [ ] 3. Validate against the checklist
- [ ] 4. Fix and re-validate
- [ ] 5. Deliver
```

## 3. Reference library

**Shape:** short `SKILL.md` that routes to `references/<domain>.md`.
**Use for:** large knowledge (schemas, API docs, brand guides) where each task needs only a slice.
**Template:** [`03-reference-library`](../templates/03-reference-library/)

Link every reference directly from `SKILL.md`, never from another reference. Add a `grep` hint so the agent can jump straight to a term.

## 4. Script-backed

**Shape:** `SKILL.md` + `scripts/` that the agent **runs**.
**Use for:** anything deterministic: parsing, converting, validating, calling an API the same way every time.
**Template:** [`04-script-backed`](../templates/04-script-backed/)

Only the script's output enters context, so a 500-line script costs a few tokens of output instead of 500 lines of code.

## 5. Plan, validate, execute

**Shape:** the agent writes a plan file (JSON/YAML), a script validates it, then a second script applies it.
**Use for:** batch or destructive changes (renaming 200 files, updating 50 form fields, bulk tickets).
**Template:** [`04-script-backed`](../templates/04-script-backed/) shows the validate step.

Mistakes are caught while they are still a text file.

## 6. Output template

**Shape:** a fenced template marked either "ALWAYS use this exact structure" (strict) or "a sensible default; adapt as needed" (flexible).
**Use for:** reports, PR descriptions, API payloads.
**Example:** [`writing-pr-descriptions`](../plugins/dev-essentials/skills/writing-pr-descriptions/SKILL.md)

## 7. Examples (few-shot)

**Shape:** two or three input → output pairs.
**Use for:** tone and format that is easier to show than describe.
**Example:** [`writing-commit-messages`](../plugins/dev-essentials/skills/writing-commit-messages/SKILL.md)

## 8. Conditional router

**Shape:** "Creating new? → section A. Editing existing? → section B." Large branches move to their own reference files.
**Use for:** skills that cover two or three distinct modes of one tool.

---

## Choosing a pattern

| If the task… | Start with |
| --- | --- |
| is a rule set you keep repeating | Instructions only |
| has steps that must not be skipped | Checklist workflow |
| needs lots of background, a slice at a time | Reference library |
| has a step that must give the same result every time | Script-backed |
| changes many things at once, or can't be undone | Plan, validate, execute |
| must produce a fixed format | Output template |
| depends on a tone or style | Examples |
| has distinct modes | Conditional router |

Claude Code adds two run modes on top of any pattern: **manual command** (`disable-model-invocation: true`, see [`05-manual-command`](../templates/05-manual-command/)) and **forked subagent** (`context: fork`, see [`06-forked-research`](../templates/06-forked-research/)).

Patterns adapted from Anthropic's *Skill authoring best practices*: <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>
