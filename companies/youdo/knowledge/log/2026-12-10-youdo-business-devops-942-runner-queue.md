---
system: youdo-business
status: verified
checked: 2026-12-10
tags: [gitlab-ci, runner-queue, performance]
---
# DevOps-942 Business pipeline queue on runner 108

## Task

Check whether the runner queue accounts for slow pipelines in [DevOps-942](https://youtrack.youdo.com/youtrack/issue/DevOps-942). The issue contains a title and no description or comments, so the baseline uses the latest 45 project pipelines at collection time.

## Context and actions

Read the YouTrack issue, GitLab project 423 pipeline jobs and the descending runner 108 job history. Inspected selected job traces and read the runner's effective limits and CPU pressure over SSH. Times are MSK and queue values come from the job-level GitLab API field `queued_duration`.

## Findings

- The pipeline sample was created between December 9 16:12 and December 10 16:59. All 59 finished jobs tagged `tests` ran on the sole matching online runner available to the project, runner 108 (`gitlab-runner-docker-1 integrations-tests (172.28.0.171)`). Includes successful and failed jobs as returned by the pipeline jobs endpoint, which excludes superseded retries by default.
- `dotnet-unit-tests` (37 jobs): median queue 14m17s, maximum 79m24s, median execution 24m33s. `business-web-gates` (22 jobs): median queue 18m04s, maximum 85m12s, median execution 34m54s. Median queue for 448 completed jobs with other tags was 2m00s.
- [MR pipeline 145231](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/pipelines/145231) took 2h05m35s from creation to completion. The last job, [business-web-gates 3367195](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3367195), spent 85m12s queued and 39m08s executing. [MR pipeline 145236](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/pipelines/145236) took 1h56m55s wall clock, with its last gate queued for 80m39s and running for 35m34s. This bottleneck does not apply to every pipeline. For example, an optional test-stand smoke job was the last finisher in pipeline 145202.
- Live at 17:08, runner 108 had 4 vCPU, approximately 16 GiB RAM, global `concurrent = 4`, and `limit = 0` for the tests registration. During the 85m45s window 13:53:00–15:18:45, 16 jobs overlapped on that runner. Eleven came from Business, four from the monolith, and one from moderation-monitoring. GitLab timestamps show 3–4 simultaneous jobs for 84.6% of the window. At the approximately 17:07 snapshot, all four running jobs were Business. At 17:08, three consecutive one-second `vmstat` intervals showed 0% CPU idle and 0% I/O wait. CPU PSI `some avg60` was 98.32%, compared with 0.52% I/O and 0.21% memory. The host pressure measurement is a point-in-time check.
- Execution itself is also expensive. With identical reported integration-test counts (2,261), the suite took 7m19s in [3364941](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3364941) and 16m28s in [3365067](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3365067). In the slow gate from 145231, the script occupied 38m44s and Vitest alone took 35m26s. The different job revisions and point-in-time host measurements do not quantify the benefit of adding runner capacity.

## Changes

Recorded evidence locally. Investigation did not change GitLab, YouTrack, the runner host, or application checkout.

## Status and risks

Diagnosis complete. Additional CPU capacity on a separate runner for Business test jobs is the proposed first lever. Compare job-level queue and execution p50/p95 before and after at comparable load. Increasing the four-slot cap on this host would put more jobs on a CPU-saturated VM. The existing Business test-performance follow-up in [TODO](../../../../TODO.md) retains the implementation decision.

## Portable lesson

Use the [runner contention diagnosis recipe](../../../../general/knowledge/gitlab-ci/slow-job-runner-contention-diagnosis.md). For wall-clock pipeline delays compare the last-finishing job's queue and execution with the pipeline creation and finish timestamps, then check runner occupancy and host pressure in the affected period.

## Task metrics: DevOps-942

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "DevOps-942",
  "created": "2026-12-10T17:09:06.733020+03:00",
  "first_result": "unknown",
  "final_result": "pass",
  "state": "closed",
  "kind": "investigation",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "GitLab job and pipeline timestamps, runner occupancy, traces, and live host pressure verified the queue.",
  "updated": "2026-12-10T17:09:06.733070+03:00"
}
```

## Gate routing follow-up on December 10

The user requested moving the frontend gates to the existing `docker` tag. The first approval proposal is a new `DevOps-942-gates-docker-runner` branch in `youdo/microservices/youdo.business` from fetched `origin/master` (`ae125dfec253af6840b2ad2f3c07ee38e004e2cf`). The one-line change switches the shared `.web-gates` tag from `tests` to `docker`, inherited by `business-web-gates` and `employee-space-web-gates`. Project runner API returned two active candidates, 105 and 106. Runner 105 shares the host with runner 108. The current checkout is the clean DevOps-941 branch. Awaiting first approval before creating or editing the task branch.

### Publication proposal on December 10

The user replied `Публикуй мр` to the branch proposal. Treated as approval to prepare the proposed branch and its one-line change. Created the local branch from the verified base. Reviewed clean index and complete worktree diff. Git whitespace check and structural YAML comparison passed. GitLab CI Lint was valid with no errors or warnings. The merged configuration shows `docker` on both gates and `tests` on `dotnet-unit-tests`. The open-MR check returned no matching MR.

Proposed commit `move web gates to docker runners`, Ready MR `DevOps-942 move web gates to docker runners`, source `DevOps-942-gates-docker-runner`, target `master`, assignee `a.solonenko`. Exact body, checks and approved-state proposal snapshot are stored under `~/ai-data/gitlab-workflow/DevOps-942/youdo.business/`. MR CI runs both gates, .NET tests and normal builds pushing service images to the project registry. User-triggered dev/test deployments remain manual. Production deployment and release are restricted to master or release-tag rules. Awaiting second approval on actual diff and MR details before staging or external writes.

### Published on December 10

The user approved the reviewed publication bundle with `Да`. The snapshot matched before staging. The complete staged diff and resulting commit showed only the one-line gate tag change. Created commit `6342f52cd6618148b8a15c330da5a8b8e6f471a1` with the approved subject and pushed the approved source branch without force. Published Ready [MR !4023](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/merge_requests/4023) to `master`, assigned to `a.solonenko`, squash and source-branch deletion enabled. Independent verification confirmed commit SHA, branches, title and exact description. Checkout and index are clean. Merge was outside the publication approval.

[Pipeline 145265](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/pipelines/145265) was created for the MR. GitLab job metadata confirms `docker` on gates 3369321 and 3369322, and `tests` on .NET job 3369320. Job execution results and runtime queue improvement are pending. Publication is complete and no local background operations remain.

### YouTrack comment draft and post-merge check on December 10

Read DevOps-942 and confirmed zero comments. GitLab independently reports MR !4023 merged into master as `52dd2769db9ad38db3c0fcf8510799cecfa8d637` at 17:25 MSK. Both gate jobs started on runner 106 after 10.11 and 15.53 seconds of queueing. The MR pipeline 145265 was canceled, and the master pipeline 145266 was canceled before either gate started. The draft submission request did not include posting.

Exact draft:

```markdown
В `youdo.business` очередь на единственном раннере с тегом `tests` доходила до 85 минут. Перевели `business-web-gates` и `employee-space-web-gates` на тег `docker`. [MR !4023](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/merge_requests/4023) влит в `master`.

Оба гейта запустились на раннере #106 после 10–16 секунд ожидания. [Пайплайн MR](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/pipelines/145265) отменён, время полного прогона ещё предстоит проверить.
```

### YouTrack comment posted on December 10

The user shortened the draft to the diagnosis, the two gate moves and the merged MR, approved posting, and asked for singular verbs going forward, giving `Перевел` as the example. Recorded the standing preference in company context for comments written on the user's behalf. Checked issue identity and existing comments, posted one comment, and verified the exact text and MR link with an independent GET. [Posted comment](https://youtrack.youdo.com/youtrack/issue/DevOps-942#focus=Comments-74-126053.0-0).

```markdown
В youdo.business очередь на единственном раннере с тегом tests доходила до 85 минут. Перевел business-web-gates и employee-space-web-gates на тег docker. [MR !4023](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/merge_requests/4023) влит в master.
```

### User closure on December 10

The user reported closing DevOps-942. A read-only YouTrack check verified `State = Fixed` with `isResolved = true`. The two-gate move and comment are accepted complete. The canceled pipelines leave full execution timing unverified. No further gate benchmarking is tracked under this closed issue. The earlier, separate `dotnet-unit-tests` backlog item stays open.
