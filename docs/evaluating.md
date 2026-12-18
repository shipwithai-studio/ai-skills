# Testing a skill

A skill is a prompt that ships. Test it like code.

## Evaluation-driven development

Anthropic recommends building evaluations **before** writing extensive instructions:[^bp]

1. **Find the gap.** Run the task on a fresh model with no skill. Write down exactly where it goes wrong.
2. **Write three scenarios** that hit those gaps.
3. **Record a baseline** without the skill.
4. **Write the minimum instructions** that make the scenarios pass.
5. **Iterate:** rerun, compare to baseline, refine.

There is no built-in eval runner; a JSON file per scenario and a checklist is enough to start:[^bp]

```json
{
  "skills": ["writing-commit-messages"],
  "query": "Write a commit message for my staged changes",
  "files": ["fixtures/auth-feature.diff"],
  "expected_behavior": [
    "Uses a Conventional Commits type and scope",
    "Subject line is imperative and under 72 characters",
    "Body explains why, not just what"
  ]
}
```

Each skill in this repo has an `evals/` folder in this format.

## Two-Claude loop

Use one session ("Claude A") to write and refine the skill and a **fresh** session ("Claude B") with the skill installed to do real tasks. Watch what B does, bring the specifics back to A, repeat.[^bp] A fresh session matters: the writer already knows what it meant.

## What to watch

- **Does it fire?** Try three phrasings a real user would type. If it doesn't load, fix the description, not the body.
- **Does it fire when it shouldn't?** Try a near-miss task. If it loads, narrow the description.
- **Which files does it read?** Files never opened may be unnecessary; files opened every time may belong in `SKILL.md`.[^bp]
- **Every model you use.** Haiku may need more guidance than Opus; Opus may be slowed by over-explaining.[^bp]

## Checklist before you share

- [ ] Description says what **and** when, third person, real keywords
- [ ] `SKILL.md` under 500 lines; references one level deep
- [ ] No stale dates; consistent terms
- [ ] Concrete examples
- [ ] Scripts handle their own errors; no magic numbers; deps listed
- [ ] Validation step for anything fragile
- [ ] Three eval scenarios pass on each target model
- [ ] `python3 tools/lint_skills.py` passes

[^bp]: Anthropic, *Skill authoring best practices*, Claude Platform Docs. <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>
