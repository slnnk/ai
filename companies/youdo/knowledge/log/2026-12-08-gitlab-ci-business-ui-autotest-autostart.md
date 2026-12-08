---
system: gitlab-ci
status: verified
checked: 2026-12-08
tags: [autotests, youdo-business]
---
# GitLab CI: Business UI smoke autostart

## Task

Prepare an MR to disable automatic UI autotest launch for `youdo.business`. The request named `gitlab-ci-templates` as the expected repository. No tracker ID was supplied.

## Context

GitLab default branches inspected on December 8 were `gitlab-ci-templates` `master` at `2ed587d` and `youdo.business` `master` at `511983d2f`.

## Actions

Checked remote HEADs and read the Git revisions in the existing checkouts. GitLab project inspection found no open MR for the proposed branch.

## Findings

`youdo.business/.gitlab-ci.yml:472-508` overrides the shared per-stand deploy script. The local script calls GitLab `/play` for the matching `ui-smoke-tests` job after a test deploy. The `v3/.autotests-ui.yml` and `v3/.ci-rules.yml` templates already declare UI jobs manual. The v3 shared deploy script plays only API smoke jobs. The separate `b2b/.test-deploy-jobs.yml` script does not appear in the Business include chain.

## Changes

First proposal: use the existing `youdo.business` checkout, create `disable-business-ui-autotest-autostart` from `origin/master`, and remove only the UI `/play` block. The user replied `Подготовь мр` to the first proposal. Created that branch at the confirmed `511983d2f` base and removed four lines from `.gitlab-ci.yml`. The index was empty.

`git diff --check` passed. Three local cases with a stubbed Jobs API checked selection of only the matching API smoke job, disabled autotests, and a non-test stand. GitLab CI Lint dry-run on `master` passed with 18 manual UI smoke and 18 manual UI regression jobs. The attempted existing feature-ref comparison returned `Reference not found`. The CI rules were read directly for the source-branch and MR effects.

Publication proposal: Ready MR `Disable automatic UI smoke tests after test deploy`, commit `disable automatic UI smoke tests after test deploy`, from `disable-business-ui-autotest-autostart` to `master`. Exact body saved in the draft snapshot directory under `~/ai-data/gitlab-workflow/business-ui-autotest-autostart/youdo.business/`. No tracker ID was supplied. MR pipelines run regular build/test jobs and can push development images to the project registry. Test and dev deployment jobs are manual. Production deployment, monitoring deployment and release are excluded for this feature publication by CI rules.

## Publication

The user replied `Да` to the exact publication proposal. The snapshot matched, the remote base was unchanged and the source branch was absent before push. The staged and committed diffs contained only the four reviewed deletions. The local checkout was clean after commit.

Pushed `a781bf4895cbaf440631a426836135e77fccc147` and opened [MR !4007](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/merge_requests/4007) as Ready. The GitLab readback verified the branch and MR SHA, source and target, exact title and description, assignee, squash and source removal settings. [Pipeline 145015](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/pipelines/145015) was `created` on first readback. The task covered publication. Test-stand deployment behavior was checked only with a stubbed API and CI Lint. The separate dev autotest rollout in TODO is outside this change.

## Portable lesson

none

## Task metrics: 2026-12-08-business-ui-autotest-autostart

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-08-business-ui-autotest-autostart",
  "created": "2026-12-08T15:37:25.066713+03:00",
  "first_result": "unknown",
  "final_result": "pass",
  "state": "closed",
  "kind": "gitlab-mr",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Reviewed four-line removal, GitLab CI Lint, local API stub cases, and exact MR !4007 readback",
  "updated": "2026-12-08T15:37:25.066779+03:00"
}
```
