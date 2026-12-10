---
system: nomad-test
status: verified
checked: 2026-12-09
tags: [nomad, capacity, scale-down, devops-932]
---
# DevOps-932: VK test Nomad client scale-down assessment

## Task

[DevOps-932](https://youtrack.youdo.com/youtrack/issue/DevOps-932) tracks reducing the client pool in the VK Cloud `vk-test` Nomad cluster.

## Findings

- On December 3 at 18:38 MSK, all eight clients were eligible. The read-only placement assessment found that the affected workloads could fit on the remaining seven in each single-client scenario. The estimated remaining memory was 36.2 GiB. With `08` excluded, the estimate left 43,444 MHz of CPU versus 38,660 MHz with `06` excluded. The initial explanation highlighted the `06` scenario without explaining that it was the lower-headroom case. After the user's question, the agent recommended `08`. On December 9 the user confirmed that `08` was the agreed choice.
- Nomad records that drain on `vk-ms1-nomad-agent-test-08` completed on December 3 at 23:25:48 MSK. The December 9 read-only API check found that `08` is `ready` and `ineligible`, with no allocations. Seven clients are `ready` and `eligible`, including `06`.
- YouTrack was `In Progress` with no comments or MR link on December 9. The initial lookup missed the December 3 assessment because it searched task-linked records. The user supplied the `06`/`08` clue, which located the assessment in session `01a23c8d-5e3b-77e3-b4d4-94b871703f07`.

## Status

The schedulable pool is down to seven clients. Client `08` remains registered and online. The discussion and cluster state were verified on December 9 using the local session and read-only Nomad API requests.

## Six-client assessment after stopping test15

Live Nomad read-only queries on December 9 at about 00:11 MSK found 16 matching test15 jobs stopped and no active test15 allocations. The seven ready and eligible nodes carried 421 running allocations (400 service and 21 system) with 384,588 MiB reserved. Removing any one eligible client leaves 385,800 MiB of allocatable memory on six nodes. The three system allocations on the removed node reserve 868 MiB and do not need replacement on the remaining nodes. The result is a reserve of 2,080 MiB (2.03 GiB, 0.54%). CPU headroom is 23,424 MHz, or 18,640 MHz if client `06` is removed.

A read-only placement model found a resource-feasible assignment for each candidate with existing allocations on the six destination nodes held fixed. It accounted for CPU, reserved RAM, reserved disk, fixed ports, host separation and observed Consul/Vault version constraints. Nodes with CSI workloads were modeled using the presence of the plugin. This does not predict the scheduler's actual choices, physical disk or memory use, or the time to reconnect storage.

Client `03` has 58 service allocations to move and no local MSSQL job. Its three Elasticsearch CSI volumes serve `test`, `test10` and `test14`. All three volumes were schedulable and the CSI plugin was healthy on each eligible node. The placement example for `03` left 285–433 MiB of reserved memory headroom per destination. Client `01` avoids CSI relocation but currently hosts `mssql-test5` and `mssql-test14`. Neither task declares persistent mounts or ephemeral disk migration. The December 7 inspection found their data files in container writable layers.

Six clients are feasible for the observed reservations with very limited room for deploys or a node failure. No drain or shutdown was performed for this assessment. The same issue continues to track the scale-down.

## Terraform MR for client 08

The initial request said to power off `08`; the user clarified before edits that the client should be removed. The user approved local work on `sysadmins/vkcloud-tf`, branch `DevOps-932-remove-nomad-agent-08` from `origin/master` at `76ea4b9`. The patch removes only the `nomad-agent-test-08` map entry from `test/additional-variables.tf` (12 lines). The expected plan removes the VM, boot volume, network port and Ansible host record. The test hosts output also loses the removed host. The entry declares no data disks.

`git diff --check` and recursive `terraform fmt -check` passed. A standalone Terraform console comparison confirmed exact equality of the other 18 entries. Full validation and live planning are in MR CI. On MR creation the affected jobs are `validate:fmt`, `validate:test`, `plan:test` and `Code Review`; the last can post MR comments. `apply:test` is manual on the default branch. The proposed and published commit subject is `remove nomad test agent 08`, and the Ready MR title is `DevOps-932 remove nomad test agent 08`. The exact body and reviewed snapshot are in `/home/slnnk/ai-data/gitlab-workflow/DevOps-932/vkcloud-tf/` (16 KiB, retained as publication approval evidence).

After reviewing the diff, the user explicitly approved publication. The snapshot matched, the full index contained only the approved 12-line deletion, and the commit reproduced that diff. The source branch was pushed as `488b375e24552253f586bbd398b4a9bcfece67a5`. Ready [MR !18](https://gitlab.youdo.sg/sysadmins/vkcloud-tf/-/merge_requests/18) was published to `master` and read back with the exact branch, commit, title and description. [Pipeline 145071](https://gitlab.youdo.sg/sysadmins/vkcloud-tf/-/pipelines/145071) was running at verification. The local checkout was clean. Merge and apply were outside the approved publication.

The user later confirmed that they applied the change and the VM was deleted. GitLab shows MR !18 merged as `8e5f6fae` and [master pipeline 145072](https://gitlab.youdo.sg/sysadmins/vkcloud-tf/-/pipelines/145072) successful. The [apply:test trace](https://gitlab.youdo.sg/sysadmins/vkcloud-tf/-/jobs/3359929) records completed destruction of the VM, boot volume, network port and Ansible host for `nomad-agent-test-08`, with `0 added, 0 changed, 4 destroyed`.

## Task metrics: DevOps-932-vkcloud-tf

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "DevOps-932-vkcloud-tf",
  "created": "2026-12-09T01:11:56.349488+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "code",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Both approvals recorded, first local diff matched clarified scope, MR !18 and exact SHA verified.",
  "updated": "2026-12-09T01:14:23.541502+03:00"
}
```
