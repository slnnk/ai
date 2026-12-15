---
system: knowledge-base
status: verified
checked: 2026-12-15
tags: [todo, verification]
---
# December backlog verification

## Task

The user identified DevOps-904 as work completed under another ticket and requested a review of the entire backlog. The December 15 snapshot had 99 open entries, including 95 company entries. The scope was read-only investigation and local knowledge maintenance.

## Summary

Five entries were verified and six were superseded or cancelled. The updated [backlog](../../../../TODO.md) retains 88 entries, including 22 whose scope or evidence changed. A closed parent issue alone was insufficient to close an independent follow-up. No repository implementation, remote edit, build, credential change or deployment was performed. The local Russian snapshot at `~/ai-data/todo/review-2026-12-15.html` retains one reason and source per original row. It is a dated audit result, not a second live backlog.

## Evidence for closures

- 26. `youdo.business` default branch `8ae55ade41` contains both the public ingress and the HTTPS `AuthRedirectUrl` template with `{buildId}`. Commit `0e810db4b` introduced the template. The item concerned persistence in source.
- 30. [DevOps-886](2026-10-07-dev-deployment-devops-886-ttl-controller.md) recorded an expiry test. `jenkins-pipelines` at `1c9c9f31b` applies TTL at namespace creation before service deployment. In VK, the controller had one ready replica and the one visible Jenkins namespace had `8d`. No deliberate failure or new expiry test. Monitoring orphan Helm records remains separate.
- 46. [Moderation BERT](2026-11-16-nomad-test-moderation-bert-missing-vault-secret.md) passed prestart. The main task has run since November 19 with zero restarts. No inference about who changed the secret or template.
- 47 and 48. September diagnostics concerned the previous Yandex agents and scale-down. The VK role templates checked at `automation-services` `5a667d1172` do not set `log-queries`. Seven VK clients were ready. None of the three named job families appeared among 329 jobs returned by the default namespace query. This retires the old host and job cases without claiming a repair. Nomad version and sizing remain separate.
- 56. [Explicit cancellation of Yandex runners](2026-11-11-automation-services-local-changes-audit.md#user-cancelled-yandex-runner-inventory-removed) supersedes the September retention decision.
- 64 and 91. The old cluster upgrade and temporary Yandex recovery inventory lost their targets. The [replacement cluster](../systems/yandex-cloud/terraform-test-k8s.md) used Kubernetes 1.35. AP-2347 is Fixed. The [December 7 scope decision](2026-12-01-knowledge-base-november-factual-rechecks.md#december-7-scope-correction) confirms the move to VK. Neither original plan is recorded as executed.
- 78. YouTrack returned Fixed for [DevOps-904](https://youtrack.youdo.com/issue/DevOps-904) and [DevOps-941](https://youtrack.youdo.com/issue/DevOps-941). The [incident record](2026-12-10-nexus-request-limit-93956044.md#devops-941-closed) verifies merged monolith !10168, Business !4021 and templates !100. Builds 3365328 and 3368275 show 2,666 to 11 requests from two monolith clients. This figure does not measure isolated workload suppression or total Nexus traffic.
- 80. The queue diagnosis was conditional on further recovery retries. The original retry was cancelled and the [batch recovery](2026-10-13-nexus-pypi-library-batch-recovery.md) covered all 32 required versions. The queue cause remains unknown.
- 98. The first natural clarification after listing the backlog reused the previously loaded startup and TODO sections. New reads covered the action-specific rules, sync and current Jenkins data. Recorded `20261215-todo-jenkins-natural-followup` against the source-reuse rule. This observation covers the follow-up only.

## Checks on retained work

- Inspected all heading paths and resolved source links, searched dated cross-task evidence and read YouTrack states and selected comments. DevOps-885 and DevOps-832 are Open. DevOps-931 is In Progress. The [current deployment map](../systems/dev-deployment/overview.md) records 18 ready applications and the generator move to `dev-single`. Build 155 established memory settings without exercising the target endpoints. The latest DevOps-832 comment asks for an applicability decision after AI QA.
- GitLab default-branch reads after local source inspection included Helm `f5a24ada79`, templates `13d4248ba1`, Business `8ae55ade41`, automation-test-yandex `aa6d340d76`, automation-services `5a667d1172`, DAGs `c93e95fa9c`, base-images `06deef797f` and yandex-tf `fe2750a451`. Docvalidation environments 440 and 441 still exist and are stopped. Three December 14 deliveries per automation-services hook returned 404 for 56, 401 for 72 and 204 for 109. Migration 332 returned `active`. The workstation's domain SSH fingerprint matches the trusted record and strict domain transport passed. Other clients are unverified.
- Nexus still permits anonymous repository reads. Last H2 backup result was OK. `dags/backup_nexus.py` includes H2, configuration and blobs. No full DAG execution or restoration was verified. Runner builds 3223279 and 3223281 passed but do not expose per-container DNS resolution. The historic nginx upload failure was not replayed.
- [VK Nomad](../systems/nomad-test.md) clients report 1.5.3. The current unit template sets `KillMode=process`. VK AWX exposed three Elasticsearch templates and six schedules, none enabling weekly Elasticsearch recreation. [Jenkins acceptance](2026-10-13-jenkins-devops-892-vk-recovery-plan.md#user-acceptance-november-16) excluded Yandex-only work and deferred monitoring.
- The additional ai-qa hostname returned a 301 redirect to `https://youdo.sg`. The Temporal PVC was Bound with a legacy PostgreSQL image. [December alert decisions](2026-12-03-zabbix-alert-infra-test-noise.md#nomad-test-memory-hysteresis-rollout-2026-12-11) distinguish implemented memory alert damping from deferred investigation of resource use.

## Limits

The review used dated evidence where a live check was unavailable or unnecessary. It did not validate exposed secrets, infer rotations, exercise destructive recovery, send messages to QA, or assume successful deployments from code alone. The 88 open entries include conditional proposals and checks with insufficient evidence. Only the central backlog controls current status.

## Task metrics: todo-relevance-20261215

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "todo-relevance-20261215",
  "created": "2026-12-15T00:53:19.130004+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "audit",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "99 items checked. Five verified, six superseded, 22 updated. Validated 88 open entries in order and the dated snapshot.",
  "updated": "2026-12-15T00:57:22.543894+03:00",
  "operations": {
    "todo-cross-task-reconciliation": "2026-12-15T00:57:22.543847+03:00"
  }
}
```
