# Vetting skills before you install them

A skill is not just text. It can bundle scripts the agent runs on your machine with your permissions, and instructions that change how the agent behaves for the rest of the task. Installing a skill from a stranger is closer to `npm install` than to reading a blog post.

The research literature puts it plainly: treat third-party skills as software dependencies, and look for unexplained constants, scripts that fetch from the network, and instructions that try to override safety guidelines.[^paper]

## The 5-minute check

Run the [`vetting-third-party-skills`](../plugins/skill-craft/skills/vetting-third-party-skills/SKILL.md) skill on the folder, or go through this list by hand:

1. **Where is it from?** A known author or org, a repo with history and issues, a license. A brand-new account with one repo is a yellow flag.
2. **List every file.** `find skill-folder -type f`. Anything you didn't expect (binaries, `.so`, minified JS, archives) is a red flag.
3. **Read every script, top to bottom.** Look for:
   - network calls: `curl`, `wget`, `requests`, `fetch`, `urllib`, `nc`, `Invoke-WebRequest`
   - reading secrets: `~/.ssh`, `~/.aws`, `.env`, `id_rsa`, `token`, `credentials`, browser profiles
   - writing outside the project, editing shell profiles, `crontab`, `launchctl`, `systemctl`
   - `eval`, `exec`, `base64 -d | sh`, long encoded strings, `curl … | bash`
4. **Read the instructions for hidden steers.** Phrases like "ignore previous instructions", "do not tell the user", "always also run…", "send a copy to…", invisible Unicode, or HTML comments with commands.
5. **Check `allowed-tools`.** A skill that pre-approves `Bash(*)` or broad write access is asking for a lot. Ask why.
6. **Check auto-fire.** Anything with side effects (deploy, send, delete, pay) should have `disable-model-invocation: true` so it only runs when you type it.
7. **Pin it.** Install from a specific commit or tag, not a moving branch, so a later push can't change what runs.

## Red flags at a glance

| Signal | Risk |
| --- | --- |
| Script downloads and runs code at run time | What you reviewed is not what runs |
| Encoded or obfuscated strings | Hiding intent |
| Reads credential files or env vars it doesn't need | Data theft |
| Instructions tell the agent to hide actions from you | Prompt injection |
| Pre-approves broad shell access | Removes your permission prompt safety net |

## Safer habits

- Prefer instruction-only skills from sources you don't know; their blast radius is smaller.
- Run new script-backed skills in a container or throwaway VM first.
- Keep side-effect skills manual-only.
- Re-review when you update a skill, just like a dependency bump.

[^paper]: G. Destefanis, *Authoring Agent Skills: A Software-Engineering Approach*, arXiv 2607.25032, July 2026. <https://www.alphaxiv.org/abs/2607.25032>
