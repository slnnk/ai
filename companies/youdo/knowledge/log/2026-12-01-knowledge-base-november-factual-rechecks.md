---
system: knowledge-base
status: verified
checked: 2026-12-01
tags: [staleness, verification]
---
# Knowledge base: November factual rechecks

## Summary

The 23 outstanding records from the [November review](2026-11-04-knowledge-base-monthly-review.md#status-and-risks) were reconciled. Updated 22 notes. The remaining SSH recipe keeps its existing bounded hypothesis because the diagnostic work was closed by the user. Live checks confirmed VK Temporal and its PostgreSQL, generic VK GitLab Runner, VK Jenkins-created namespaces, and Sentry 26.8.0 with S3 configuration. The December 7 [production job verification](../systems/automation-services/awx-collection-dependencies.md#production-awx-project) completed the AWX check. The December 7 correction below records the disposition of the Yandex inventory question.

## Task and scope

Resolve the December 1 follow-up for the November cohort. Intersect the November list with the latest `build_index.py --stale 30` output. The output also includes unrelated items aged since November 4. It is not a December review of the entire KB. Exclude the handed-over map and preserve the user closures for Android suite QA handoff, the older VPN gateway work, and home-network cancellation decisions.

## Evidence and dispositions

| November record | Evidence on December 1 and disposition |
| --- | --- |
| [YC base image](../systems/yandex-cloud/base-image.md) | Fetched `e8a1dc7`. GitLab pipeline 138943 and image build 3153563 succeeded. Cloud image listing returned `PermissionDenied`; catalog presence was unverified on December 1. |
| [YC prod Terraform](../systems/yandex-cloud/terraform-prod.md), [public test](../systems/yandex-cloud/terraform-public-test.md), [network](../systems/yandex-cloud/terraform-network.md) | Fetched `yandex-tf` at `05f6a07`. Consul `terraform/yandex-{prod,public-test,network}` state serials were 179, 14 and 456, with 2, 2 and 7 managed compute instances respectively. Prod state no longer lists the old AWX instance. Provider inventory and drift were unverified on December 1. |
| [GitLab B2B deploy](../systems/dev-deployment/gitlab-ci-deploy-dev.md), [Jenkins B2B pipeline](../systems/dev-deployment/jenkins-deploy-dev-b2b.md), [post-deploy autotests](../systems/dev-deployment/post-deploy-autotests.md) | Fetched templates `2ed587d` and Jenkins `1c9c9f3`. The bridge, expiry and TTL settings and autotest suffix/failure behavior are present. The operational VK Kubernetes identity found two Active Jenkins-created namespaces. Existing functional test work remains in the dev-deployment backlog. |
| [Sentry](../systems/sentry.md) | `mks-infra/sentry` web replica Ready. Chart `33.8.0` and image `26.8.0` agree with `infra-tf` at `ec05f3e`. The live ConfigMap sets the filestore backend to S3. Storage I/O and sourcemap acceptance retain dated evidence. |
| [Android CI suites](../systems/android-farm/ci-suites.md), [Android CI/CD](../systems/android-farm/ci-cd.md) | Fetched app `cbc56b165f` and autotests `0375009a`. Suite sources changed since November 4; the August counts are historical. GitLab pipeline 144589 records the dedicated runner and successful jobs. Failed-suite retrieval retains a bounded source-job wait. QA handoff remains closed. |
| [Nomad canary rollback](../systems/gitlab-ci/nomad-canary-rollback.md), [GitLab resource groups](../systems/gitlab-ci/resource-groups.md) | Templates `2ed587d` retain the bounded rollback and `allow_failure: true`. The rollback concurrency issue remains in TODO. The three automatic production triggers retain the variable-backed resource group. GitLab reports `unordered` for `youdo.business`; other projects were outside this sample. |
| [Android runner design](../systems/gitlab-ci/android-youdo4-dynamic-runner.md), [generic runner design](../systems/gitlab-ci/dynamic-kubernetes-runners.md), [scale-to-zero recipe](../../../../general/knowledge/gitlab-ci/kubernetes-executor-scale-to-zero-node-group.md) | VK's generic Runner deployment is Ready and the app still uses the dedicated Docker tag. `infra-tf` at `ec05f3e` has the generic VK manager. Android cutover and cold-start behavior remain hypotheses. The KEDA 2.22 scaler catalog and GitLab executor documentation recheck supports the design limits recorded in the portable recipe. |
| [Business nginx](../systems/automation-services/nginx-business-youdo-routing.md) | Fetched `0a337dc5` retains the generic and questionnaire routing, and includes `X-Src-Port` from `b16b69d5`. The November 12 capture corroborates the header. Application/S3 documents retain historical evidence. |
| [AWX collections](../systems/automation-services/awx-collection-dependencies.md), [Vault Ansible access](../systems/automation-services/local-vault-ansible-access.md) | AWX resource reports Running/Successful at 24.6.1. Custom EE source `06deef7` and automation source `0a337dc5` confirm dependencies and the KV v1 fetch. Local Ansible Core 2.15.13 and user collection 6.2.1 are installed. The current job-selected EE and resolved collection versions still need evidence. Vault LDAP and token remediation stays in the Security backlog. |
| [Workstation APT](../systems/workstation/apt-repositories.md) | Local APT source files and package database confirm Chrome and VS Code setup. The GitLab CE/EE source files remain disabled. The Debian 11 container incident retains its original date. |
| [Temporal](../systems/temporal.md) | VK Kubernetes has six ready Temporal Deployments, PostgreSQL ready, and a Bound `csi-high-iops` PVC. `infra-tf` at `ec05f3e` contains the VK root. The historical Yandex API timed out. The existing Temporal TODO now tracks backup, restore and production image readiness for VK. |
| [Evaluation service](../systems/evaluation-service.md) | Fetched `a77da46`, pipeline 141678 succeeded, model configuration confirms relationships and partial uniqueness. Live reporting weights and rank bands remain dated; operational queries must read the current criteria set. |
| [Home network](../../../../personal/knowledge/systems/home-network.md) | Reconciled the historical undeployed plan with November router, resolver and media deployment records. November 26 remains the latest router runtime evidence used. User cancellations remain in force. |
| [SSH handshake stall](../../../../general/knowledge/ssh/vpn-packet-size-handshake-stall.md) | The original evidence supports a bounded workaround. The user-closed network diagnostics were left closed, and the note retains its hypothesis and date. |

## Method and status

Fetched origin refs in the existing worktrees and inspected committed files. Used GET requests for GitLab pipeline and resource-group metadata and Consul state, and `kubectl get` for bounded Kubernetes observations. No infrastructure write or test pipeline was run. Refreshed dates indicate the evidence scope shown in each note. Historical measurements retain their dates.

The AWX follow-up closed on December 7 after [production job verification](../systems/automation-services/awx-collection-dependencies.md#production-awx-project). Existing backlog owners retain unrelated functional, operational and design follow-ups.

## December 7 scope correction

The user confirmed the migration to VK Cloud. On October 20 the Yandex recovery work had already been closed after that migration. The December review incorrectly turned a limit of the historical Terraform evidence into an active inventory task. The image and state observations retain their original dates. The Yandex inventory follow-up is withdrawn. The AWX check was scoped to automation-services on production AWX at `awx.youdo.corp` and completed using job 32166. [Project scope](../systems/automation-services/awx-collection-dependencies.md#production-awx-project). [October decision](../../../../TODO.md#yandex-recovery-devops-889888--superseded-by-vk-migration).

## Reproduction

- In VK use the [existing operational kubeconfig route](../systems/dev-deployment/overview.md#basic-diagnostics) with `kubectl get ns`, `kubectl -n temporal get deploy,sts,pvc` and `kubectl -n gitlab-runner get deploy gitlab-runner`.
- In Selectel use `kubectl --context admin@mks-infra -n sentry get deploy sentry-web` and `kubectl --context admin@mks-infra -n awx get awx`.
- Keep Terraform state local to the read operation. Report only relevant serials and resource counts. Current state remains a record of Terraform ownership and needs a provider read for inventory and drift.

## Task metrics: 2026-12-01-kb-november-factual-rechecks

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-01-kb-november-factual-rechecks",
  "created": "2026-12-01T18:52:48.723666+03:00",
  "first_result": "unknown",
  "final_result": "pass",
  "state": "closed",
  "kind": "review",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Covered all 23 November records with source links and dispositions, updated 22 notes, closed the dated review, and tracked explicit runtime evidence gaps in TODO.",
  "updated": "2026-12-01T18:52:48.723711+03:00"
}
```
