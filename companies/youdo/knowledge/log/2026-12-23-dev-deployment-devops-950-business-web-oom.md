---
system: dev-deployment
status: verified
checked: 2026-12-25
tags: [kubernetes, oom, traefik]
---
# DevOps-950 B2B business-web restarts on dev-site-26272

## Task

Read-only diagnosis of intermittent HTTP 503 in [DevOps-950](https://youtrack.youdo.com/youtrack/issue/DevOps-950).

## Context

[Jenkins test 222](https://build.youdo.sg/job/test/222/) succeeded. The page title confirmed that `business-site-26272.dev.youdo.sg` serves `Личный кабинет ЮЛ` in VK Kubernetes namespace `dev-site-26272`. Times below are MSK.

## Actions

Compared the live Deployment, pod termination status and HTTP GET results with Loki Traefik access logs and VictoriaMetrics container start times from the build start through 11:34 on 2026-12-23.

```sh
kubectl -n dev-site-26272 get pod youdo-business-site-26272-business-web-655cdbb8b9-bqxg9 -o jsonpath='{.status.containerStatuses[0].lastState}'
```

```logql
{job="integrations/k8s"} |= "business-site-26272.dev" |= "DownstreamStatus"
```

## Findings

- Only `business-web` restarted in this namespace. Its only replica had six restarts with a 256Mi memory request and limit. The last termination was `OOMKilled` (137) at 11:29:39. The previous five termination reasons are unknown.
- Traefik recorded 103 HTTP 503 responses at 10:09, 10:11 and 10:12 with no ServiceAddr and OriginStatus 0 during restart gaps. Twelve HTTP 502 responses came in six pairs for `/` and `/favicon.ico` around the six restarts. The last pair at 11:29:38 and 11:29:40 bracketed the OOM.
- Ten consecutive GET checks of `/` returned 200 at 11:32. The replacement reached 230Mi working set. Sampled metrics missed the last peak, so they cannot establish the required limit or a leak.

## Cluster history check on 2026-12-23

For the requested 14 days from December 9, the VK test cluster had about an hour of Events visible. Both Loki and VM storage specify 7d retention. Grafana Alloy reads pod logs. No Kubernetes event exporter or kube-state-metrics pod was visible. The cAdvisor counter `container_oom_events_total` missed known dev kills. Neither the counter nor a text search of application logs supports a complete count.

The Kubernetes API showed these additional last terminations with reason `OOMKilled` in surviving pods (MSK). Restart counts include all causes and cover pod lifetime.

| Namespace | Pod | Last OOM | Memory limit | Restarts at inspection |
| --- | --- | --- | --- | --- |
| dev-site-26195 | youdo-business-site-26195-postgres-0 | Dec 23 11:27 | 256Mi | 293 |
| dev-single | mailer-scheduler-6c8569757d-xc8dc | Dec 22 06:36 | 512Mi | 1 |
| sentry | clickhouse-25-0 | Dec 23 11:35 | 4Gi | 1462 |
| k8s-ttl-controller | k8s-ttl-controller-d85cfd865-zrb4d | Dec 20 04:34 | 128Mi | 12 |

ClickHouse was in `CrashLoopBackOff` at 11:38. These observations concern other workloads, with no established link to the original 503s.

## Changes

Local diagnostic record and system map only.

## Status and risks

Diagnosis completed 2026-12-23. The single replica remains vulnerable to interruption on restart. No remediation was requested or tested.

## Portable lesson

none

## Local MR preparation on 2026-12-23

The subsequent request to prepare a `youdo.business` MR superseded the diagnosis-only scope for local implementation. Created `DevOps-950-increase-dev-memory-limits` from `origin/master` at `906e2a956`. Proposed and prepared the same two `devops/dev.yml` memory limits, 256Mi to 1Gi, retaining 256Mi requests. The chosen cap is provisional, without runtime verification. No user corrections. The index is empty. No publication approval, commit, push, merge or deployment.

Commit subject: `increase dev memory limits for business-web and postgres`. Ready MR title: `DevOps-950 Increase dev memory limits for business-web and postgres`. Body, proposal and snapshot retained under `~/ai-data/gitlab-workflow/DevOps-950/youdo.business/` (16 KiB) for publication verification.

`git diff --check` and Helm lint passed. Structural comparison of all 32 rendered resources matched exactly after adjusting only the two expected limits. MR dev/test jobs are manual. Master enables automatic production deployment.

### Revised proposal

The user requested 512 MiB memory requests for both components. This supersedes retaining 256Mi requests. Final requests are `512Mi`, limits `1Gi`, adding 512Mi total requested per stand. Revised commit `increase dev memory requests and limits for business-web and postgres`, MR title `DevOps-950 Increase dev memory requests and limits for business-web and postgres`. The updated body and `snapshot-v2.json` in the same directory (20 KiB total) replace the original proposal for approval. Diff check, empty index check, Helm lint and comparison of all 32 resources passed again with exactly four changed fields. Awaiting publication approval.

### Publication verified

User approved the revised four-field diff with `Да`. The v2 snapshot matched before staging. Full staged diff contained only `devops/dev.yml` for PostgreSQL and business-web (256Mi/256Mi to 512Mi/1Gi each). Committed tree matched the index at `b420233429e6bf6e14303c57e94308f82558e2d2` on base `906e2a956e526a41bf8e74a8947af3ed81a282ca`. Source pushed, checkout clean. [Ready MR 4076](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/merge_requests/4076) to master verified against approved source, SHA, title and body. [Pipeline 146776](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/pipelines/146776) created. No merge or deploy. First proposal adjusted for user-requested reservations, naming and Ready status accepted without correction. Publication complete.

## Controller memory proposal

The user chose shared defaults instead of a VK-only override and explicitly authorized removing the obsolete DevOps-888 local Consul path change. Verified only the old path differed, restored that line and verified a clean file. No state operation. Used the main checkout, no extra worktree. Created `DevOps-950-increase-ttl-controller-memory` from `origin/master` at `52ec09814b8d788349ea215c77fa2d4ee5519e0e` in `sysadmins/infra-tf`. The only diff is `modules/k8s-ttl-controller/variables.tf`: request 64Mi to 128Mi, limit 128Mi to 512Mi, CPU unchanged. Both dev and vk-test use the defaults.

Commit proposal `increase memory request and limit for k8s-ttl-controller`, Ready MR title `DevOps-950 Increase memory request and limit for k8s-ttl-controller`, literal body and snapshot at `~/ai-data/gitlab-workflow/DevOps-950/infra-tf/` (16 KiB for verification). First local diff matches requested scope. Index empty. Diff check and fmt passed, isolated Terraform 1.9.4 validate and one mocked provider test passed. Chart 0.4.0 rendered the intended values. MR paths trigger validate and plan for prod and vk-test. Apply is manual. Publication pending explicit approval, no remote changes.

### Target verification

On master `52ec098`, `dev` has Yandex storage and load balancer settings but both providers use `var.kubeconfig_path` without a pinned context. The local default pointed at the historical Yandex API `10.16.28.49`. Reachability was not tested. The local backend cache still names `terraform/yandex-dev-k8s-a` after the source reverted to `terraform/yandex-k8s-dev`. No reinitialization. `vk-test` pins `vk-ms1-k8s-test`. Correction to the earlier environment table: prod uses `KUBECONFIG_SELECTEL_INFRA` and `terraform/selectel-k8s-infra`, not VK. Publication is still pending.

## VK-test-only revision

On 2026-12-25 the user reported merging youdo.business MR 4076. Deployment was not checked. The user narrowed the controller change to vk-test, superseding the shared default proposal. Announced and reused the existing infra-tf checkout and branch on verified master 52ec098. Only the two previously proposed module defaults were reverted. The sole diff adds resources to `vk-test/k8s-ttl-controller.tf`. Index empty, no open matching MR or remote branch. Git diff check, fmt and isolated Terraform validate passed. Two mocked plans and Helm 0.4.0 renders verified request/limit 128Mi/512Mi in vk-test and 64Mi/128Mi in dev, CPU request 10m in both. No live plan or apply. MR validate and plan target vk-test only. Apply remains manual.

Revised commit `increase memory request and limit for k8s-ttl-controller in vk-test`, Ready MR `DevOps-950 Increase memory request and limit for k8s-ttl-controller in vk-test`. Humanizer pass before saving the Russian body. Retained v2 proposal, body and snapshot beside original evidence (28 KiB total) for publication review. No publication approval.

The user suggested removing dev. Its 59 tracked files are outside this diff. CI has no dev job and the previous recovery was retired after migration to VK. No direct reference to the dev root found in vk-test or prod. External consumers and ownership of the two historical Consul paths remain unverified. No backend changes.

### VK-test publication on 2026-12-25

The user approved the displayed vk-test-only diff with `Да`. The v2 snapshot matched before staging. Full staged diff passed whitespace checks and added only the ten reviewed lines in `vk-test/k8s-ttl-controller.tf`. Commit `28bb4d93c5d03f1cf0880650aab4cd44a31d84ac` matched the staged tree on master base 52ec098. Source branch pushed, checkout clean. Created and independently verified [Ready MR 240](https://gitlab.youdo.sg/sysadmins/infra-tf/-/merge_requests/240) to master against the v2 title, description, source and SHA. Squash off, remove source on merge enabled. [Pipeline 147057](https://gitlab.youdo.sg/sysadmins/infra-tf/-/pipelines/147057) running at verification. No merge, apply or dev removal authorized or performed.

### MR 240 plan inspection

[Job 3414468](https://gitlab.youdo.sg/sysadmins/infra-tf/-/jobs/3414468) succeeded on 28bb4d93. Pipeline 147057 validation and code review succeeded, apply remained manual. Zero adds, two in-place changes, zero destroys. Controller request 64Mi to 128Mi, limit 128Mi to 512Mi, CPU 10m unchanged. The other change is `object.spec.rolloutRestartTargets` from null to an empty list for `dynamic_inventory_secret["registry-youdo-sg"]`. The same diff was present in [MR 234 job 3411366](https://gitlab.youdo.sg/sysadmins/infra-tf/-/jobs/3411366). Existing vk-test/dynamic-inventory.tf explicitly selects an empty list for that key. No restart target added. No apply performed.

### VK-test apply verified on 2026-12-25

The user ran [apply 3414469](https://gitlab.youdo.sg/sysadmins/infra-tf/-/jobs/3414469) in MR pipeline 147057 on 28bb4d93. GitLab confirmed success at 00:44:26 MSK, zero added, two changed, zero destroyed. MR 240 merged as 40dcc856. The separate master apply 3414630 remained manual. Read-only inspection in vk-ms1-k8s-test confirmed one updated, ready and available replica. Pod k8s-ttl-controller-5848b5888-pzgjb started at 00:44:21 MSK with memory request 128Mi, limit 512Mi, CPU request 10m and zero restarts at inspection. This observation does not establish long-term memory stability. The dev directory proposal remains separate.

## Separate dev removal

On 2026-12-25 the user requested a separate MR to remove infra-tf/dev. Announced and created `DevOps-950-remove-legacy-dev` from fresh origin/master 40dcc8564f4eac61e262aee8125eb9ceb913d298. No matching remote branch or open MR. The diff removes exactly all 59 tracked dev files (4683 lines), preserves all 26 ignored local files, and leaves the index empty. Diff check passed. No changes to vk-test, prod, modules or CI. No active dev root callers identified in the inspected infra-tf, Jenkins, CI templates, automation-services and yandex-tf checkouts. Historical docs and a module comment remain. Other callers unknown.

Read-only Consul inspection showed 89 managed instances in terraform/yandex-k8s-dev serial 129. This does not establish live resource status. The other backend terraform/yandex-dev-k8s-a belongs to yandex-tf/test-k8s. No state modifications or destroy. CI paths exclude dev from Terraform jobs. Current shared template enables Code Review on branch and MR. The deleted vmalertmanager file contains a previously recorded webhook credential. History retains it and the existing rotation item remains open.

Proposed commit `remove legacy Yandex dev configuration`, Ready MR `DevOps-950 Remove legacy Yandex dev configuration` to master. Humanizer pass before saving body. Proposal, body, file diff summary and snapshot retained in `~/ai-data/gitlab-workflow/DevOps-950/infra-tf/remove-dev/` (28 KiB) for publication verification. First local scope matches request. No staging, commit, push or MR pending diff approval.

### Dev removal publication

The user approved the reviewed deletion with `Да`. The snapshot matched before staging. Full staged diff verified against all 59 approved paths, 4683 lines removed, no other changes. Commit `63bbe14f491e33501748bd6945e6159995fe6f1a` matched the staged tree on 40dcc856. Source branch pushed, checkout clean, 26 ignored local files preserved. [Ready MR 241](https://gitlab.youdo.sg/sysadmins/infra-tf/-/merge_requests/241) verified against the source, target master, SHA, title and body. Squash off and source deletion on merge enabled. GitLab reported 59 changes, mergeable, no conflicts and no pipeline. The Code Review rule matches but only uses the .post stage. No review run verified. No merge or state changes.

## Closure on 2026-12-25

The user merged MR 241 and closed [DevOps-950](https://youtrack.youdo.com/youtrack/issue/DevOps-950). YouTrack GET confirmed Fixed and a resolution timestamp. Fetched origin/master at 28b670c contains 63bbe14 and no dev tree. Only vk-test calls the TTL controller module. No open DevOps-950 items remain in TODO. No state cleanup or further deployment performed.
