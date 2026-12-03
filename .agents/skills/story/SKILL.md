---
name: story
description: Takes ONE user story from the backlog, adds acceptance criteria and proposes an implementation plan.
disable-model-invocation: true
---

# Story

We refine a single story, right before building it. You propose and I decide.

## Steps

1. **Read the story and project context.** Review the current code, tests and relevant project instructions. Read AGENTS.md, PROJECT_CONTEXT.md, BACKLOG.md and WORKING.md when they exist and are relevant. Treat the code and tests as the source of truth for the current implementation. Identify assumptions and unknowns instead of treating documentation as verified implementation.
2. **Acceptance criteria.** Propose in Given/When/Then format. They only describe *what* the user sees or gets, never *how* it's implemented.
3. **If it needs more than 3 criteria, evaluate splitting it.** More than 3 criteria is a signal to consider splitting, not an automatic rule. If splitting makes sense, propose the new vertical stories in backlog format (`As a…, I want…, so that…`). Wait for my approval before changing the backlog or switching to another story.
4. **Mini plan.** 5 bullets max, no code or file names. How it cuts through the layers.
5. **Wait for my approval.** We adjust until I say yes. Approval confirms the story definition and proposed plan only. It does not authorize implementation. Implementation must be explicitly requested, normally through `/pair`.
6. **Save.** After approval, save the block as the active objective in `WORKING.md` and mark the story `[~]` in `BACKLOG.md`.

## Rules

- **Don't invent requirements.** If information is missing, ask me.
- **The simplest thing that meets the criteria.** No abstractions, layers, configuration or patterns "for the future".
- **Suggest, don't decide.** If a pattern could help, mention it under "Suggestions" with its why. Only suggest it if there's a concrete signal in the current code, not in advance.
- **Ground technical suggestions in evidence.** Base observations and recommendations on the existing code, tests and project context. Do not invent APIs, dependencies, architecture or implementation details.

## Output format

A block to save in `WORKING.md` after approval.

```markdown
## Story
As a <actor>, I want <action>, so that <benefit>.

## Acceptance criteria
- [ ] Given <context>, when <action>, then <result>.
- [ ] ...

## Plan
- ...

## Out of scope
- <what's left out of this story, so it doesn't sneak in>

## Suggestions (your call)
- <optional>
```
