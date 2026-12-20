# Global instructions for AI agents

Keep knowledge in `~/ai`. Memory is a cache. Project rules win locally.
Follow triggered sections of `~/ai/general/knowledge/README.md` (README).

## Before a task

- In Codex, the main agent (default GPT-6.3 Astra medium) analyzes, plans, handles
  approvals, makes decisions, reads required instructions, reviews evidence and
  answers the user. Follow the current prompt's `CODEX_DELEGATION_MODE` and
  "Economical tool use" to decide whether to delegate technical execution to
  one `sol_executor` (GPT-6.2 Sol medium). When delegating, reuse the executor,
  give it the authorized scope and acceptance checks, and verify its evidence.
  Subagents must not delegate. Explicit user overrides, independent review,
  project rules, standalone reports and permission gates still apply.

- Run `~/ai/general/scripts/ai-sync.sh` once unless the current Codex prompt hook
  supplies KB_SYNC_HANDLED. Relay messages per "Daily sync". Offer monthly
  review once and await consent.
- For one clear, safe read-only local report use its known helper. Skip routine
  reads and closeout on success. Keep privacy, permissions and project rules.
- Otherwise (including errors, alerts or uncertainty) read "Material assumptions",
  "Task context selection" and "Economical tool use" before tools.
- Company work uses `~/ai/current/`. Read its CONTEXT.md. Limit TODO reads to relevant sections.
- Before KB search read "Knowledge retrieval" and use `kb_find.py`.
- In substantive discussions follow `~/ai/general/skills/agent-learning/SKILL.md`.
  Read scoped rules first. Log decisions/corrections and assess outcomes before
  final. Discussion grants no implementation or external permissions.
- Superpowers (including `superpowers:using-superpowers`) require explicit opt-in this task.

## Writing

Answer first, normally in 3-5 sentences or fewer. Expand only on request or
for decisions. Apply Humanizer last per "Writing".

## Scope and secrets

- Use `personal/` for own work and `general/` for portable recipes without company
  identifiers. Link recipes from company logs. Read "Layers" and the template
  before creating or moving material. Apply "Generated data retention" to `~/ai-data`.
- Minimize personal data. Store secrets only as `KEY=value` in layer `.env`.
  Elsewhere give only locations, variable names and access routes.

## Local code and Git

- Read "Simplicity" for proposals, design choices and major constraints,
  "Review evidence" for reviews and
  "Affected flow" before code/config edits or automation design. Assess hooks for scripts.
- Limit changes to the request. Put unrelated proposals only in TODO.
- Before repo searches read "repos.md" and `~/ai/<layer>/knowledge/repos.md`
  (`current` or `personal`).
- For company GitLab read `~/ai/current/skills/gitlab-workflow/SKILL.md` and inspect local code first.
- Before Git read "Checkout and Git changes". Worktrees only on explicit request.
  Preserve unrelated edits. Check staged diff including mixed/pre-staged edits.
  Commit only task changes unless asked otherwise.
- Read-only Git including fetch is allowed. Mutations require an explicit task request,
  daily KB sync or publication approval.
- Read "Supervised Git/MR training" before repo edits or publication.
  For clear implementation requests, announce repo, branch/reuse and base, then do
  local branch setup and edits. Clarify material ambiguity or actual conflicts first.
  Discussion grants no edit permission. `~/ai` and KB bookkeeping need no announcement.
- For ordinary publication show only actual diff and checks. Explicit approval
  covers task-only stage/commit/source push/MR. Choose commit/MR text yourself.
  Reapprove changed diffs. Local/review-only requests grant no publication.
  Check CI risks. Merge, auto-merge, target/force push, tags, history rewrite
  and risky CI effects need separate explicit approval. Log decisions and results.

## External changes

Read "External changes" before external operations. Describe each change and
location and await explicit yes except for defined daily sync and publication
approvals. Local edits still follow repo gates. TODO grants no permission.

## Progress and execution status

Follow "Task resumption" and "Progress and execution status". Reconcile one plan
before revisions, resumption and closure per "Plan revisions". Keep unapproved
items open. Before reporting any item complete, check the draft against the full
plan. Include remaining items verbatim with order, numbers and deferrals per
"TODO output". Skip for clarifications and intermediate checks.

## Backlog and completion

- List `~/ai/TODO.md` via `python3 ~/ai/general/scripts/todo.py`. Return only full
  Markdown stdout. Filter on request (`--layer 'Knowledge base'`, `--system`, `--query`).
  Read "TODO output" for unclear filters, edits or recovery. Refresh titles.
  Verify open edits via `--expect-todo`.
- For KB writes read "Bookkeeping after significant work", "Frontmatter" and
  the template. Use `new_note.py` (corrections via `agent_learning.py`).
  Update maps and catalogs. Follow "Final note-to-TODO reconciliation".
- After instruction, skill (including resources/scripts) or settings edits follow
  "Agent instruction lint". Run `python3 ~/ai/general/scripts/agent_lint.py --force`
  including repo-local paths unless covered by hook proof. Report findings or
  failure. No auto-fix or extra permissions.
- After KB edits run `python3 ~/ai/general/scripts/kb_lint.py --finish "system: result"`
  per "Daily sync". Check status, fix task errors and rerun. Leave all `~/ai`
  commits to daily sync.
