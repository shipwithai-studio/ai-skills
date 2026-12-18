# Skill patterns and file formats

## Contents

- Pattern picker
- Pattern skeletons
- Eval file
- Claude Code-only features
- Install locations

## Pattern picker

| If the task… | Pattern |
| --- | --- |
| is a rule set the user keeps repeating | Instructions only |
| has steps that must not be skipped | Checklist workflow |
| needs lots of background, a slice per task | Reference library |
| has a step that must give the same result every time | Script-backed |
| changes many things at once, or can't be undone | Plan → validate → execute |
| must produce a fixed format | Output template (strict or flexible) |
| depends on a tone or style | 2–3 input → output examples |
| has distinct modes (create vs edit) | Conditional router |

## Pattern skeletons

**Instructions only**

```markdown
---
name: following-api-naming
description: Applies the team's REST naming rules to new endpoints. Use when designing, adding or reviewing API routes.
---
# API naming
- Plural nouns for collections: /orders, not /order
- ...
```

**Checklist workflow**

````markdown
Copy this checklist and tick each step:
```text
- [ ] 1. Gather inputs
- [ ] 2. Draft
- [ ] 3. Check against the quality bar
- [ ] 4. Fix and re-check until every item passes
- [ ] 5. Deliver
```
````

**Reference library**

```markdown
- **Billing** (invoices, refunds): see [references/billing.md](references/billing.md)
- **Accounts** (signup, SSO): see [references/accounts.md](references/accounts.md)
Search without reading everything: grep -n -i "term" references/*.md
```

**Script-backed / plan → validate → execute**

```markdown
1. Write the plan to plan.json. Change nothing yet.
2. Run: python3 scripts/validate.py plan.json  - fix and rerun until it prints OK.
3. Show the plan, get a yes.
4. Run: python3 scripts/validate.py plan.json --apply
5. Verify the result.
```

Scripts: standard library where possible, list any dependency, handle errors with a specific message, comment every constant.

## Eval file

One JSON file per scenario in `evals/`:

```json
{
  "skills": ["skill-name"],
  "query": "What a real user would type",
  "files": ["fixtures/input.ext"],
  "should_trigger": true,
  "expected_behavior": [
    "Concrete, checkable behavior one",
    "Concrete, checkable behavior two"
  ]
}
```

Use `"should_trigger": false` for the near-miss prompt.

## Claude Code-only features

These keys make the skill fail to upload on claude.ai and the API.

| Key | Effect |
| --- | --- |
| `disable-model-invocation: true` | Manual only, run as `/name`. Use for side effects |
| `user-invocable: false` | Hidden from `/` menu; background knowledge |
| `argument-hint: "[x]"` | Autocomplete hint |
| `context: fork`, `agent: Explore` | Runs in a subagent with its own context |
| `allowed-tools` | Skip permission prompts for listed tools (portable but experimental) |
| `paths: ["src/**/*.ts"]` | Activate on matching files |

In the body: `$ARGUMENTS`, `$0`, `$1` for arguments; a `!` followed by a backtick-quoted command runs before the skill loads and inserts its output; `${CLAUDE_SKILL_DIR}` is the skill's own folder.

## Install locations

| Where | Path |
| --- | --- |
| Claude Code, personal | `~/.claude/skills/<name>/SKILL.md` |
| Claude Code, project | `.claude/skills/<name>/SKILL.md` |
| Plugin | `<plugin>/skills/<name>/SKILL.md`, run as `/<plugin>:<name>` |
| claude.ai | Upload a zip of the folder in Skills settings |
