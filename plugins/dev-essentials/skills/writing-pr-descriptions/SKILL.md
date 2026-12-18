---
name: writing-pr-descriptions
description: Drafts a reviewer-friendly pull request title and description from the branch diff and commit history, covering what changed, why, how it was tested and what reviewers should look at. Use when the user asks to write, draft or improve a PR or merge request description, or is about to open a pull request.
license: MIT
---

# Writing PR descriptions

## 1. Gather

```bash
git fetch origin --quiet
BASE=$(git symbolic-ref --short refs/remotes/origin/HEAD 2>/dev/null || echo origin/main)
git log --oneline "$BASE"..HEAD
git diff --stat "$BASE"...HEAD
git diff "$BASE"...HEAD
```

If the repo has a template (`.github/pull_request_template.md` or `.github/PULL_REQUEST_TEMPLATE/`), use its headings instead of the ones below, filling each one.

Ask for the linked issue or ticket only if the commits don't mention one.

## 2. Title

Under 70 characters, imperative, says the outcome: `Fix duplicate charges on payment retry`, not `Update payment service`. Use the repo's prefix convention if it has one.

## 3. Description

Use this structure as a sensible default; drop a section that would be empty:

```markdown
## What
One or two sentences a reviewer can read in five seconds.

## Why
The problem or goal. Link the issue.

## How
Only what the diff doesn't make obvious: the approach, trade-offs, anything you tried and rejected.

## Testing
What you ran and what you saw. Commands, not "tested locally".

## Review notes
Where to start reading, the risky part, anything deliberately out of scope.
```

Add **Screenshots** for UI changes and **Rollout** (flags, migrations, order of deploy) when relevant.

## Rules

- Write for a reviewer who hasn't seen the ticket.
- Every claim about testing must be something that actually ran. If nothing was tested, say so.
- Call out breaking changes, migrations and new config at the top, in bold.
- Keep it short: a long description for a small diff hides the important line.

## 4. Deliver

Show the title and body in code blocks. Open the PR only if the user asks.
