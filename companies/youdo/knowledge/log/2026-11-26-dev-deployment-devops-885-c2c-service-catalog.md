---
system: dev-deployment
status: verified
checked: 2026-11-26
tags: [c2c, nomad, jenkins]
---

# DevOps-885 C2C service catalog from VK Nomad

## Task

Propose the C2C catalog for [DevOps-885](https://youtrack.youdo.com/youtrack/issue/DevOps-885) from the running VK Nomad estate. The issue calls for service `dev.yml` files and combined B2B and C2C deployments from Jenkins and GitLab. This turn covers inventory and the proposed scope.

## Evidence

- Read Nomad `/v1/jobs?namespace=*` and `/v1/allocations?namespace=*` against `vk-test` on 2026-11-26. Namespace `default` had 346 jobs with 447 allocations in client status `running` and desired status `run`. Grouped job IDs by the C2C stand suffixes `-test` and `-test1` through `-test7`. Twenty job families appeared on all eight stands. This confirms scheduler state.
- Fetched Jenkins `master` and inspected [deploy-dev-b2b.groovy at 1c9c9f3](https://gitlab.youdo.sg/sysadmins/devops-tools/jenkins-pipelines/-/blob/1c9c9f31bdcd510ff4693ead9669086e88a14a90/config/deploy-dev-b2b.groovy). Its thirteen services include four C2C stand job families, `docvalidation`, `fns`, `youdo-kyc` and `youdo-sms-service`.
- The `youdo` job has separate web and service groups. `elasticsearch` is present on all eight stands. Redis and LogReader use stand-specific groups within aggregate jobs. Small MSSQL Nomad jobs cover five C2C stands. The other three use the large VK MSSQL stand hosts documented in the [Nomad test map](../systems/nomad-test.md).
- The [DevOps-899 rollout](2026-10-15-jenkins-devops-899-monolith-microservice-recovery.md) demonstrates monolith coupling for Fns, Docvalidation, Antifraud, Attribution, Badgekeeper, BruteforcingDetector, Escrow and UserInsurance. The [DevOps-884 rollout](2026-11-19-dev-deployment-devops-884-all-services-plan.md#completed-and-verified) provides shared Kubernetes deployments for the Escrow router and UserInsurance Gotenberg, among others.

## Proposed catalog

| Scope | Nomad job families |
| --- | --- |
| First independent C2C environment | `youdo`, `cerberus2`, `youdo-content`, `youdo-static`, `featuretoggle`, `socketChat`, `broadcast` |
| Extend to the remaining regularly deployed C2C services | `antifraud2`, `attribution`, `badgekeeper`, `bruteforcingdetector`, `escrow-tinkoff`, `userinsurance`, `youdo-front-landings`, `youdo-help` |
| Reuse in combined B2B and C2C catalog | `docvalidation`, `fns`, `youdo-kyc`, `youdo-sms-service` |
| Stand infrastructure | `elasticsearch`, with MSSQL, Redis and RabbitMQ provisioning and routing to verify separately |
| Optional stand-specific services | `youdo-call-masking` on test2, `youdo-trackingpixel` on test5, `youdo-chat-agent` and `youdo-mcp` on test7 |

Propose reusing the shared `dev-single` dependencies, including the Escrow router and Gotenberg. Bank callback routing still needs separate verification before use. Select the first functional scenario and resolve isolated MSSQL, Elasticsearch, Redis and messaging before treating the monolith pilot as independently deployable. Application health, `dev.yml` readiness and full scenario coverage remain unverified.

## Required and optional services proposal

The user proposed a required C2C set with `youdo-static` and an optional `youdo-trackingpixel` entry. A GitLab job in a required project should deploy the required set through Jenkins. A job in an optional project should deploy the required set plus its own service. These examples describe the proposed behavior. The full list and the defaults for combined B2B and C2C deployment are still open.

Jenkins master `1c9c9f3` already resolves the primary service using `GITLAB_PROJECT_ID`, computes the deployment order for the form and pipeline, and upgrades only the primary plus missing releases on repeat runs. Its current service selection adds the entire catalog. Proposed change: store required or optional status in the Jenkins catalog and use one selection rule for the form and pipeline. Install the required set on first deploy and include the selected primary once. On repeat deploy, keep existing releases in the namespace, including optional releases installed by earlier runs.

The user asked about selecting `b2b`, `c2c` or `b2b + c2c` in Jenkins. Proposed behavior: select the mode before the primary service and versions. Offer only primary services available in the selected mode. The combined mode uses the union of the required sets, with shared services included once. Each mode includes the selected primary, even when it is optional. Pass the same mode to Jenkins from GitLab, with a default to preserve existing B2B triggers. The catalog and GitLab defaults for new projects remain proposals.

## Status

Inventory and proposal delivered. Implementation remains open in the [central backlog](../../../../TODO.md). No deployment or tracker write was performed.

## Task metrics: DevOps-885

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "DevOps-885",
  "created": "2026-11-26T23:37:05.591507+03:00",
  "first_result": "unknown",
  "final_result": "unknown",
  "state": "open",
  "kind": "investigation",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "VK Nomad jobs and running allocations plus upstream Jenkins catalog verified for scope proposal",
  "updated": "2026-11-26T23:37:05.591556+03:00"
}
```
