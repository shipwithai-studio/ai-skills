# Contributing

Thanks for helping. Skills, templates, fixes and better explanations are all welcome.

## Add a skill

1. Pick the plugin it belongs in (`skill-craft` for skill authoring, `dev-essentials` for everyday dev work), or propose a new plugin in an issue first.
2. Create `plugins/<plugin>/skills/<skill-name>/SKILL.md`. Use a gerund name (`writing-release-notes`) and make the folder name match `name:`.
3. Add at least three eval files in `evals/` (two that should load the skill, one near-miss that should not). See [docs/evaluating.md](docs/evaluating.md).
4. Run the checks:

   ```bash
   python3 tools/lint_skills.py
   pip install skills-ref && python3 -m skills_ref.cli validate plugins/<plugin>/skills/<skill-name>
   ```

5. Add a row to the skill catalog in [README.md](README.md).

## The bar

- Follows [docs/best-practices.md](docs/best-practices.md). The linter is the floor, not the ceiling.
- Scripts use the standard library where possible, handle their own errors, and never fetch and run remote code.
- No secrets, personal data, internal URLs or company-specific names.
- Portable by default: only `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools` in front matter unless the skill needs a Claude Code feature.
- Side-effect skills (deploy, send, delete) are manual-only with `disable-model-invocation: true`.

## Security

Found a skill here that does something it shouldn't? Open an issue with the file and line. Please don't include working exploit code.
