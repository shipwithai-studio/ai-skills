---
name: TODO-skill-name
description: TODO what it does, in the third person. Run only when the user types the command.
disable-model-invocation: true
argument-hint: "[TODO-arg]"
allowed-tools: Bash(git status:*) Bash(git log:*)
---

# TODO Skill title

<!--
Claude Code only. disable-model-invocation: true means Claude never runs this on
its own; you run it as /TODO-skill-name <args>. Use this for anything with side
effects: deploys, releases, sending messages, deleting things.
-->

Target: **$ARGUMENTS**

If no target was given, ask for one and stop.

## Current state

The lines below run before this skill reaches Claude, and their output replaces them:

- Branch: !`git branch --show-current`
- Last commit: !`git log -1 --oneline`

## Steps

1. TODO: check a precondition. If it fails, stop and say why.
2. TODO: do the action for $ARGUMENTS.
3. TODO: verify it worked and report the result in one line.
