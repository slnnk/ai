---
system: dev-deployment
status: verified
checked: 2026-12-23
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
