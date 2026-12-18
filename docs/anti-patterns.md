# Skill anti-patterns

Common reasons a skill never fires, fires at the wrong time, or wastes context. `tools/lint_skills.py` catches the ones marked **(lint)**.

| Anti-pattern | Why it hurts | Fix |
| --- | --- | --- |
| Vague description: "Helps with documents" **(lint: too short)** | The agent can't tell when to load it, so it never fires | Say what it does **and** when: "Use when the user mentions…" |
| First- or second-person description: "I can help you…" **(lint)** | The description is injected into the system prompt; mixed point of view hurts discovery | Third person: "Generates…", "Reviews…" |
| No "when to use" clause **(lint: warning)** | Same as vague | Add "Use when…" with the user's real words |
| `SKILL.md` over 500 lines **(lint)** | Every line is paid for each time the skill loads | Move detail into `references/` |
| Deep reference chains: `SKILL.md` → `a.md` → `b.md` **(lint: warning)** | The agent may only preview nested files and miss the content | Link every reference directly from `SKILL.md` |
| Windows paths: `scripts\run.py` **(lint)** | Breaks on Linux and macOS | Always forward slashes |
| Folder name ≠ `name` **(lint)** | Fails the spec; some clients refuse to load it | Rename one to match |
| `claude` or `anthropic` in the name **(lint)** | Reserved words; upload is rejected | Pick a descriptive name |
| A menu of five libraries | The agent guesses and results vary | One default plus one escape hatch |
| Explaining basics ("A PDF is a file format…") | Burns tokens on what the model knows | Cut it; keep only house rules and gotchas |
| Dated instructions: "after August 2025 use…" | Goes wrong silently | Current method, plus an "Old patterns" section |
| Scripts that crash and leave the agent to guess | The agent improvises a fix, often wrongly | Handle the error in the script with a clear message |
| Magic numbers: `TIMEOUT = 47` | No one, human or model, knows if it's safe to change | Comment the reason |
| A skill that does everything | Fires too often, loads too much | One job per skill; split by task |
| Side-effect skill that can auto-fire (deploy, send, delete) | The model may run it because the code "looks ready" | `disable-model-invocation: true` so only you can run it |
| Installing a stranger's skill without reading it | Its scripts run as you | Read it first; see [security.md](security.md) |

Sources: Anthropic, *Skill authoring best practices* (<https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>); Agent Skills specification (<https://agentskills.io/specification>); Claude Code docs, *Extend Claude with skills* (<https://code.claude.com/docs/en/skills>).
