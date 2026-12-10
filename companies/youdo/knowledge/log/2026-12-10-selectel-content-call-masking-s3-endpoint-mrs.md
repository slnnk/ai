---
system: selectel
status: verified
checked: 2026-12-10
tags: [s3, gitlab, nomad]
---
# Content and Call Masking S3 endpoint merge requests

## Task

The user requested merge requests for Content and Call Masking to replace the old Selectel S3 endpoint. See the [endpoint inventory](2026-12-10-selectel-s3-endpoint-inventory.md).

## First approval proposal

- `youdo/microservices/youdo.content`: use the existing clean checkout. Create `fix-s3-endpoint` from fetched `origin/master` at `344f69e5f995`. Replace the production endpoint at `devops/production.hcl:147`.
- `youdo/microservices/youdo-call-masking`: use the existing clean checkout. Create `fix-s3-endpoint` from fetched `origin/master` at `3bdff9bef037`. Replace the endpoint for web and worker in `devops/production.hcl` and their two matching `appsettings.json` defaults.
- Proposed endpoint: `https://s3.ru-1.storage.selcloud.ru`. Previous authenticated production evidence confirms `ru-1` for the Content bucket `youdo-photos`. The placement of `youdo-call-masking-records` is unconfirmed. Anonymous HEAD queries returned HTTP 403 without a region header for both checked pools. Request the user's confirmation of the Call Masking endpoint with first-stage approval.
- The branch name follows the chat-content hotfix precedent pending user confirmation or a tracker ID. Neither local nor remote branch with that name was found in the two target repositories.
- Both projects use manual production delivery. Review the resolved shared CI rules and actual diff before the separate publication approval.

## Preparation outcome and publication proposal

The user confirmed that the Call Masking bucket is in ru-1 and requested publication. This authorized the previously shown source branches, bases and edits. The publication-stage approval is pending review of the actual diffs and proposal.

Both branches are `fix-s3-endpoint` targeting `master`. The diff replaces exactly five URL values with `https://s3.ru-1.storage.selcloud.ru`. Content changes one Nomad entry. Call Masking changes the web and svc Nomad templates and the web and worker appsettings defaults. Byte comparisons with HEAD confirmed that only the URL values changed, including the original line endings. `git diff --check`, offline `nomad job run -output`, template assertions and appsettings JSON parsing passed. The local .NET SDK is absent.

Proposed commit `update selectel s3 endpoint` and Ready title `Update Selectel S3 endpoint` for both. Content description: `Переводит продовый Content на эндпоинт Selectel S3 в пуле ru-1.` Call Masking description: `Переводит web и worker Call Masking на эндпоинт Selectel S3 в пуле ru-1. Обновляет адрес в Nomad и appsettings.json.` Both are assigned to the requester through the GitLab helper. Project defaults set squash on for Content and off for Call Masking.

Shared CI templates at `2ed587d` run normal MR builds and tests. Production jobs require manual delivery from a semver release tag. The branch push and Ready MR creation do not deploy production. Proposal files and bound snapshots are retained in `~/ai-data/gitlab-workflow/2026-12-10-selectel-s3-endpoint/` (36 KiB allocated) for publication and verification.

## Publication outcome

The user approved the reviewed diff and publication proposal. Both snapshot checks passed. The entire staged patches and committed patches matched the reviewed diffs. Both source branches were pushed without force. GitLab independently verified title, description, source, target, assignee, readiness and source SHA.

| Service | Source commit | Merge request | MR pipeline |
| --- | --- | --- | --- |
| Content | `f50ecb3bd55e811dde93c78717cfc77c0cba8570` | [!66](https://gitlab.youdo.sg/youdo/microservices/youdo.content/-/merge_requests/66) | [145211](https://gitlab.youdo.sg/youdo/microservices/youdo.content/-/pipelines/145211) |
| Call Masking | `015c776d1e8d4430925e91bab4f7f2ea4365ea45` | [!10](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/merge_requests/10) | [145210](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/pipelines/145210) |

The assistant created both MRs and did not merge, tag or deploy. The final read showed Call Masking merged at `a815684141f7` and Content merged at `9ad6036d9e60`. GitLab reports both MR pipelines canceled. Production delivery was outside scope.

## DevOps-943 YouTrack comment draft

Read [DevOps-943](https://youtrack.youdo.com/youtrack/issue/DevOps-943) and its empty comment list. The issue covers only Content, Call Masking and Chat Content. Verified that all three MRs were merged and that the tagged release pipelines passed their production update jobs. Call Masking also passed the post-migration and start-services jobs. Runtime uploads were outside this check. Exact initial draft, prepared for user review:

```markdown
Заменил `https://s3.storage.selcloud.ru` на `https://s3.ru-1.storage.selcloud.ru` в production-конфигурации трёх сервисов.

- `youdo-content` — [MR !66](https://gitlab.youdo.sg/youdo/microservices/youdo.content/-/merge_requests/66), [релиз 2.5.15](https://gitlab.youdo.sg/youdo/microservices/youdo.content/-/pipelines/145212).
- `youdo-call-masking` — [MR !10](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/merge_requests/10), [релиз 1.0.6](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/pipelines/145213).
- `youdo-chat-content` — [MR !15](https://gitlab.youdo.sg/youdo/chat-content/-/merge_requests/15), [релиз 1.1.18](https://gitlab.youdo.sg/youdo/chat-content/-/pipelines/145205).

Все три MR влиты, production-деплои в GitLab прошли успешно.
```

The user explicitly approved posting the draft. Published [comment 74-126054](https://youtrack.youdo.com/youtrack/issue/DevOps-943?focusedComment=74-126054) exactly as drafted. Verified the saved text and all six links by readback. The issue status was outside the requested change.

The user confirmed closing DevOps-943 after the comment was published. All work tracked by the issue is complete.
