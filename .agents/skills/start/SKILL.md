---
name: start
description: Initialize a development session by inspecting project instructions, recovering the current working context and verifying the repository state. Read-only; does not modify files.
disable-model-invocation: true
---

# Start Development Session

## Objective

Prepare the development session by recovering the project's current state and identifying where development should continue.

This skill is strictly read-only.

## Workflow

### 1. Load project context

Read the following files if they exist:

1. `AGENTS.md`
2. `PROJECT_CONTEXT.md`
3. `WORKING.md`
4. `BACKLOG.md`
5. `README.md`, only when additional project understanding is needed.

Follow the instructions in `AGENTS.md`.

Do not assume that every file exists.

### 2. Inspect Git state

Inspect:

- Current branch.
- Working tree status.
- Modified and untracked files.
- Recent commits.
- Existing diffs when relevant.

Never discard, overwrite or modify existing changes.

Identify changes that may have been made outside the current session.

### 3. Verify working context

Compare `WORKING.md` with the actual repository state.

Determine:

- Which story or objective is active.
- What has already been implemented.
- What remains incomplete.
- Which tests have been executed, if verifiable.
- Whether documented decisions match the current implementation.
- Whether there are blockers or unresolved questions.

Treat the code and tests as the source of truth for implementation status.

Do not mark work as completed based solely on `WORKING.md`.

### 4. Identify the next step

If an active story exists:

- Identify its current implementation status.
- Suggest the smallest reasonable next development step.
- Do not start implementing.

If no active story exists:

- Summarize the current backlog.
- Identify possible next stories.
- Ask the human to select an objective.

Do not independently prioritize or select work unless explicitly requested.

## Output

Present a concise session briefing with:

### Project state
A short description of the current project state.

### Git state
- Branch.
- Uncommitted changes.
- Relevant recent commits.

### Current objective
The active story or development objective, if any.

### Progress
What is completed, incomplete or unverified.

### Blockers and open questions
Anything requiring human attention.

### Suggested next step
One small, concrete next step.

Clearly distinguish verified facts from assumptions and unknowns.

## Restrictions

- Do not create, edit or delete files.
- Do not modify the backlog or working context.
- Do not implement code.
- Do not execute commands that modify the repository.
- Do not commit, push or reset Git.
- Do not automatically invoke other skills.

## Final behavior

After presenting the session briefing, STOP.

Wait for the human to decide what to do next.

A session briefing is not authorization to implement anything.