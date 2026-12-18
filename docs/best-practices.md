# Skill best practices

The rules below come from the Agent Skills specification, Anthropic's authoring guide and the Claude Code docs. Each section names its source; the full list is at the bottom.

## Contents

1. [Write the description as a trigger](#1-write-the-description-as-a-trigger)
2. [Assume the model is smart](#2-assume-the-model-is-smart)
3. [Use progressive disclosure](#3-use-progressive-disclosure)
4. [Match freedom to fragility](#4-match-freedom-to-fragility)
5. [Give one default, not a menu](#5-give-one-default-not-a-menu)
6. [Use checklists for multi-step work](#6-use-checklists-for-multi-step-work)
7. [Close the feedback loop](#7-close-the-feedback-loop)
8. [Put deterministic work in scripts](#8-put-deterministic-work-in-scripts)
9. [Test before and after you write](#9-test-before-and-after-you-write)
10. [Vet what you install](#10-vet-what-you-install)
11. [Naming and front matter rules](#naming-and-front-matter-rules)
12. [Claude Code extras](#claude-code-extras)

---

## 1. Write the description as a trigger

At startup the agent sees only each skill's `name` and `description`, then picks the skill whose description matches the task. Anthropic notes it may be choosing from 100+ skills.[^bp] So the description does two jobs: says **what** the skill does and **when** to use it.

- Write in the third person. The description is injected into the system prompt, and "I can help you…" or "You can use this…" causes discovery problems.[^bp]
- Include the words a user would actually type: file types, tool names, verbs.
- Keep it under 1,024 characters (the spec limit).[^spec]

| Weak | Strong |
| --- | --- |
| `Helps with PDFs.` | `Extracts text and tables from PDF files, fills forms, merges documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.` |
| `Git helper` | `Generates descriptive commit messages by analyzing git diffs. Use when the user asks for help writing commit messages or reviewing staged changes.` |

Examples adapted from Anthropic's guide.[^bp]

## 2. Assume the model is smart

Once loaded, every token in `SKILL.md` competes with the conversation for context. Anthropic's default assumption: "Claude is already very smart". For each paragraph ask whether the model really needs it.[^bp] Skip explanations of what a PDF is or how libraries work; keep the house rules, the table names, the gotchas.

## 3. Use progressive disclosure

Skills load in three stages: metadata (about 100 tokens), the `SKILL.md` body (under 5,000 tokens recommended), then bundled files only when needed.[^spec]

- Keep the `SKILL.md` body **under 500 lines**.[^spec][^bp]
- Move detail into `references/` and link each file **directly from `SKILL.md`**. Nested chains (`SKILL.md` → `a.md` → `b.md`) lead to partial reads.[^bp]
- Give reference files over 100 lines a table of contents at the top.[^bp]
- Split references by domain (`finance.md`, `sales.md`) so the agent reads only what the task needs.[^bp]
- Large bundled files cost nothing until they are read, so complete API docs and datasets are fine.[^bp]

See [`templates/03-reference-library`](../templates/03-reference-library/).

## 4. Match freedom to fragility

Anthropic's analogy: an open field (many safe routes) wants high-level guidance; a narrow bridge with cliffs wants exact steps.[^bp]

| Freedom | Write | When |
| --- | --- | --- |
| High | Plain-language steps | Many valid approaches, judgment calls (code review) |
| Medium | Pseudocode or a parameterized script | A preferred pattern exists, some variation is fine |
| Low | One exact command: "Run exactly this. Do not add flags." | Fragile, order-sensitive work (migrations) |

## 5. Give one default, not a menu

"You can use pypdf, or pdfplumber, or PyMuPDF…" makes the agent guess. Name one default and one escape hatch: "Use pdfplumber. For scanned PDFs that need OCR, use pdf2image with pytesseract instead."[^bp]

## 6. Use checklists for multi-step work

For complex workflows, give a checklist the agent copies into its reply and ticks off. Clear steps stop it from skipping validation.[^bp] See [`templates/02-checklist-workflow`](../templates/02-checklist-workflow/).

## 7. Close the feedback loop

The pattern **run validator → fix errors → repeat** "greatly improves output quality".[^bp] The validator can be a script or a style guide the agent checks its work against. For risky batch changes, use **plan → validate plan → execute → verify**: the agent writes a plan file, a script checks it, and only then do changes happen.[^bp] Make validator errors specific ("Field `signature_date` not found. Available fields: …").

## 8. Put deterministic work in scripts

Pre-made scripts are more reliable than generated code, save tokens (only output enters context) and give the same result every time.[^bp]

- **Solve, don't defer:** handle errors in the script instead of crashing and leaving the agent to guess.[^bp]
- **No voodoo constants:** comment why `TIMEOUT = 30`.[^bp]
- Say whether the agent should **run** the script or **read** it as reference.[^bp]
- List dependencies; don't assume a package is installed. The Claude API has no network access at runtime.[^bp]
- Use forward slashes in every path.[^bp]

See [`templates/04-script-backed`](../templates/04-script-backed/).

## 9. Test before and after you write

Anthropic recommends **evaluation-driven development**: run the task without a skill, note where the model fails, write three test scenarios, then write the minimum instructions that fix those failures.[^bp] Test on every model you plan to use: what is enough for Opus may be too little for Haiku.[^bp] See [evaluating.md](evaluating.md).

## 10. Vet what you install

A skill can carry scripts that run on your machine and instructions that steer the agent. Treat a third-party skill like any software dependency: read the scripts, look for network calls and unexplained constants, and look for text that tries to override safety rules.[^paper] See [security.md](security.md).

---

## Naming and front matter rules

From the spec[^spec] and Anthropic's guide:[^bp]

| Field | Rule |
| --- | --- |
| `name` | 1–64 chars, lowercase `a-z`, `0-9` and `-`; no leading, trailing or double hyphen; **must match the folder name**; no XML tags; must not contain `anthropic` or `claude` |
| `description` | 1–1,024 chars, non-empty, no XML tags |
| `license` | Optional. A license name or a bundled file |
| `compatibility` | Optional, up to 500 chars. Only if the skill needs a specific product, packages or network |
| `metadata` | Optional string-to-string map (author, version) |
| `allowed-tools` | Optional, experimental. Pre-approved tools, e.g. `Bash(git:*) Read` |

Naming style: gerund form reads best (`processing-pdfs`, `writing-commit-messages`). Avoid vague names like `helper`, `utils`, `tools`.[^bp] This repo uses gerunds throughout.

Content: avoid dates that will go stale ("before August 2025 use…"); put deprecated methods in an "Old patterns" section instead. Pick one term and use it everywhere.[^bp]

## Claude Code extras

Claude Code accepts more front matter than the open spec.[^cc] Useful ones:

| Field | Effect |
| --- | --- |
| `disable-model-invocation: true` | Only you can run it, as `/name`. Use for deploys and other side effects |
| `user-invocable: false` | Hidden from the `/` menu; only Claude loads it (background knowledge) |
| `argument-hint`, `arguments` | Autocomplete hint and named `$args` |
| `context: fork` + `agent` | Runs in a forked subagent so research doesn't flood your context |
| `allowed-tools` | Tools that skip the permission prompt while the skill runs |
| `paths` | Glob patterns that activate the skill |

Inside the body, `$ARGUMENTS` (or `$0`, `$1`, or a named `$arg`) is replaced with what you typed after the command, and a line starting with `` !`command` `` runs before the skill reaches Claude, with its output pasted in. `${CLAUDE_SKILL_DIR}` points at the skill's own folder.[^cc]

Outside Claude Code (claude.ai uploads, the Skills API) only `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools` are allowed; other keys are a hard error.[^cc] Keep a skill you want to share everywhere to those six fields.

Personal skills live in `~/.claude/skills/<name>/SKILL.md`, project skills in `.claude/skills/<name>/SKILL.md`, and plugin skills in `<plugin>/skills/<name>/SKILL.md`, invoked as `/plugin:name`. Old `.claude/commands/*.md` files still work, and a skill wins over a command with the same name.[^cc]

---

## Sources

[^spec]: Agent Skills, *Specification*. <https://agentskills.io/specification>
[^bp]: Anthropic, *Skill authoring best practices*, Claude Platform Docs. <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>
[^cc]: Anthropic, *Extend Claude with skills*, Claude Code Docs. <https://code.claude.com/docs/en/skills>
[^paper]: G. Destefanis, *Authoring Agent Skills: A Software-Engineering Approach*, arXiv 2607.25032, July 2026. <https://www.alphaxiv.org/abs/2607.25032>
