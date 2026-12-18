---
name: writing-commit-messages
description: Writes Conventional Commits messages by reading the staged git diff, choosing the type and scope, and explaining why the change was made. Use when the user asks for a commit message, asks to commit staged changes, or wants help describing a diff.
license: MIT
---

# Writing commit messages

## 1. Read the change

```bash
git diff --staged --stat
git diff --staged
```

If nothing is staged, say so and show `git status --short`. Do not stage files unless the user asks.

If the staged diff mixes unrelated changes, suggest splitting it and name the groups.

## 2. Follow the repo first

Run `git log -10 --oneline`. If the repo already uses a different convention, follow it instead of the format below.

## 3. Format

```text
<type>(<scope>): <subject>

<body>

<footer>
```

- **type**: `feat` new behavior · `fix` bug fix · `docs` · `refactor` no behavior change · `perf` · `test` · `build` · `ci` · `chore`
- **scope**: the area touched, one word (`auth`, `api`, `deps`). Omit if the change is global.
- **subject**: imperative ("add", not "added"), lowercase, no period, under 72 characters including the prefix.
- **body**: wrap at 72. Say **why** and what changes for the user; the diff already shows how. Skip the body for trivial changes.
- **footer**: `BREAKING CHANGE: …` for incompatible changes (also add `!` after the type), `Closes #123` for issues.

## Examples

Input: new JWT login endpoint and middleware

```text
feat(auth): add JWT login and token validation

Sessions were stored in memory and lost on every deploy. Tokens let
users stay signed in across restarts and multiple instances.
```

Input: dates shown in the server's time zone in reports

```text
fix(reports): show dates in the viewer's time zone

Reports used the server's zone, so users outside UTC saw the wrong day
near midnight.

Closes #482
```

Input: renamed `getUser` to `fetchUser` across the API client, callers updated

```text
refactor(api)!: rename getUser to fetchUser

BREAKING CHANGE: getUser is removed. Replace calls with fetchUser,
which has the same signature.
```

## 4. Deliver

Show the message in a code block. Commit only if the user asked you to, using `git commit -F -` with the message on stdin so line breaks survive.
