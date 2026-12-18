# Templates

Copy a folder, rename it to your skill's name, and fill in the `TODO`s. The folder name **must** match the `name:` field.

```bash
cp -r templates/02-checklist-workflow ~/.claude/skills/my-skill-name
# then edit ~/.claude/skills/my-skill-name/SKILL.md
```

The template folders are numbered so they sort nicely here, but a real skill name can't start with a number, so always rename the folder when you copy it. Run `python3 tools/lint_skills.py <your-folder>` when you're done.

| Template | Pattern | Portable? |
| --- | --- | --- |
| `01-minimal` | Instructions only | Everywhere |
| `02-checklist-workflow` | Checklist + feedback loop | Everywhere |
| `03-reference-library` | Progressive disclosure | Everywhere |
| `04-script-backed` | Bundled script, plan → validate → execute | Everywhere with code execution |
| `05-manual-command` | `/command` with arguments | Claude Code only (uses Claude Code front matter) |
| `06-forked-research` | Forked subagent | Claude Code only |

"Portable" means it only uses the six front matter fields every client accepts (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`). See [docs/patterns.md](../docs/patterns.md) for when to use each.
