---
name: close
description: Consolidate development session progress, verify the repository state and propose updates to project context documents. Requires human approval before modifying files.
disable-model-invocation: true
---

# Close Development Session

## Objective

Consolidate the current development session and leave the repository in a clear state for the next session.

This skill focuses on documentation and context management, not implementation.

## Workflow

### 1. Review session progress

Inspect:

- Work completed during the session.
- Current implementation status.
- Tests executed and their actual results.
- Decisions made.
- Unresolved questions and blockers.
- Remaining work.

Use the actual repository state and conversation context as evidence.

Do not claim that work is complete unless it has been verified.

### 2. Inspect Git state

Review:

- Current branch.
- Working tree status.
- Modified and untracked files.
- Relevant diffs.
- Recent commits.

Identify which changes belong to the current work and which existed before the session.

Do not assume all uncommitted changes were produced during this session.

Never discard or overwrite existing changes.

### 3. Determine documentation updates

Consider each document independently.

#### WORKING.md

Update when necessary to reflect:

- Active development objective.
- Current implementation status.
- Completed work.
- Remaining work.
- Blockers and open questions.
- Suggested next step.

Keep it concise and focused on the next session.

#### BACKLOG.md

Update only when:

- A story has changed status.
- A new user-oriented requirement was explicitly agreed upon.
- A story needs clarification or division.

Do not add implementation tasks or invent new requirements.

#### PROJECT_CONTEXT.md

Update only when the session produced:

- An important architectural decision.
- A stable technical constraint.
- Relevant domain knowledge.
- A technology choice or convention worth preserving.

Do not record temporary implementation details or turn this document into a development diary.

#### AGENTS.md

Do not modify it routinely.

If a permanent collaboration rule or engineering convention should change, propose the change separately and explain why.

### 4. Present the closure proposal

Before modifying any files, present:

#### Session summary
- Completed work.
- Incomplete work.
- Tests and verification results.
- Important decisions.

#### Git summary
- Modified files.
- Uncommitted changes.
- Relevant observations.

#### Proposed documentation changes
For each document:

- Filename.
- Reason for updating or leaving unchanged.
- Summary of proposed changes.

Show the proposed content or a sufficiently detailed diff.

If no documentation updates are needed, explicitly say so.

### 5. Wait for approval

Do not modify any files until the human explicitly approves the proposed documentation changes.

Approval of one document does not automatically authorize changes to other documents.

After approval:

- Modify only the approved documents.
- Preserve unrelated content.
- Keep updates concise.
- Review the resulting diff.
- Report exactly what changed.

If new information requires additional changes outside the approved scope, stop and ask again.

## Restrictions

- Do not implement features or fix bugs.
- Do not refactor source code.
- Do not create commits or push changes.
- Do not invent progress or decisions.
- Do not update documents merely to make them look current.
- Do not automatically invoke other skills.

## Final behavior

Summarize the consolidated session state and any remaining work.

If documentation changes were approved and applied, report their exact scope.

If approval was not given, leave the repository unchanged.

STOP when the closure process is complete.