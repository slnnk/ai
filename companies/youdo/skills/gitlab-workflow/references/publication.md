# Prepare, publish and verify

## Prepare for publication approval

Read [conventions.md](conventions.md). Review tracked and untracked changes, including
the entire existing index. Identify task hunks separately from the user's changes even
inside the same file. Run appropriate checks; review the actual net diff and CI effects.

Prepare the commit message and MR title/body/readiness using project conventions.
Verify source, target and CI effects internally. Check for an existing MR with
matching source and target before pushing. For ordinary publication, show only the actual task diff and
check results. Ask for explicit approval to publish that diff. Discussion or a
local-only or review-only request does not authorize publication. Resolve material
ambiguity about scope, destination or CI effects before publishing. Disclose any
risky CI effect and obtain explicit approval covering it before the triggering
write. Record original and final names for learning and verification.

For substantive publication, save the proposal outside the checkout under
`~/ai-data/gitlab-workflow/<task>/<repo>/`. Keep descriptions in a literal UTF-8 file;
do not interpolate backticks or `$` through a shell. A proposal JSON has these fields:

```json
{
  "project": "group/project",
  "source": "DevOps-123-describe-change",
  "target": "master",
  "base_ref": "origin/master",
  "task_paths": ["path/to/task-file"],
  "commit_message": "describe change",
  "title": "DevOps-123 Describe change",
  "body_file": "body.txt",
  "checks": ["actual command: observed result"],
  "ci_effects": "observed push/MR triggers and any approved deployment/release effects"
}
```

`body_file` is absolute or relative to the proposal file. `task_paths` names explicit
relative files, not ownership of every hunk within them. Use a Ready title and record
actual check results, pending dependencies and CI effects. The proposal and body must
contain no credentials or raw logs.

Capture the prepared state before asking for publication approval:

```bash
python3 ~/ai/current/scripts/gitlab_repo.py snapshot --project group/project --repo /absolute/checkout --proposal-file /absolute/proposal.json --record /absolute/snapshot.json
```

The snapshot binds HEAD, branch, origin/push origin, tracked/staged diffs, untracked
file hashes, body, complete proposal and cached base/target SHAs. It contains no diff
contents and refuses to overwrite a record. It does not prove change ownership, inspect
CI semantics or authorize any command. Obtain and record the user's actual confirmation.
Dirty submodule worktrees/indexes are refused because superproject diffs do not bind
their file contents. Preserve those changes and resolve their scope before preparing
a publication; do not clean them automatically.

## Execute the approved publication

1. Immediately before staging, run the same command with phase `check`. A mismatch
   stops publication. Inspect the difference. Obtain fresh approval for a changed
   diff and resolve any material change to the publication destination or CI effects.
   If a routine metadata-only change needs a fresh snapshot, record what changed
   and verify that the approved diff, destination and effects remain unchanged.
   Do not replace the snapshot just to make it pass. Account for any ref changes. This guard is before staging, since
   authorized staging/commit will intentionally change the captured state.
2. Stage only reviewed task hunks. Never use `git add -A`/`.`. Inspect the entire staged
   diff, not merely task paths, for pre-staged user work and mixed edits. Commit only
   the reviewed patch while preserving unrelated index/worktree work. If isolation
   cannot be done safely, stop and explain the concrete conflict; do not reset/stash
   user work. A successful snapshot comparison is not permission to commit other hunks.
3. Commit using the recorded message and inspect the resulting commit against the reviewed
   task patch. Ensure no hook or concurrent session changed the intended contents.
   Record the full SHA; stop before push if the actual commit differs from the proposal.
4. Push the recorded task source branch to the verified origin, without force. A push error
   requires inspecting remote state, not pulling master or retrying blindly. Never
   push the target branch as a substitute. Account for approved automatic CI effects.
5. Run the existing MR helper with `publish`, the exact `--project`, `--branch`,
   `--target`, `--title`, `--body-file` and full `--expected-sha`. It creates a missing
   MR or reconciles the description of the existing matching MR, preserving project
   settings and readiness. A title/target mismatch stops rather than silently changing
   the existing MR. Verify that MR's identity and resolve the mismatch before writing.
   Same-named fork MRs are refused; source and target project IDs must match the project.

Approval to publish the reviewed diff covers this staging/commit/source push/MR
sequence. Commit text and standard MR metadata do not require a separate
confirmation. Merge, release, deployment and other external writes require their
own authorization.
Sandbox approvals still apply. Local snapshot/CLI flags never substitute for consent.

## Verification and recovery

Use `verify` with the same expected SHA, title and body after publication or an uncertain
result. The helper verifies branch SHA, MR SHA, source/target, title and description.
Exact verification flags are optional for backwards compatibility, so always provide
them in this workflow. Keep descriptions free of terminal newlines; the helper strips
terminal newlines from the desired file before sending/comparing it.

Output separates `write_state`, MR identity and `verified` from `pipeline_verification`.
A pipeline GET403 after successful MR creation reports the MR as verified with pipeline
verification unavailable; do not create another MR. Pipeline status `failed`, `running`,
`skipped` or an empty list must be reported as observed, not inferred successful.
The helper uses API GETs, avoiding interactive retry menus on nominal read operations.

After a timed-out create/update it attempts read-only reconciliation once, never a second
write. Exit 2 with an uncertain or created write state requires read-only inspection
before any retry. Preserve the reported MR URL/IID even when verification fails. For a
new MR, check agreed project settings too; for a reused MR, preserve existing metadata.

Record commit/push/MR/check outcomes separately, including an unattempted or uncertain
step. Return the verified MR link and observed pipeline status, plus commit SHA,
branch, check results and any real dependency. Do not
claim deployment success from source publication, static checks or a merge.

## Training record

In the task's existing English work log retain task/repo/date, original/final names,
source/target, applicable approval references or concise non-sensitive quotes, corrections
and scope, validation, CI effects, publication outcome, MR URL and recovery errors.
Mark pending/declined stages accurately. Link durable corrections to their canonical
rule using agent-learning. Put actionable open work only in `~/ai/TODO.md`.

## Continuous learning closeout

Apply the shared agent-learning discussion-to-outcome cycle during preparation and before final completion. Review the original change scope, branch/base, commit subject and MR title/body against saved conventions and subsequent user corrections. Record applicable first-attempt outcomes with source evidence via agent_learning.py; preserve a corrected failure as fail and describe recovery separately. Do not score approval or successful MR creation alone as correct scope/naming. Record pending or unavailable evidence honestly, without extending publication permission. The current company review date and YouTrack-comment procedure are in current/CONTEXT.md.
