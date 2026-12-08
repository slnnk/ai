---
system: gitlab-ci
status: verified
checked: 2026-12-08
tags: [dotnet, docker]
---
# Call Masking: ffmpeg in MR 5 images

## Task

Install `ffmpeg` in the Call Masking application images using the existing CI template variable in [MR !5](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/merge_requests/5).

## Context

The open MR uses `codex/Site-25764-moderation-reader-2` → `master`. GitLab API and the refreshed source ref agree on `c5a234c32112c0d5648b56efcd4459c0e82ab3ed`. The existing checkout is clean on `master`.

## Actions

Inspected the MR's exact `.gitlab-ci.yml` and the shared template's default branch `master` at `2ed587dac9d97e4c27caf978cdbbfd8e397ad2c3`.

## Findings

`v3/.dotnet-build.yml` forwards `APP_LIBS` to the Docker build. `v3/files/dotnet.Dockerfile` installs the listed packages with `apt-get` in the runtime base stage. Both `build-web` and `build-worker` use this Dockerfile. The migrations job uses `devops/migrations.Dockerfile`, which has no `APP_LIBS` support.

## Changes

First proposal: reuse the existing MR branch and set `APP_LIBS: "ffmpeg"` in the variables for `build-web` and `build-worker`. Expected check: both jobs pass the value to the shared Dockerfile and the migration job keeps its existing inputs.

The user confirmed the edit with `Добавь эту переменную`. Switched the existing checkout to a local tracking branch at the verified MR SHA and added the two proposed lines. The index is empty. `git diff --check` passed. A parsed YAML comparison confirmed the two additions are the only configuration changes. GitLab CI Lint passed with zero errors and warnings.

## Status and risks

The user approved publication with `Да` in response to the exact commit, source branch, MR metadata and CI effects. The saved proposal matched before staging. The entire staged diff and resulting commit contained only the two approved lines. Pushed `1e21b90853b6066b57da91a9f64e5d785014f315` using the proposed subject `install ffmpeg in application images`. The remote branch and existing Ready MR !5 both resolve to that SHA. The MR still targets `master`, with title `Подмена номера. Тест API` and description `Closes Site-25764`. The local checkout is clean.

The previous MR pipeline 144954 and template rules show automatic builds and unit tests, MR-tagged image pushes, and manual test deployment jobs. Production deployment and release rules do not match this MR push. The new [pipeline 145013](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/pipelines/145013) started. Build results and installation inside the produced images were still pending at verification. No deployment was requested or triggered.

The review snapshot is under `~/ai-data/gitlab-workflow/youdo-call-masking-mr-5/youdo-call-masking/`.

## Portable lesson

none

## Task metrics: youdo-call-masking-mr-5

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "youdo-call-masking-mr-5",
  "created": "2026-12-08T15:29:53.974889+03:00",
  "first_result": "pass",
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
  "evidence": "Exact two-line change published to existing MR after both approvals. CI Lint passed and MR SHA verified. Pipeline started, image build pending at publication verification.",
  "updated": "2026-12-08T15:29:53.974933+03:00"
}
```
