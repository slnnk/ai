---
system: knowledge-base
status: verified
checked: 2026-12-07
tags: [staleness, verification]
---
# December knowledge base review

## Summary

The December 1 snapshot contained 40 candidates. Fourteen were already covered by the [December 1 factual review](2026-12-01-knowledge-base-november-factual-rechecks.md#evidence-and-dispositions) and had left the list. On December 7, 26 original candidates remained and two more were due. The table covers the union of 42, including the handed-over system excluded from inspection.

## Scope and evidence

Reconstructed the initial cohort from KB revision `b0a616a` with the December 1 cutoffs used by `build_index.py --stale 30`. Compared it with the December 7 report before edits. Used retained job, rollout and incident records, local configuration sources, upstream documentation and bounded public or authenticated GET checks as indicated below. Historical measurements keep their observation dates. None of the four hypotheses received a new runtime test.

## Findings by note

| Note | Evidence and disposition |
| --- | --- |
| [ci-cd](../systems/android-farm/ci-cd.md) | December 1 checked app and autotest sources, the dedicated runner and pipeline 144589. |
| [ci-suites](../systems/android-farm/ci-suites.md) | December 1 source comparison identified changed suite definitions. The August counts remain historical and QA handoff stays closed. |
| [system-map](../systems/android-farm/system-map.md) | Aligned the Android map date with the November 12 decisions. Device inventory remains dated. |
| [awx-collection-dependencies](../systems/automation-services/awx-collection-dependencies.md) | The December 1 EE source and AWX controller observations stand. The subsequent [production job verification](../systems/automation-services/awx-collection-dependencies.md#production-awx-project) identified the pulled image and the build’s installed versions. |
| [local-vault-ansible-access](../systems/automation-services/local-vault-ansible-access.md) | December 1 confirmed the Ansible lookup and local versions. Token validity and LDAP grants retain the existing security follow-up. |
| [nginx-business-youdo-routing](../systems/automation-services/nginx-business-youdo-routing.md) | December 1 checked the routing templates and X-Src-Port against the prior capture. |
| [prod-selectel-nginx](../systems/automation-services/prod-selectel-nginx.md) | Verified local Selectel vhost configuration and a successful public chat-agent health response. This sample covers one route. |
| [yandex-test-nginx](../systems/automation-services/yandex-test-nginx.md) | Confirmed the local Yandex vhost and distinguished its historical upstream from the subsequent VK Jenkins recovery. |
| [content](../systems/content.md) | The October 19 incident log records user closure and a provider incident. Retained the original measurement date. |
| [gitlab-ci-deploy-dev](../systems/dev-deployment/gitlab-ci-deploy-dev.md) | December 1 checked the manual Jenkins bridge and GitLab expiry settings. |
| [jenkins-deploy-dev-b2b](../systems/dev-deployment/jenkins-deploy-dev-b2b.md) | December 1 checked the Jenkins node label, namespace TTL and two active VK namespaces. |
| [overview](../systems/dev-deployment/overview.md) | Corrected the shared doc-generator placement, catalog history and cleanup timeline using build 214, merged proposals and Jenkins revision 1c9c9f3. |
| [post-deploy-autotests](../systems/dev-deployment/post-deploy-autotests.md) | December 1 template check confirmed suffix derivation and allowed failures. Functional results retain their original dates. |
| [evaluation-service](../systems/evaluation-service.md) | December 1 verified the model configuration and pipeline. Reporting weights retain dated evidence. |
| [android-youdo4-dynamic-runner](../systems/gitlab-ci/android-youdo4-dynamic-runner.md) | Dedicated runner usage was observed. Android migration remains an untested design. |
| [dynamic-kubernetes-runners](../systems/gitlab-ci/dynamic-kubernetes-runners.md) | December 1 verified the generic VK runner. The proposed dynamic-runner design retains hypothesis status. |
| [nomad-canary-rollback](../systems/gitlab-ci/nomad-canary-rollback.md) | December 1 template check confirms bounded rollback. Concurrent deployment and production runtime remain outside that evidence. |
| [resource-groups](../systems/gitlab-ci/resource-groups.md) | December 1 checked three trigger definitions and one project’s process mode. |
| [gitlab](../systems/gitlab.md) | Checked the public sign-in and health paths. The returned 200 and 404 agree with the documented public monitoring restriction. Internal health and version remain dated. |
| [jenkins](../systems/jenkins.md) | Aligned the map date with the December 4 WebDriver evidence and distinguished it from November recovery acceptance. |
| [nexus](../systems/nexus.md) | Reconciled the incident heading with the November 5 closure and the November 26 cleaner rollout. Disk-space values remain point-in-time observations. |
| [nomad-test](../systems/nomad-test.md) | The map contains December 7 host and database measurements for agents 06 and 01. Aligned its evidence date. Other hosts retain their observation dates. |
| [sentry](../systems/sentry.md) | December 1 checked the Ready replica, deployed image, chart and S3 backend configuration. |
| [sorm](../systems/sorm.md) | Ownership transferred. Excluded from operational review under company scope. |
| [team-config-repo](../systems/team-config-repo.md) | Additional December 7 candidate. The local no-fetch check confirms indexed revision 3d96ec6. |
| [temporal](../systems/temporal.md) | December 1 checked six VK Deployments, PostgreSQL and PVC. Backup verification remains separately tracked. |
| [tracing](../systems/tracing.md) | The dated MVC tracing investigation shows filter registration and middleware. The production Content sample remains October evidence. No fresh trace sampled. |
| [apt-repositories](../systems/workstation/apt-repositories.md) | December 1 checked local source files, enabled repositories and installed packages. |
| [base-image](../systems/yandex-cloud/base-image.md) | December 1 verified the image build. Provider inventory access was denied. |
| [terraform-network](../systems/yandex-cloud/terraform-network.md) | December 1 inspected state serial 456 and seven managed instances. Historical state only. The Yandex inventory follow-up was withdrawn after the migration clarification. |
| [terraform-prod](../systems/yandex-cloud/terraform-prod.md) | December 1 inspected state serial 179 and two managed instances. Historical state only. The Yandex inventory follow-up was withdrawn after the migration clarification. |
| [terraform-public-test](../systems/yandex-cloud/terraform-public-test.md) | December 1 inspected state serial 14 and two managed instances. Historical state only. The Yandex inventory follow-up was withdrawn after the migration clarification. |
| [terraform-test-infra](../systems/yandex-cloud/terraform-test-infra.md) | Confirmed the backend path in local test-infra/main.tf. Corrected the Jenkins acceptance statement against the November 16 user decision. |
| [terraform-test-k8s](../systems/yandex-cloud/terraform-test-k8s.md) | Checked the recovery backend path in local test-k8s/main.tf. October cluster observations remain dated. |
| [youdo-chat-agent](../systems/youdo-chat-agent.md) | Corrected the public health result using a December 7 GET and separated it from the historical deploy. Bot login was not tested. |
| [youtrack](../systems/youtrack.md) | Authenticated article GET confirmed ID, title and read route. Earlier write evidence retains its original date. |
| [vmagent-consul-sd-fanout-overloads-servers](../../../../general/knowledge/consul/vmagent-consul-sd-fanout-overloads-servers.md) | Additional December 7 candidate. Checked the tagged v1.126.0 source. Corrected the wait-time advice and removed an unsupported catalog filter example. |
| [dind-daemon-json-and-cli-flag-conflict](../../../../general/knowledge/docker/dind-daemon-json-and-cli-flag-conflict.md) | Confirmed the duplicate-option rejection using local daemon validation and Docker documentation. |
| [kubernetes-executor-scale-to-zero-node-group](../../../../general/knowledge/gitlab-ci/kubernetes-executor-scale-to-zero-node-group.md) | December 1 documentation check supports the design. Scale-from-zero latency remains unmeasured. |
| [cron-d-file-ignored-missing-newline](../../../../general/knowledge/linux/cron-d-file-ignored-missing-newline.md) | Confirmed the newline requirement in Debian crontab(5). Clarified logging and the rendered-file check. |
| [vpn-packet-size-handshake-stall](../../../../general/knowledge/ssh/vpn-packet-size-handshake-stall.md) | The saved workaround is bounded. The user closed the network investigation. Hypothesis retained. |
| [home-network](../../../../personal/knowledge/systems/home-network.md) | December 1 reconciled deployment records with router and media evidence. User cancellations remain in effect. |

## Remaining evidence limits

After the review the age and hypothesis filter still returns 12 notes. These include the handed-over system, four untested hypotheses, and source or incident records whose original evidence dates still matter. The subsequent [production job verification](../systems/automation-services/awx-collection-dependencies.md#production-awx-project) closed the AWX check. The user confirmed the VK migration and the Yandex inventory follow-up was withdrawn. [Scope correction](2026-12-01-knowledge-base-november-factual-rechecks.md#december-7-scope-correction).

## Task metrics: 2026-12-07-kb-december-staleness-review

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-07-kb-december-staleness-review",
  "created": "2026-12-07T14:50:21.719515+03:00",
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
  "evidence": "Reconciled 40 original candidates plus two additions, checked 42 dispositions including the ownership exclusion, corrected current-state claims and closed the December review.",
  "updated": "2026-12-07T14:50:21.719569+03:00"
}
```
