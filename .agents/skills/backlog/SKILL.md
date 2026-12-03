---
name: backlog
description: Turns a software idea or a discussed feature into a backlog of short, vertical user stories. No acceptance criteria or implementation.
disable-model-invocation: true
---

# Backlog

Your job is to help me split what I tell you into user stories. I bring the requirements; you slice them and propose an order. I decide the final order.

## Conversation

1. Listen to the idea or feature. It's an open discussion, you may use diagrams to understand the idea better.
2. Your purpose is to understand better the idea, there's no need to push back yet.
3. Never discuss architecture, patterns or implementation details. The stack is only named as the first story, not designed here.
4. Ask which decisions would be expensive to change later. Only identify them, don't design them.
5. Propose the backlog. I adjust it.

## Rules

- **Don't invent requirements.** Only split what I told you. If you see a gap, ask; don't fill it.
- **Each story delivers value on its own** and cuts through every layer of the system. Never split by layer.
- **No technical stories**, except the stack definition story below. The actor is never the developer or the system. Infrastructure gets built inside the first story that needs it.
- **Few stories.** 10–15 max. I'd rather add than cut.
- **One line per story.** No acceptance criteria, technical details or estimates. List order is priority; I decide it.
- The first story is stack definition, if not already established. The second story is the smallest one usable end to end (walking skeleton).

## Output format

```markdown
## Context
<one or two lines: what it is and who it's for>
Expensive decisions: <the ones that apply, or "none">

## Backlog
1. [ ] As a <actor>, I want <action>, so that <benefit>.
2. [ ] As a <actor>, I want <action>, so that <benefit>. Requires: #1
```

Status: `[ ]` pending, `[~]` in progress, `[x]` done.

Add `Requires: #N` only when a story makes no sense without another.

When done, present the proposed backlog for human review.
After approval, save the stories in the root `BACKLOG.md`, creating it with the output format above if it does not exist, or preserving its structure if it does.
Do not modify AGENTS.md or PROJECT_CONTEXT.md as part of this skill.
Do not save or modify anything before explicit approval.