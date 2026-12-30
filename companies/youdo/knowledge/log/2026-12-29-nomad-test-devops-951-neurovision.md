---
system: nomad-test
status: verified
checked: 2026-12-29
tags: []
---
# DevOps-951 NeuroVision KYC endpoint for test stands

## Task

Plan DevOps-951 for test and production. User then requested MR preparation for test stands only.

## Context

The monolith applies the Nomad overlay after the common configuration. The issue gives the internal test4 route. Production is planning only and has no verified live endpoint.

## Actions

Announced and created `DevOps-951-neurovision-kyc-endpoint` from fetched `origin/master` at `668f79b` in `sysadmins/automation-test-yandex`. Preserved untracked `mssql_inventory.ini`, index empty. Original and final proposed commit `add neurovision kyc endpoint for test stands`, Ready MR `DevOps-951 add neurovision kyc endpoint for test stands` to `master`. Body and snapshot in `~/ai-data/gitlab-workflow/DevOps-951/automation-test-yandex/` for publication review.

`Монолит на каждом тестовом стенде получит в Services.NeuroVisionKyc.Endpoint адрес внутреннего API KYC своего стенда.` [DevOps-951](https://youtrack.youdo.com/youtrack/issue/DevOps-951)

## Findings

All 22 StrictUndefined renders parsed as JSON. Each endpoint matched its stand including test4. Removing the new object reproduced the baseline in every case. `git diff --check` passed. GitLab has no matching open MR. The master include runs AI review on branch push and MR, no deployment.

## Changes

Only `playbooks/deploy/app/roles/app_deploy/templates/nomad_environment.json.j2` adds `Services.NeuroVisionKyc.Endpoint`. No staging, publication, deployment or runtime test. Publication awaits explicit approval.

## Publication

User approved the reviewed patch with `Да`. Snapshot matched and staged diff contained only the three approved lines. Commit `bc9614fcb07f2bbbe5e03cedd41267cbba0b6f69` matched the staged tree and parent. Source pushed and [MR !143](https://gitlab.youdo.sg/sysadmins/automation-test-yandex/-/merge_requests/143) created and verified Ready with unchanged metadata. Both MR and SHA pipeline lists were empty at verification. No merge or deployment. Untracked inventory preserved.

## Merge and production prerequisite

User reported merge. Fetched test master `255d7a2` contains the approved commit and endpoint. Deployment not checked. The ignored Selectel plaintext dates from December 9. The encrypted config changed on December 22 at `b0a6e57` in production config master. Refresh plaintext from master using Jenigma before editing. No production edits made.

## Selectel production MR preparation

The user supplied the Jenigma environment variable and requested production MR preparation. Announced and created `DevOps-951-neurovision-kyc-endpoint` from fetched `origin/master` at `bfdc3af` in `youdo/config`. No matching MR or remote branch. Original and final proposed commit `add neurovision kyc endpoint to production config`, Ready MR `DevOps-951 add neurovision kyc endpoint to production config` to `master`. Exact body, proposal and snapshot retained at `~/ai-data/gitlab-workflow/DevOps-951/config/` (16 KiB for publication verification).

`selectel/environment.enc.json` changes the Jenigma header and adds only `Services.NeuroVisionKyc.Endpoint` pointing to `http://youdo-kyc-api-int.proxy.youdo.local`. Private temporary plaintext removed, ignored sibling unchanged. Jenigma decryption reproduced the intended plaintext exactly. Other encrypted settings byte-identical. JSON comparison and `git diff --check` passed. Internal route from KYC production HCL returned HTTP 200 on `/_/healthcheck` from workstation, not tested inside the monolith. Builds disabled, no CI config or Auto DevOps. No staging, publication or deployment. Pending approval.

## Production MR publication

User approved the reviewed diff with `Да`. The snapshot matched. Only the Jenigma header and three-line encrypted endpoint block were staged. Commit `11bb53e40712edf2a9a7ba1c44c694c1c7af847a` matched the verified tree and base. Source pushed, [MR !54](https://gitlab.youdo.sg/youdo/config/-/merge_requests/54) created and independently verified against the original proposal, open, Ready and mergeable. Project builds disabled, Auto DevOps off, head pipeline null, pipeline list HTTP 403. Clean checkout. No merge or deployment.

## Production Nomad inspection

Fetched master `b76dea6` contains MR !54 and its exact encrypted file. The user asked for a live correction. Selectel default namespace release `Release-2.1026` had the test4 endpoint in all 12 web and 8 service group templates, also sampled from rendered files in web-api and youdo-svc-users. No conclusion on actual traffic. KYC internal health returned 200. Dry-run at youdo-web v333 index 28992263 and youdo-svc v169 index 28992594 passed placement. Web needs 43 canaries with manual promotion. Services replace 10 allocations including seven singletons. Explicit approval requested before external changes.

## Web canary

User authorized only the production youdo-web canary. After a repeat successful plan, registered the endpoint-only change with enforced index 28992263. Evaluation `872a069f-f13d-18d4-5d71-a3d80c368bf2`, deployment `0970b30c-c134-f860-4876-30d9a2fba8d7`, version 334. All 43 canaries in 12 groups healthy with zero restarts. All 43 rendered files had the production internal endpoint and no test4 KYC address. All 43 v333 allocations remained running. Manual promotion pending, no promotion or service update authorized. Service job still v169.

## Web promotion

User initiated promotion. Read-back confirmed successful deployment of v334 across all 12 groups, 43 healthy, no restarts, all 43 rendered KYC endpoints correct. All 43 v333 allocations reached stop/complete after shutdown delay. Service v169 still has test4 in eight group templates. No service changes authorized.

## Service rollout

User explicitly approved the remaining production service update. Rechecked internal health HTTP 200, v169 index 28992594, successful prior deployment and placement for seven singletons and one three-replica group. Submitted only the eight endpoint substitutions using enforced index 28992594. Evaluation `11f3240d-a085-a9ab-01e3-bb3b6971b5a1`, deployment `5f44bbb5-b7a2-3318-9bbd-6917d873412b`, version 170. The first eight allocations passed health checks, followed by sequential messaging updates.

Deployment successful. All ten v170 allocations healthy with zero restarts, all ten rendered files verified against the internal production URL, all ten old allocations stopped. No test4 KYC address in either current job spec. Web v334 still running 43 instances. Internal KYC health returned HTTP 200.

## YouTrack draft

No existing comments. Original draft only, no publication requested or performed.

```markdown
Добавил `Services.NeuroVisionKyc.Endpoint` в `environment.json` для [тестовых стендов](https://gitlab.youdo.sg/sysadmins/automation-test-yandex/-/merge_requests/143) и [прода](https://gitlab.youdo.sg/youdo/config/-/merge_requests/54).

На проде заменил адрес `test4` на `http://youdo-kyc-api-int.proxy.youdo.local` в `youdo-web` и `youdo-svc`. Проверил конфигурацию и состояние всех 53 экземпляров. Все прошли проверки здоровья.
```

User approved the exact draft with `Опубликуй`. Confirmed no existing comments, posted comment `74-126539` to DevOps-951 and verified the complete text including both links by GET. No issue state change requested.

## Closure

The user closed DevOps-951. YouTrack GET confirmed a populated `resolved` timestamp. No open DevOps-951 entries remain in the central backlog.
