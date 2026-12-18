---
name: TODO-skill-name
description: TODO what it researches, in the third person. Use when the user asks to research, compare or investigate TODO topic.
context: fork
agent: general-purpose
argument-hint: "[question]"
---

# TODO Skill title

<!--
Claude Code only. context: fork runs this in a separate subagent with its own
context window. All the searching and reading happens there; only the final
report comes back to your main conversation.
-->

Research question: **$ARGUMENTS**

## Method

1. Search for at least three independent, primary sources (official docs, papers, the vendor's own announcement). Skip SEO roundups.
2. For every claim you keep, note the source URL and the exact sentence that supports it.
3. Where sources disagree, say so and say which is more recent.

## Report format

Return only this, in under 300 words:

```markdown
## Answer
[Two or three sentences.]

## Key facts
- Fact one. [Source](url)
- Fact two. [Source](url)

## Open questions
- Anything the sources could not settle.
```
