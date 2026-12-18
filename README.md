# AI Skills Workspace

**Copy-paste templates, proven patterns and best practices for building Agent Skills, plus ready-to-install skills.**

Agent Skills are folders of instructions, scripts and reference files that an AI agent loads only when a task needs them. One `SKILL.md` can turn a prompt you keep retyping into a reusable, shareable capability. Skills follow an open format ([agentskills.io](https://agentskills.io/specification)) and work in Claude Code, claude.ai and the Claude API, and in other agents that adopt the format.

> New here? Read [What a skill is, in 2 minutes](#what-a-skill-is-in-2-minutes), then copy a template from [`templates/`](templates/).

---

## Install the skills in one command

This repo is also a Claude Code plugin marketplace. In a terminal:

```bash
claude plugin marketplace add shipwithai-studio/ai-skills
claude plugin install skill-craft@shipwithai-skills
claude plugin install dev-essentials@shipwithai-skills
```

Or from inside a Claude Code session: `/plugin marketplace add shipwithai-studio/ai-skills`, then pick the plugins in `/plugin`.

Prefer to copy one skill by hand? Copy its folder into `~/.claude/skills/` (all your projects) or `.claude/skills/` (one project). On claude.ai, zip the skill folder and upload it in the Skills section of your settings.

## What's inside

| Folder | What you get |
| --- | --- |
| [`templates/`](templates/) | Six starter skills, from a 10-line minimal skill to a script-backed workflow. Copy, rename, fill in. |
| [`docs/`](docs/) | Best practices, a pattern catalog, anti-patterns, how to test a skill, and how to vet skills you download. |
| [`plugins/skill-craft/`](plugins/skill-craft/) | Skills that help you write, review and security-check other skills. |
| [`plugins/dev-essentials/`](plugins/dev-essentials/) | Everyday developer skills: commit messages and pull request descriptions. |
| [`tools/lint_skills.py`](tools/lint_skills.py) | A zero-dependency linter that checks every skill against the spec and the best-practice rules. Runs in CI on every push. |

### Skill catalog

| Skill | Plugin | Use it to |
| --- | --- | --- |
| [`creating-skills`](plugins/skill-craft/skills/creating-skills/SKILL.md) | skill-craft | Turn a workflow you keep repeating into a well-structured skill |
| [`reviewing-skills`](plugins/skill-craft/skills/reviewing-skills/SKILL.md) | skill-craft | Score a skill against the best-practice checklist and fix it |
| [`vetting-third-party-skills`](plugins/skill-craft/skills/vetting-third-party-skills/SKILL.md) | skill-craft | Check a downloaded skill for risky scripts and hidden instructions before you install it |
| [`writing-commit-messages`](plugins/dev-essentials/skills/writing-commit-messages/SKILL.md) | dev-essentials | Write Conventional Commits messages from the staged diff |
| [`writing-pr-descriptions`](plugins/dev-essentials/skills/writing-pr-descriptions/SKILL.md) | dev-essentials | Draft a reviewer-friendly PR description from the branch diff |

### Templates

| Template | Pattern | Best for |
| --- | --- | --- |
| [`01-minimal`](templates/01-minimal/) | Instructions only | A short rule set or style guide |
| [`02-checklist-workflow`](templates/02-checklist-workflow/) | Step checklist + feedback loop | Multi-step tasks where skipping a step hurts |
| [`03-reference-library`](templates/03-reference-library/) | Progressive disclosure by domain | Lots of reference material, only some needed per task |
| [`04-script-backed`](templates/04-script-backed/) | Plan → validate → execute with a bundled script | Fragile or repeatable operations |
| [`05-manual-command`](templates/05-manual-command/) | Slash command with `$ARGUMENTS`, no auto-trigger | Actions you only want to run on purpose (deploys, releases) |
| [`06-forked-research`](templates/06-forked-research/) | Runs in a forked subagent | Heavy research that would flood your main context |

## What a skill is, in 2 minutes

![How a skill loads: name and description always, SKILL.md when relevant, files only when needed](docs/assets/progressive-disclosure.svg)

A skill is a folder with one required file:

```text
my-skill/
├── SKILL.md        # required: YAML front matter + instructions
├── references/     # optional: docs the agent reads only when needed
├── scripts/        # optional: code the agent runs (output only enters context)
└── assets/         # optional: templates, schemas, images
```

```markdown
---
name: my-skill
description: Does X. Use when the user asks for Y or mentions Z.
---

# My skill

Step-by-step instructions the agent follows once the skill is loaded.
```

Skills load in three stages, which is why you can install many of them without slowing the agent down ([spec](https://agentskills.io/specification#progressive-disclosure)):

1. **Name and description** (about 100 tokens per skill) are always visible to the agent.
2. **The `SKILL.md` body** loads only when the description matches the task. Keep it under 500 lines.
3. **Bundled files** load only when the instructions point to them. Scripts run without their source entering context.

So the **description is the trigger**. If it is vague, the skill never fires. Read [docs/best-practices.md](docs/best-practices.md) next.

## The 10 rules we follow

1. The description says **what** the skill does **and when** to use it, in the third person, with the words a user would actually type.
2. Assume the model is already smart. Only write what it could not know.
3. Keep `SKILL.md` under 500 lines; move detail into `references/`, one level deep.
4. Match freedom to fragility: loose guidance for judgment calls, exact commands for fragile steps.
5. Give one default way to do a thing, with an escape hatch, not five options.
6. For multi-step work, give a checklist the agent copies and ticks off.
7. Close the loop: validate → fix → validate again before finishing.
8. Put deterministic work in scripts that handle their own errors.
9. Write three test prompts before you write the skill, and test on every model you use.
10. Treat a downloaded skill like a dependency: read every script before you install it.

Each rule is explained, with sources, in [docs/best-practices.md](docs/best-practices.md).

## Lint your own skills

```bash
python3 tools/lint_skills.py path/to/skills-folder
```

It checks the spec rules (name format, matching folder name, description length, no XML tags) and the best-practice rules (third-person description with a "when to use" clause, body under 500 lines, no Windows paths, references one level deep, no reserved words). It exits non-zero on errors, so you can drop it into CI.

## Contributing

Ideas, fixes and new skills are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Sources

- Agent Skills specification: <https://agentskills.io/specification>
- Anthropic, *Skill authoring best practices*: <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>
- Claude Code docs, *Extend Claude with skills*: <https://code.claude.com/docs/en/skills>
- Claude Code docs, *Create a marketplace*: <https://code.claude.com/docs/en/plugin-marketplaces>
- Anthropic Engineering, *Equipping agents for the real world with Agent Skills*: <https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills>

Made by [Ship With AI](https://shipwithai-studio.github.io). Licensed MIT.
