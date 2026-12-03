---
system: dev-deployment
status: verified
checked: 2026-11-19
tags: [kubernetes, helm, gitlab-ci, devops-884]
---
# DevOps-884 shared services rollout assessment

## Task

## Context

## Actions

## Findings

## Changes

## Open items

Independent source review checked Houston Host isolation, the router registration/callback pairing, ai-qa cutover, exact legacy image handoff and concurrent namespace bootstrap. Findings are incorporated above. Inventory and table comparison confirmed 19 unique matching services. The implementation proposal remains open in the central backlog. All commands and the reviewer finished.

## Portable lesson

none
## Summary

The original assessment covered 19 applications. The rollout counted 17 applications in permanent namespace `dev-single` on 2026-11-23, with sixteen Ready as of 2026-11-24. On 2026-11-26 the user requested a plan to move `youdo-business-doc-generator` from ephemeral B2B to one shared replica, bringing the planned scope to 18. [Cutover plan](#doc-generator-shared-cutover-plan-2026-11-26). The user confirmed on 2026-11-19 that `ai-qa` stays in `dev-ai-qa`; moving its image publication to Nexus remains separate. The user waived the S3 upload/download acceptance test for chat-content.

## Resumption checkpoint

Historical checkpoint from 2026-11-23 Moscow time. The rollout for [DevOps-884](https://youtrack.youdo.com/youtrack/issue/DevOps-884) covers 17 shared services in the permanent `dev-single` namespace. Deployment evidence below is from 2026-11-19. Read this checkpoint and the existing central TODO entry first. Refresh mutable GitLab refs, deployed state and any current approval before acting.

### Completed and verified

The 2026-11-24 Kubernetes read showed **15 of 17 Ready releases**. [Daily job 3317173](https://gitlab.youdo.sg/data/daily-compilations/-/jobs/3317173) added the fifteenth release. [DebuggingEvents job 3317130](https://gitlab.youdo.sg/youdo/microservices/DebuggingEvents/-/jobs/3317130) added the fourteenth release. [Mailer job 3317120](https://gitlab.youdo.sg/youdo/mail/mailer/-/jobs/3317120) added the thirteenth release. [Call service job 3316966](https://gitlab.youdo.sg/youdo/microservices/youdo-call-service/-/jobs/3316966) added the twelfth release. [Textvalidation job 3316957](https://gitlab.youdo.sg/youdo/microservices/textvalidation/-/jobs/3316957) added the first service with its own PostgreSQL. [TaskQualityControl job 3316899](https://gitlab.youdo.sg/sysadmins/taskqualitycontrolfortest/-/jobs/3316899), [HoustonV2Mock job 3316923](https://gitlab.youdo.sg/youdo/mock/houstonv2mock/-/jobs/3316923) and [recommendations mock job 3316946](https://gitlab.youdo.sg/sysadmins/youdo_recommendations_mock/-/jobs/3316946) added three releases to the seven recorded below. Count `chat-content` as one release with two components. RabbitMQ is common infrastructure. `ai-qa` stays in `dev-ai-qa`.

| Shared release | Merged MR | Verified dev result |
| --- | --- | --- |
| geocoder | [!57](https://gitlab.youdo.sg/youdo/microservices/geocoder/-/merge_requests/57) | Jobs 3310062 and 3310071 succeeded. Internal `geocoder.dev.youdo.corp`, port8080, `/hc` and test geocoding returned200. |
| BlackListedEmailChecker (blec) | [!6](https://gitlab.youdo.sg/youdo/BlackListedEmailChecker/-/merge_requests/6) | Job3310289 succeeded, internal fixture results correct. Uses internal .NET 2.1 SDK and runtime, cache under /tmp. |
| tinkoff-e2c-sign-service | [!13](https://gitlab.youdo.sg/youdo/microservices/tinkoff-e2c-sign-service/-/merge_requests/13) | Job3310441 succeeded, internal `/health`200, port8080. Signing operation remains untested. |
| pechkin | [!238](https://gitlab.youdo.sg/youdo/mail/pechkin/-/merge_requests/238) | Job3310886 succeeded, 3/3 Ready, internal root and example HTML200. `npm start` binds3005, so values use3005. Test mode `production=0` bypasses the production unsubscribe generator. |
| chat-content | [!14](https://gitlab.youdo.sg/youdo/chat-content/-/merge_requests/14) | Job3310972 succeeded, both components at1.1.17 and internal `/debug/vars`200. User waived the S3 upload/download check. |
| escrow-tinkoff-router | [!52](https://gitlab.youdo.sg/youdo/microservices/escrow.tinkoff/-/merge_requests/52) | Job3310988 succeeded, one Ready router, private `/hc`200. Both ingress hosts are in the release. Public edge and callback acceptance remain open. |
| userinsurance-gotenberg | [!77](https://gitlab.youdo.sg/youdo/vsk/youdo.userinsurance/-/merge_requests/77) | Job3311017 succeeded, Ready with internal `/health`200, image8.21.1. User waived PDF conversion verification. |

The shared namespace installation and repeat application upgrades were verified. Namespace Helm revision1 persisted across the recorded app redeploys. Shared CI master `c74bea9` has all four merged template changes: [!93](https://gitlab.youdo.sg/sysadmins/devops-tools/gitlab-ci-templates/-/merge_requests/93) single bootstrap with common values, [!94](https://gitlab.youdo.sg/sysadmins/devops-tools/gitlab-ci-templates/-/merge_requests/94) universal `APP_IMAGE_PUBLIC_NAME`, [!95](https://gitlab.youdo.sg/sysadmins/devops-tools/gitlab-ci-templates/-/merge_requests/95) optional manual dev job, [!96](https://gitlab.youdo.sg/sysadmins/devops-tools/gitlab-ci-templates/-/merge_requests/96) timeout7m. A fresh consumer MR verified `allow_failure: true` on the actual job. Scheduling of later stages during an already-running dev job was not independently exercised.

YouTrack readback confirms fourteen struck service names and sixteen approved comments. The dedicated **Merge Request** field contains all twenty-one verified DevOps-884 links. For future updates use that field for MR links and keep deployment marks in the description. The template comment is 74-125683 and the seven service comment IDs are 74-125685 through 74-125691. The format is a repository heading followed by a linked MR number and short change description, separate comments by service.

### Pending decisions and resumption order

1. **Current service batch:** `taskqualitycontrol` and `houstonv2mock` are Ready in dev-single from [MR !12](https://gitlab.youdo.sg/sysadmins/taskqualitycontrolfortest/-/merge_requests/12) and [MR !22](https://gitlab.youdo.sg/youdo/mock/houstonv2mock/-/merge_requests/22). Gotenberg and the Escrow router are also deployed. Remaining services are listed below.
2. **Helm runtime options MR published.** [helm-charts !7](https://gitlab.youdo.sg/sysadmins/helm-charts/-/merge_requests/7) contains two reviewed commits for component command/args and file configuration/mounts. CI passed and GitLab reports no conflicts against master. Merged as f5a24ad; the daily-compilations values were rendered against the new master. Model init and PostgreSQL lifecycle work remain separate.
3. **Escrow public edge is a separate scoped change.** The router Helm values already declare `t-escrow-router.dev.youdo.corp` and `t-escrow-router.dev.youdo.sg`. The last public probe returned301 to youdo.sg. A future `automation-services` MR should use `inventories/yandex/group_vars/balancers_test` to forward the public host to Traefik with the original `Host`, allowing only the known callback and notification routes. Registration stays private because it lacks authentication. The router has one serving instance and process-local registrations; test a new registration and callback reaching the same instance. Do not move existing bank test traffic or change primary C2C values without an approved rollout. Recheck edge config, which was last inspected at `60fc7e85`.
4. **Keep the main `userinsurance` and `escrow.tinkoff` workloads per C2C stand.** Their shared Gotenberg and router jobs already work independently. Main values/catalog changes are deferred. On future C2C wiring check same-cluster reachability before using the stable Service DNS; configure `Policy__GotenbergServiceUrl` and `Router__Url` separately. The user waived the Gotenberg PDF test.
5. **ai-qa registry work is separate.** Keep `dev-ai-qa`. The proposed Nexus migration in `~/git/ai-qa` changes its image publication/login, preserves image digest and verifies controller/worker image selection. The proposed repo base was `d559872`; refresh before proposing edits. The migration was discussed, not implemented or approved for rollout.

### Remaining shared services

| Service | Main decision or work |
| --- | --- |
| subcategory-predictor | Next Data service. Draft plan for shared component initContainers, two model artifacts, VK Eventum via Kafka REST and optional chart-first rollout sequencing below. |
| moderation-bert | Data group. Confirm release source at tag0.1.6, model/S3/ClickHouse prerequisites and cold-start timing. |

### Conventions and permission checkpoint

- Use one application chart, `helm-charts/microservice`, for GitLab and Jenkins. Preserve mode-specific CI rules, standard upstream image build and optional manual `deploy dev`. Legacy repositories may need explicit same-pipeline image handoff.
- For each PostgreSQL-backed service in dev-single, use the existing B2B chart pattern with a separate in-cluster PostgreSQL StatefulSet, Service and PVC owned by that service release. Validate first install, migration order and PVC reuse on upgrade. [User decision](#per-service-postgresql-for-dev-single-2026-11-23).
- Internal dev ingresses use `.dev.youdo.corp`. Router has the explicit public test exception `t-escrow-router.dev.youdo.sg`. Use an actual listener/readiness port. For non-root ASP.NET Core set `ASPNETCORE_URLS` and container port8080; other apps may already listen on another suitable port.
- Leave CPU requests and limits at chart defaults; omit `cpu` and `cpuLimit` in new dev values. Keep app boot environment and tested resource sizing. Existing services remain outside incidental cleanup.
- Bootstrap uses shared CI overrides rather than a separate namespace values file. RabbitMQ is common, with `emptyDir`, and no management Ingress. Registry/Vault sync and RabbitMQ readiness gates were exercised. Namespace-specific application deploys reuse the release.
- Pending note from user: shared `dev/logreader/LogreaderConnectionString` was reported incorrect. Geocoder's bind failure was a separate port issue and current health/geocoding succeeded. Any Vault change needs an exact source/destination proposal and explicit approval. App credentials already provisioned for geocoder and chat-content.
- Keep previous approval evidence scoped to the action already taken. The user's additional explain-before-edit rule was session-only; resume with the current AGENTS.md repo edit, publication and external-write gates. No queued local commands, automation or deployment started by the agent remains active.

## Doc generator excluded from dev-single (2026-11-23)

Superseded by the [2026-11-26 cutover plan](#doc-generator-shared-cutover-plan-2026-11-26).

The user removed `youdo-business-doc-generator` from the shared rollout after confirming that the Jenkins B2B catalog already includes project 527. Both repository master refs matched GitLab. Jenkins build 145 deployed the generator as a catalog dependency. Its current B2B rollout continues through Jenkins. The earlier shared-release proposal below is historical. The updated scope is 17 services, with seven previously verified and ten remaining. The next service is `taskqualitycontrol`, followed by `HoustonV2Mock`. The YouTrack description still listed the generator at the last read. This decision was recorded in the knowledge base and TODO. No repository work or deployment was started.

## Context and common changes

Sources: [accepted inventory](2026-11-17-nomad-test-devops-884-shared-service-inventory.md#target-dev-kubernetes-inventory-user-decision-november17), [first ten and CI decisions](2026-11-17-dev-deployment-devops-884-first-ten-assessment.md), [ai-qa rollout](2026-11-12-ai-qa-devops-918-vk-helm-deployment-plan.md).

- In `gitlab-ci-templates` and `helm-charts`, make the first deploy install the namespace Helm release from common values, including registry and Vault integration. Remove TTL using existing ai-qa overrides. Serialize first installs across projects around the shared Helm release; project-local resource_group alone does not do this. Reuse the deployed namespace release on later jobs. Verify failed/pending install handling and gate app deployment on registry/Vault readiness, including image pulls and required secret paths for each service. Preserve existing template consumers and their namespace lifecycle outside dev-single.
- Add a stable per-service Helm release and a manual dev job. Preserve existing build, test, release, staging and production rules. For standard v3 projects use MR plus the existing release mode (semver tag for manual, master for auto). For legacy pipelines, publish a pipeline-specific MR tag or digest and hand the exact same-pipeline build/release image to the dev job using explicit job dependencies and metadata. Keep each service’s release tag convention, including staging-* for taskqualitycontrolfortest, and prove the effective jobs in MR/tag/master. Avoid updating shared latest tags from the MR-only path. Gotenberg is the pinned upstream image and needs no dedicated image build.
- Preserve service paths and per-stand behavior. Check routing from a representative ephemeral namespace before switching a group of consumers. Keep existing endpoints available while validating the new ones. Any consumer switch is a separate rollout step. Use test credentials and endpoints for payment, telephony and outbound mail checks.

## Proposed service plan

| Wave | Target | Change and dependencies | Acceptance check |
| --- | --- | --- | --- |
| 1 | geocoder | Pilot: standard v3, single API, Yandex/DaData and Exceptional logging settings. | First install and redeploy, /hc and one test address lookup. |
| 1 | youdo-business-doc-generator | Adapt existing values and route from old Jenkins dev flow for this service. Auto/master. S3 and Vault. | Generate a document and check its S3 object. |
| 1 | chat-content | Deploy uploader and downloader with their own images and S3 configuration. | Both components Ready and both /debug/vars endpoints respond through internal ingress. User waived S3 upload/download. |
| 1 | tinkoff-e2c-sign-service | Use existing web image and signing material access from the image; confirm configured path. | /health and a test signature verified by its consumer. |
| 1 | BlackListedEmailChecker | Supply domain-list network access and a writable cache. Select an actual readiness route or TCP as appropriate. | Refresh list and validate blocked and allowed fixture domains. |
| 1 | pechkin | Preserve templates; keep the reachable test unsubscribe endpoint or make it configurable if the URL changes. | Render a message and exercise unsubscribe link generation. |
| 2 | HoustonV2Mock | Add scoped MR build beside legacy master/tag builds. Preserve per-stand Host parsing. The current regex only matches test stand labels. Agree compatible dev hostnames or update the regex together with ingress and consumer URLs. | Seed the same fixture key with different values from two actual dev stand URLs, check both interfaces and re-seeding after restart. |
| 2 | youdo_recommendations_mock | Existing single image, legacy master/tag jobs. Preserve no-attestation and writable JSON fixtures, with one instance for fixture consistency. | Call task, contractor and similar-task fixture routes. |
| 2 | taskqualitycontrol | Source sysadmins/taskqualitycontrolfortest, confirmed by live image. Existing single image, legacy master/tag jobs and in-memory fixtures. | Seed via POST /evaluation/testdata and test POST /evaluation. |
| 2 | userinsurance-gotenberg | Deploy only Gotenberg 8.21.1 on port 3000 from youdo/vsk/youdo.userinsurance, keeping its existing app/Nomad jobs. | Deployment and internal /health verified. User waived PDF conversion acceptance. |
| 2 | escrow-tinkoff-router | Deploy only /router image from escrow.tinkoff, retain its staging settings and test callback routing. Pass the exact router subimage from build-router. Registrations live in one process for up to eight hours. Route both escrow registration and provider callbacks to the same instance, and retain the old route during outstanding test flows or drain them before switching. | Verify /hc and an app-originated registration followed by end-to-end test redirect/forwarding. |
| 3 | youdo-call-service | Web and worker, PostgreSQL/PVC, pre/post migrations, RabbitMQ, mock provider and callbacks. | Migrations finish, web/worker work together and a mock call completes. |
| 3 | textvalidation | API, PostgreSQL/PVC, pre-migration image, logging settings. | Run migration and representative validation request. |
| 3 | mailer | API, scheduler and dispatcher, PostgreSQL, migration, RabbitMQ, Pechkin and test SMTP. | Drain a test message end to end to a controlled recipient. |
| 3 | daily-compilations | API on port 5000 needs the Nomad gunicorn command or an equivalent image entrypoint. Provide YAML config and PostgreSQL/PVC. Source creates schema at startup. Decide whether subscriptions are seeded or transferred. Preserve tag release and adapt existing build. | /health and GET/PUT of an isolated test subscription; verify persistence across redeploy. |
| 4 | DebuggingEvents | API plus Elasticsearch 7.17.14. Select an existing or separate compatible ES endpoint and storage; test chart limits around mounts and kernel settings. | ES health and event write/read. |
| 4 | subcategory-predictor | Fetch versioned model archive and JamSpell artifact; mount app YAML and configure Kafka REST/Eventum. Observed VK app memory request 5000 MB. | /health, real prediction fixture, and event received by the test destination. |
| 4 | moderation-bert | Live image 0.1.6 corresponds to tag f628bd18; master 78a3bdfc contains planning files and does not contain the release tag in its ancestry. Establish the source base. Data CI template 3ff6ffb has separate build/release and tag deploy jobs. Verify effective image handoff to Helm and MR eligibility. Recreate S3 prestart fetch, shared model volume, YAML and ClickHouse BI access. Select active/shadow versions and measure startup before setting timeout. | /ready after model load, scoring fixture and any selected shadow behavior. |
| Separate | ai-qa | Keep the existing release in dev-ai-qa and move its image publication to Nexus. | Verify a build, controller rollout and worker image pull in dev-ai-qa. |

## Source evidence and limits

Refreshed first ten and ai-qa, plus common templates/chart. The first-ten source SHA list remains valid. Additional source refs: [Houston](https://gitlab.youdo.sg/youdo/mock/houstonv2mock/-/tree/e10c1e2), [daily](https://gitlab.youdo.sg/data/daily-compilations/-/tree/b1901e5), [subcategory](https://gitlab.youdo.sg/data/subcategory-predictor/-/tree/11909b4), [recommendations](https://gitlab.youdo.sg/sysadmins/youdo_recommendations_mock/-/tree/74f4115), [router](https://gitlab.youdo.sg/youdo/microservices/escrow.tinkoff/-/tree/3ceb86f), [quality mock](https://gitlab.youdo.sg/sysadmins/taskqualitycontrolfortest/-/tree/a81f45e), [Gotenberg job](https://gitlab.youdo.sg/youdo/vsk/youdo.userinsurance/-/tree/397ed0c), [BERT release](https://gitlab.youdo.sg/data/moderation-bert/-/tree/0.1.6), [ai-qa](https://gitlab.youdo.sg/youdo/ai/ai-qa/-/tree/d559872). Read Nomad job specs for six ambiguous or dependency-heavy targets, including current BERT image and resource settings. The chart has env/secret refs and built-in PG wait, but its Deployment template lacks generic config file mounts and arbitrary init containers. Plan a focused chart extension or service-owned manifests only for workloads that require them.

No builds, effective CI dry-run, live dev route or secret validation, state transfers, application changes or deployments in this assessment. No current readiness claim for dev-single. Wave assignment and checks are proposals. Use the central DevOps-884 entry for implementation status.

Independent source review checked Houston Host isolation, the router registration/callback pairing, ai-qa cutover, exact legacy image handoff and concurrent namespace bootstrap. Findings are incorporated above. Inventory and table comparison confirmed 19 unique matching services. The implementation proposal remains open in the central backlog. All commands and the reviewer finished.

## Portable lesson

None.

## Task metrics: DevOps-884-all-services-plan

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "DevOps-884-all-services-plan",
  "created": "2026-11-19T13:17:00.678124+03:00",
  "first_result": "unknown",
  "final_result": "pass",
  "state": "closed",
  "kind": "investigation",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Verified 19 unique inventory rows; refreshed repository refs and inspected six live job specs; independent source review findings included in final plan.",
  "updated": "2026-11-19T13:17:00.678170+03:00"
}
```

## Shared microservice chart requirement

The user explicitly requires one application chart for standalone services and Jenkins B2B deployments. Both entry points already use `helm-charts/microservice`. Jenkins supplies the deployment namespace, release name, build suffix, storage class and routing overlay. Direct GitLab Helm deploy uses a stable namespace/release from service values. Keep the same values contract, and make capabilities opt-in per service. The existing `ephemeral-namespace` chart keeps its separate infrastructure responsibility. CI owns namespace selection and bootstrap, image selection and deployment timeout.

## Chart blockers and proposed order

Refs `helm-charts/3254a7f`, `jenkins-pipelines/9e60d3e`, `gitlab-ci-templates/56ba8a1` freshly fetched. Baseline lint for both charts, migration Job names and PostgreSQL StorageClass render checks passed. Real values for ai-qa, B2B Billing and youdo.business also rendered against chart master with representative namespace, image and build overrides. This check did not reproduce the full Jenkins routing overlay.

1. Application startup and config files. The Deployment template has no per-component command, args or volume mounts. The current ConfigMap contains environment variables. Daily compilations needs the Gunicorn invocation and YAML config from its Nomad spec. Propose optional per-component command, args, volumes and volumeMounts. Define an ordinary release-scoped file ConfigMap for nonsecret content, with a separate conditional pod checksum if the chart owns the file content. Keep the existing env checksum unchanged for legacy values. Allow references to existing Secret objects for secret files and preserve the current environment ConfigMap contract. The live daily-compilations YAML contains DB configuration with secret material and uses Consul templating. Its Kubernetes rollout needs a reachable database and secret-backed configuration. The first MR fixture uses synthetic data only. Keep fields absent in rendered manifests for existing values.
2. Model startup. Subcategory predictor needs its models and JamSpell artifact before start. Moderation BERT uses a prestart fetch and mounts the shared files. Support per-component initContainers sharing a volume with the main process; render one list alongside the existing wait-for-postgres. Keep kube readiness and liveness separate. Add opt-in startupProbe if cold startup tests show it is necessary, including tests for fetch failures and delayed readiness. Model versions and credentials stay in service configuration. GitLab Helm timeout defaults to five minutes and is separately configurable. Jenkins currently uses ten minutes. The BERT rollout notes describe cold starts much longer than either timeout. Measure with a cold cache and leave readiness tied to model availability. Jenkins needs a service-specific timeout only if it deploys BERT.
3. Permanent database lifecycle. The chart renders PostgreSQL StatefulSet and Service as pre-install/pre-upgrade hooks with before-hook-creation. That recreates database resources on app upgrades even though the PVC survives ordinary upgrades. Existing pre-migration hooks depend on the database Service existing before they run. The StatefulSet accepts passwordSecretRef, but generated pgService rejects this mode, and migration CON_STR uses the default password without envValueFrom/envFrom support. The application VaultStaticSecret is an ordinary resource, so on first release it cannot create the password Secret in time for the pre-install PostgreSQL hook. Pre-provision the Secret or explicitly order its bootstrap and readiness. Treat permanent DB lifecycle and credentials as a separate design during database onboarding. For DB-backed services choose a persistent endpoint with an independently managed lifecycle or define a bootstrap/migration contract with compatible hook ordering, shared Secret references and install/upgrade/rollback tests. Preserve existing B2B defaults.
4. DebuggingEvents and other dependencies. Keep the API under microservice. Select the Elasticsearch runtime and storage separately; its Docker memory lock/ulimit semantics are not implemented by the chart. Configure existing RabbitMQ, Vault and registry once through the namespace path. The chart already supports multiple service components, exact image override, HTTP/TCP probes and ordinary ingress. Avoid a separate application chart or a deployment-mode flag.

First proposed repo edit gate: `sysadmins/helm-charts`, branch `DevOps-884-microservice-runtime-config` from `origin/master` at `3254a7f`. Scope only optional command/args, file configuration and mounts in microservice, documented values and targeted render fixtures. Implement after user approval. Compare baseline and changed manifests for representative real B2B values with Jenkins overrides and ai-qa values with GitLab overrides. Prove the new daily-compilations shape with synthetic secret-free values, then run Helm lint and both existing regressions. Chart master is consumed by both pipelines, so merge affects subsequent deploys and compatibility is required.

Independent source review confirmed the execution paths and the first-install Secret ordering concern. Its findings were incorporated above. Discussion only. No repository task edits, branch changes or deployments. The first edit gate is pending. The remaining rollout proposal stays under the same DevOps-884 backlog item.

## Proposed dev-single infrastructure details

- Namespace: store shared values in `helm-charts/ephemeral-namespace/dev-single.yml`. Set one namespace, both TTL keys to null, and use the existing developer RoleBinding and Vault/registry integration. In GitLab `v3/.deploy-helm.yml`, apply the install-once path only for dev-single. Any first service can install release dev-single in default. Reuse a deployed release, with bounded wait for a concurrent first install and an explicit failure for a failed or stuck release. Verify VSO readiness and the resulting registry Secret before deploying the application. Subsequent deploys upgrade only the application release. Maintain the infrastructure release separately when its settings change.
- RabbitMQ: enable the existing in-namespace broker as a ClusterIP on `rabbitmq:5672` for call-service and mailer, using a dev Vault-backed broker credential and the same configured vhost and topology on producers and consumers. Disable the management ingress and Redis at first. Use the existing emptyDir for disposable test messages as the initial proposal. If retaining queued messages after pod replacement is required, add opt-in stateful/PVC support or use an approved persistent test broker before onboarding the consumers. The existing persistence flag alone renders no PVC. Check broker readiness and test both messaging flows before switching consumers.
- Elasticsearch: propose a dedicated Elasticsearch 7.17.14 single node for DebuggingEvents with internal-only Service and its own persistent claim, managed separately from namespace bootstrap and from the API Helm release. The API stays on microservice and points `Elasticsearch__Host` at the internal Service, with a dev-specific index prefix. Dedicated isolation is appropriate because the API lists indices and independently deletes expired matching indices, and its current client only explicitly configures the endpoint. Confirm the dev cluster can run the existing ES version and its memory/kernel settings without blind reuse of Nomad Docker settings. Verify health, event write/read and preservation after ES pod replacement. Start with fresh dev indices as a proposal. No Elasticsearch dependency for the first chart MR.

A secret-free local render of chart master 3254a7f confirmed eight resources for these namespace settings, including RabbitMQ Service/Deployment and two VaultStaticSecrets, with no TTL, management Ingress, Redis or RabbitMQ PVC. No runtime, credential, endpoint or topology check ran. Discussion and proposed defaults only. No repository or cluster changes and no background operations.

### Simplified bootstrap values option

The user asked why dev-single needs a separate values file when ai-qa reuses its existing devops/dev.yml. Verified that the current GitLab template passes this one file to both charts. ai-qa sets both TTL keys to null and disables RabbitMQ and Redis in that file. Reusing any first service's namespace settings for dev-single would make the common setup depend on which service deploys first. The earlier separate dev-single values file was proposed to remove that dependency.

Revised proposal: keep the existing service dev.yml as the source of global.namespace, global.projectName and application values. For only the dev-single install-once path, set the small set of constant infrastructure overrides directly in the shared CI invocation using Helm --set, and inherit the namespace chart's existing Vault and registry defaults. Use the same TTL null overrides as ai-qa, and explicitly set RabbitMQ enabled, its management ingress disabled, and Redis disabled. This removes the proposed extra file while preserving the first-service bootstrap and identical settings for any installer. Keep the existing ai-qa path and Jenkins behavior. If these settings grow substantially, reconsider the values location. This is a revised proposal in response to the user's design question. No repository or infrastructure changes.

## Compatibility and review sequence

User requires preserving current deployments and splitting changes for review. This supersedes the proposed first MR that combined command/args, file configuration and mounts.

1. Chart MR: optional per-component command and args only. Proposed repo sysadmins/helm-charts, branch `DevOps-884-microservice-command-args`, based on `origin/master` at `3254a7f`. Render identical manifests with old values before and after, including actual ai-qa and representative B2B values with effective GitLab/Jenkins overrides and routing overlay. Compare resource names, labels/selectors, ingress, images, pod checksums, database and migrations. Run chart lint and existing regressions, plus a focused fixture to prove explicit command and args are rendered.
2. Chart MR: optional file configs and mounts. Validate nonsecret ConfigMap and existing Secret references, change-triggered rollout only for the participating release, and unchanged legacy manifests.
3. CI template MR: bootstrap dev-single once using the shared CI overrides. Compare existing ai-qa path and B2B flow, then verify first install, repeat deploy and parallel first jobs. Deploy and update a geocoder pilot only with separate rollout approval.
4. Follow with focused chart MRs for model init and DB lifecycle as their onboarding requires. Keep service values and rollout changes out of the shared chart MRs.

Each MR has its own bounded scope and evidence for user review. Show actual diff, checks and CI effects under the existing supervised publication gate. Current branches and deployments are untouched. First chart edit gate awaits user approval. No background operations.

### One chart MR with separate commits

The user selected one MR with separate commits for review, superseding the separate chart MRs above. Keep the chart changes in one helm-charts MR with small commits and compatibility evidence by commit. Changes to GitLab CI bootstrap live in gitlab-ci-templates and require their own repository MR. Existing deployment compatibility remains the acceptance criterion.

The proposed first commit exposes optional Kubernetes command and args on each microservice component. The daily-compilations image defaults to python -m daily_compilations, while current Nomad staging deliberately runs Gunicorn with port 5000 and four threads. This chart capability preserves the current runtime invocation using the existing image. Values without these fields retain the container image defaults. The commit demonstrates rendering only; daily-compilations still needs config delivery and database access for rollout. The user requested this explanation while reviewing scope. No repository task edits or background operations.

### Command and args change prepared locally

The user said `Подготовь изменения` immediately after the explanation of step 1. Applied the approved first scope in the existing sysadmins/helm-charts checkout, on new branch `DevOps-884-microservice-command-args` from `origin/master` at `3254a7f`. The original branch was clean and remains available. Only microservice/templates/deployment.yaml and microservice/README.md changed. Each component optionally renders Kubernetes command and args as YAML lists. Omitted and empty lists retain the previous manifest. Suggested commit subject: `support microservice container command and args`.

Helm 3.14.0 byte comparison showed identical before/after manifests for ai-qa with GitLab image values and for B2B Billing and youdo.business with Jenkins namespace, image, storage class, build suffix and routing overrides. Both present and absent dependency routing cases were exercised for each B2B service. A secret-free fixture confirmed exact Gunicorn argv, independent command-only and args-only settings, and omission for missing or empty lists. Both chart lints, existing migration-name and StorageClass tests, and git diff --check passed. This was local render validation, not a Kubernetes deployment. The actual diff was checked and the index is empty.

CI config was inspected. It permits MR and master validation pipelines; the job runs chart lint, regressions and renders. Neither publication nor deployment was requested in this stage. The first change is ready for review in the local branch. Later chart changes are separate commits in the same intended MR. No staging, commit, push, MR, pipeline creation or background operations.

### Config file mounts and combined MR preparation

The user asked to prepare the MR, explain the next change first, and advance to it. Explained how daily-compilations needs its Nomad-style YAML and how ConfigMap and Secret mounts deliver file-based settings. Continued the next agreed chart step on the same `DevOps-884-microservice-command-args` branch from `3254a7f` to retain one chart MR. Saved the first reviewed patch separately before extending the worktree.

The second change adds opt-in per-component `configFiles`, `volumes` and `volumeMounts`. Nonsecret files get an ordinary component ConfigMap and mounted-volume support. Existing Secret and ConfigMap references are supported through native volume specs. Only components using the chart-owned file ConfigMap get its checksum. The real daily-compilations database, secret provisioning and rollout are separate. Current worktree changes are limited to three paths: microservice/README.md, microservice/templates/deployment.yaml and microservice/templates/config-files.yaml.

Helm 3.14.0 compared chart master, first patch and combined state. All five current GitLab/Jenkins scenarios rendered byte-identically, including B2B present and absent dependency routing. Synthetic fixtures checked Gunicorn, managed ConfigMap and existing Secret/ConfigMap mounts, unchanged PostgreSQL wait, and omission for empty configuration. Changing file contents changed exactly the file ConfigMap and the corresponding API Deployment. Both chart lints, migration Job-name and PostgreSQL StorageClass checks, and tracked diff whitespace checks passed. No deployment test.

Combined local Ready MR proposal: `DevOps-884 extend microservice container configuration`, `DevOps-884-microservice-command-args -> master`, assignee a.solonenko, squash off and source removal after merge per project defaults. Commit subjects in order: `support microservice container command and args`, `support microservice config file mounts`. GitLab read-only inspect found no open MR for the source. MR workflow triggers validate:helm, with no deployment. Actual diffs, body, reproducible render check and bound snapshot are in `/home/slnnk/ai-data/gitlab-workflow/DevOps-884/helm-charts/` (about 16 KB retained for review and the supervised publication gate). Step-one snapshot is historical after the second diff. The final snapshot is authoritative for this two-commit proposal. No staging, commits, push, MR publication, pipeline creation or background operations.

### User correction on implementation approval

The user clarified that the agent must describe each change first and await approval before implementing it. The second-stage implementation started after the explanation without waiting for explicit approval of that stage. The combined proposal is pending review. Leave the current local diff available for review and wait for the user before any additional implementation or publication. The user clarified that this additional per-stage approval rule applies to the current conversation only.

### Stage 3 edit proposal

User requested moving to the next stage. Session-only agreement requires describing the implementation and awaiting explicit approval. First two Helm changes remain local for review. Stage 3 uses a separate gitlab-ci-templates MR, because the application chart is a separate GitLab project.

Proposed repository `sysadmins/devops-tools/gitlab-ci-templates`, branch `DevOps-884-dev-single-bootstrap` from `origin/master` at `56ba8a1`. Change only `v3/.deploy-helm.yml` and `v3/DEPLOY_HELM.md`. Leave the current namespace-upgrade flow for every namespace except dev-single. Jenkins does not use this job. Keep application deploy, image overrides, job rules and other deployment modes as before.

For dev-single, reuse the existing chart defaults for Vault and registry and pass consistent CLI overrides for one namespace, both TTL keys null, RabbitMQ on, management ingress off and Redis off. The existing dev.yml still provides global.namespace, global.projectName and application values. Inspect the Helm release dev-single in default. On absence attempt install, never upgrade in this branch. If another job installs concurrently, wait boundedly for the deployed release. Fail visibly on API errors, failed or stuck releases. Wait for registry Secret and broker readiness before the app. Existing Namespace alone is insufficient. Verify regular ai-qa command flow, first and repeat installs, parallel first jobs, error handling, and that one service cannot change shared values. Local checks first; shared cluster pilot requires separate authorization. No implementation begun.

### Stage 3 diff prepared locally

After explaining the purpose, the compatibility scope and the effect on ai-qa, user gave the first-stage approval for this repository with `Подготовь изменения и покажи diff этого этапа`. Created `DevOps-884-dev-single-bootstrap` from `origin/master` `56ba8a1` in the existing sysadmins/devops-tools/gitlab-ci-templates checkout. The previous branch was clean. Changed only v3/.deploy-helm.yml and v3/DEPLOY_HELM.md as proposed. The helm-charts worktree remains separately available for review.

The dev-single branch uses an exact Helm release lookup, installs once with shared CLI values, rechecks the release after an install conflict and polls pending-install at most 60 times with five-second intervals. Failed/stuck releases and lookup/readiness errors stop before application upgrade. The gate checks registry-auth SecretSynced, the registry Secret name, and RabbitMQ Deployment rollout. The existing per-service values and Helm upgrade path remain for other namespaces. Jenkins is outside this MR.

Local shell simulations passed 15 cases, including byte-identical command traces for dev-ai-qa and a second legacy namespace, first and repeat deploy, concurrent installation states and failure/timeout cases. YAML comparison confirmed unchanged job settings/rules and application shell block. Actual Helm template invocation with the proposed flags rendered eight resources, no TTL, Redis or management Ingress. No Kubernetes or GitLab runtime test executed. git diff --check passed and the index is empty. Saved exact diff and reproducible check under `/home/slnnk/ai-data/gitlab-workflow/DevOps-884/gitlab-ci-templates/` (about 11 KB retained for review and future verification). No commit, push, MR, deployment or background operation.

### Geocoder pilot prepared locally

Proposed the pilot purpose, repository, branch, base and acceptance criteria before touching the repository. User explicitly approved the pilot edit with `Подтверждаю`. Refreshed geocoder master and confirmed `328aef3`. Created `DevOps-884-geocoder-dev-single` in the existing clean checkout. Added one Helm template include to .gitlab-ci.yml, preserving CRLF and all other bytes. Added devops/dev.yml for stable release geocoder in dev-single: API port 80, /hc readiness, /metrics, proposed geocoder.dev.youdo.sg ingress, existing Nomad resource sizing and Vault references under dev/projects/geocoder. Disabled tracing for this pilot because the default app host points at a non-dev example domain and Nomad injects its own agent address. Existing deploy environments receive no configuration changes.

GitLab CI Lint validated the configuration. Simulations of existing semver tag 1.2.12 showed the same 13 original jobs plus manual deploy dev. Master was empty in both original and revised simulations. MR manual availability follows the unchanged MR rule; no real MR pipeline ran. Helm lint passed. Helm renders from master and the prepared chart were byte-identical, with five resources including API Deployment, Ingress, /hc and Vault mapping. The render initially found an empty metrics path when only enabled was set. The final render includes the explicit /metrics path. Whitespace check with CRLF handling passed, and the index is empty.

Vault path and key availability, ingress and dependency reachability and application rollout remain unverified. The CI bootstrap change needs to reach the shared template master before any pilot deploy. There are no Vault writes, stage, commit, push, MR, deploy or running tasks. The exact patch and local check are retained for review under `/home/slnnk/ai-data/gitlab-workflow/DevOps-884/geocoder/` (about 4.5 KB).

### Geocoder Vault source and destination preflight

User requested creating dev/projects/geocoder using the old configuration. No geocoder config.yml was found in the inspected checkout or local history. The active legacy Nomad mapping in geocoder devops/test.hcl reads YANDEX_API_KEY and DADATA_TOKEN from secret/dotnet/geocoder, and LOGREADER_CONN_STRING from secret/resources/databases/mssql. Authenticated read-only VK test Vault metadata checks confirmed all three fields are nonempty and the destination returns 404. Capabilities-self returned root for the destination. No secret values were printed or stored.

Proposed external write for approval: create only secret/dev/projects/geocoder in VK test Vault with the three same-named values from the legacy Nomad Vault sources listed above. Recheck absence immediately before writing and compare the three values in memory during readback. Existing source paths are not edited. No repository or deployment changes. Waiting for confirmation of the resolved source mapping and exact Vault write. No background operations.

### Shared dev Logreader for geocoder

The user pointed out the existing dev/logreader secret. Read-only VK test Vault check confirmed its nonempty `LogreaderConnectionString` field. This matches an existing dev chart mapping documented in the FNS deployment note. Revise the proposal to reference dev/logreader directly for `ConnectionStrings__Exceptional`, and to create dev/projects/geocoder with only YANDEX_API_KEY and DADATA_TOKEN from dotnet/geocoder. This supersedes the earlier proposed copy of LOGREADER_CONN_STRING. The worktree and Vault are untouched pending approval for the scoped config edit and external write. No values printed or persisted, no background work.

### Geocoder Vault provisioning verified

User confirmed both the scoped geocoder values edit and the exact VK test Vault write with `Подтверждаю`. Modified devops/dev.yml on the existing DevOps-884-geocoder-dev-single branch from 328aef3. The file now renders one VaultStaticSecret for both provider keys from dev/projects/geocoder and a second VaultStaticSecret for ConnectionStrings__Exceptional from dev/logreader/LogreaderConnectionString. Updated the local review diff and test. Helm lint passed, and all six pilot resources rendered identically on chart master and the prepared chart.

Rechecked both source credentials and shared Logreader in memory and confirmed dev/projects/geocoder was absent immediately before creation. One POST returned HTTP204. An independent readback matched the legacy provider values exactly and confirmed only the two approved keys. No credential values were printed or saved. Source credentials and shared Logreader were unchanged. Local changes await review. No stage, commit, push, MR or application deploy. CI bootstrap merge and separately approved pilot deploy remain pending. No background operations.

### Stage 3 publication proposal

User requested publishing the bootstrap MR. The already-reviewed actual two-file diff matches the current worktree exactly. Refreshed origin/master and HEAD are both 56ba8a1. Index is empty, no matching remote branch or open MR. Reran all 15 local shell cases, the actual namespace render and diff whitespace verification successfully. GitLab project428 metadata shows builds disabled, Auto DevOps off and no custom CI path. Root has no .gitlab-ci.yml. The project pipeline API returned HTTP403 with CI disabled. No deploy-on-publish effect. The consumer side changes after merge when a dev-single deploy job is manually run.

Prepared the Ready MR publication proposal for sysadmins/devops-tools/gitlab-ci-templates: source DevOps-884-dev-single-bootstrap, target master, commit `bootstrap dev-single once`, title `DevOps-884 bootstrap dev-single once`, assignee a.solonenko, squash enabled and source deletion on merge per project defaults. Exact body and bound repository snapshot are stored next to dev-single-bootstrap.diff under `/home/slnnk/ai-data/gitlab-workflow/DevOps-884/gitlab-ci-templates/`. Waiting for the second supervised approval of the concrete publication parameters. No staging, commit, push, MR, merge or deployment. No background operations.

### Stage 3 publication verified

User replied `Да` to the exact two-file publication proposal. Snapshot check matched. Staged and committed patches matched the reviewed diff byte-for-byte, staged whitespace check passed, and the commit was `78e1c820339690aeacb45c8c13d8fe4400cb599c` (`bootstrap dev-single once`). Pushed only DevOps-884-dev-single-bootstrap. The initial helper timed out on its GET /user preflight. Read-only reconciliation showed no MR and confirmed the remote branch SHA. The helper retry had the same preflight timeout. A username lookup confirmed a.solonenko, and one direct GitLab API create used the approved payload.

Independent GET confirmed Ready [MR93](https://gitlab.youdo.sg/sysadmins/devops-tools/gitlab-ci-templates/-/merge_requests/93), exact title and body, source and target, commit SHA, assignee, squash and source deletion on merge. The MR head pipeline is null, consistent with CI being disabled. Checkout clean and tracks origin. Publication complete. No merge, deployment, or other repository publication. Pilot requires merge and separate deploy permission. No background operations.

### Bootstrap merged, pilot chart dependency checked

User reported merging template MR93. GitLab GET confirmed merged on 2026-11-19 at 14:20:22 Moscow, merge d462f56a3737e0f2b08032d3fce77a342d0befe7, squash 2ea7462ef1fd9ba1b7748ba880b05f627c9ba68e. Remote master and refreshed origin/master both match the merge SHA. Master now contains the dev-single bootstrap, registry and RabbitMQ checks. The geocoder checkout still has the prepared local CI and values changes.

The existing geocoder render comparison proved it uses the same six resources with chart master and the pending runtime configuration changes. The chart MR with command/args and file mounts is still needed for later services, including daily-compilations, and is independent of the geocoder pilot. No chart publication, pilot publication or deploy in this step. No background operations.

### Geocoder publication proposal

User requested preparation of the pilot MR after bootstrap merge. Refreshed geocoder master and confirmed it equals local branch base 328aef3. Index empty, no matching remote branch or open MR. The stored exact two-file patch still matches. Repeated Helm lint and six-resource comparison against chart master and pending chart changes. Read-only GitLab CI Lint with the merged bootstrap template confirms existing tag 1.2.12 exposes manual deploy dev. Shared MR rules retain API build/image publication and unit tests. Manual dev and existing test jobs require play. Production and monitoring release rules do not match MR pipelines.

Prepared Ready MR in youdo/microservices/geocoder: source DevOps-884-geocoder-dev-single, target master, commit `add geocoder dev-single deployment`, title `DevOps-884 add geocoder dev-single deployment`, assignee a.solonenko, squash off and source deletion after merge on. Exact body, diff and bound snapshot are under `/home/slnnk/ai-data/gitlab-workflow/DevOps-884/geocoder/`. Waiting for the second supervised approval. No stage, commit, push, MR, deploy or background operation.

### Geocoder MR published

User confirmed the publication proposal with `Да`. The snapshot matched and staged/committed content matched the approved patch byte-for-byte. CRLF-aware staged whitespace check passed. Created `167988a57af84c6950e1652e4aafcd3502afb40f` (`add geocoder dev-single deployment`) and pushed only DevOps-884-geocoder-dev-single. GitLab readback independently verified Ready [MR57](https://gitlab.youdo.sg/youdo/microservices/geocoder/-/merge_requests/57), exact source SHA, target, title and body, assignee a.solonenko, no squash and source deletion on merge.

GitLab then exposed MR pipeline 143636 for the exact SHA, pending at observation. Jobs build-api, dotnet-unit-tests and deploy dev were created. Dev job 3309644 had not started and is governed by the reviewed manual rule. No merge or deploy performed. The remote pipeline may continue independently and can be checked or cancelled on the GitLab pipeline page if authorized. No local background process remains.

### First geocoder deploy diagnosed

User manually started GitLab job3309644 and supplied its trace. Independent GitLab API read confirmed failed at 14:42:19 Moscow after starting at 14:36:26. Namespace release dev-single is Deployed revision1 in default. Registry VSO condition passed and RabbitMQ Deployment rolled out; read-only Kubernetes confirmed rabbitmq1/1 and geocoder-api0/1. Both application VaultStaticSecrets are Ready and SecretSynced.

The geocoder pod is Pending, container ImagePullBackOff with zero restarts. Warning event reports connection refused for the image pull from msk3-nexus.youdo.corp. The app lost the Helm wait deadline because its image never started. GitLab group variables confirm APP_IMAGE_NAME derives from NEXUS_HOST (msk3-nexus.youdo.corp), while APP_IMAGE_PUBLIC_NAME uses NEXUS_PUBLIC_HOST (nexus.youdo.com). Nomad deploy templates already use APP_IMAGE_PUBLIC_NAME. The generated registry Secret is configured for registry.youdo.sg and nexus.youdo.com. Authenticated HEAD to the exact public Nexus image tag returned HTTP200 and digest sha256:7db7a6c1aed9434103aea492afd01e4aec5d1a144e28d8101e3e8e28060eaec2, exactly the commit-specific manifest digest from build job3309642. No credentials printed or persisted. Public workstation /hc returned301 to youdo.sg; ingress status exists in the cluster, but application and external route acceptance are pending.

Proposed follow-up only: in sysadmins/devops-tools/gitlab-ci-templates on a new DevOps-884-dev-single-public-image branch from master d462f56, use APP_IMAGE_PUBLIC_NAME for dev-single application installs and keep APP_IMAGE_NAME for existing namespaces. Validate the internal/public image selection and reuse of the deployed namespace before a separately approved new pipeline deploy. The failed job consumed the previous template snapshot. No edits, deploy or retry authorized/performed. No background operations.

### Public image fix prepared

After the diagnosis and exact edit proposal, user authorized the change with `Исправь`. Refreshed template master d462f56 and created the agreed DevOps-884-dev-single-public-image branch in the clean existing checkout. In application Helm block only, use APP_IMAGE_PUBLIC_NAME when the namespace is dev-single, with a diagnostic for a missing or empty public image name. Other namespaces use APP_IMAGE_NAME. Bootstrap and CI rules are byte-identical, and image tag and optional digest are preserved. Documented the choice in v3/DEPLOY_HELM.md.

Shell checks verified exact Helm parameters for dev-ai-qa and dev-other, the registry-only delta for dev-single with or without digest, and the early app block failure for a missing public name. Stock chart renders the exact public pilot image. GitLab project CI remains disabled. Compared existing flows at user request: ai-qa defines both IMAGE and IMAGE_PUBLIC as CI_REGISTRY_IMAGE and publishes the digest. The B2B Jenkinsfile constructs nexus.youdo.com/project path directly and passes it as image.registry. geocoder uses the shared Nexus defaults, and existing Nomad jobs already use the public alias.

Exact current patch, proposal and bound snapshot stored under /home/slnnk/ai-data/gitlab-workflow/DevOps-884/gitlab-ci-templates-public-image/. Ready MR proposed DevOps-884 use public image registry for dev-single; commit use public image registry for dev-single; same branch to master, a.solonenko, squash and source deletion on. No staging, commit, push, MR or retry. Waiting for publication approval, then a fresh pipeline deploy needs separate approval. No background operations.

### Uniform public image name direction

User selected migrating ai-qa builds to Nexus and using APP_IMAGE_PUBLIC_NAME for Helm application deployments in every namespace. This supersedes publication of the currently local dev-single-only image conditional. No new code changes authorized or applied in this discussion.

Technical split: first simplify the template on the existing DevOps-884-dev-single-public-image branch from d462f56 to pass APP_IMAGE_PUBLIC_NAME unconditionally, with no namespace-specific image branch. Both ai-qa variables currently equal CI_REGISTRY_IMAGE so this preserves the existing ai-qa image. B2B Jenkins already selects nexus.youdo.com and bypasses the changed CI job. Check all consumers and existing image/tag/digest contract before publication. Then move ai-qa build publication in a separate ai-qa MR, proposed DevOps-884-ai-qa-nexus from d559872: use standard IMAGE and IMAGE_PUBLIC values, reuse common Nexus login and retain build smoke, tag and dotenv digest. The controller and QA_AGENT_IMAGE already get the same image from Helm; the raw deploy utility takes an explicit --image. Verify a Nexus build manifest followed by a separately approved ai-qa rollout and worker image pull. The order can preserve geocoder progress while keeping changes reviewable. Waiting for specific stage approval. The previous local conditional proposal is superseded and remains uncommitted.

### Uniform image template prepared

User replied `делай` after the exact first-step proposal. Checked the previous conditional-stage snapshot and reused its unchanged branch DevOps-884-dev-single-public-image from master d462f56. Replaced the conditional draft with one universal APP_IMAGE_PUBLIC_NAME expansion and a clear error if it is absent. CI rules, bootstrap script, image tag and digest remain unchanged. Documented the shared image input. No changes in ai-qa or Jenkins repositories.

A local workspace search found ai-qa and geocoder as direct consumers. Shell tests confirmed that dev-ai-qa gets identical Helm arguments while dev-single and other namespaces select the public name. Actual Helm renders confirmed identical ai-qa objects including controller and QA_AGENT_IMAGE, plus the exact public Nexus image for geocoder. Diff whitespace and empty index checks passed. There is no cluster redeploy yet. New proposal and snapshot under /home/slnnk/ai-data/gitlab-workflow/DevOps-884/gitlab-ci-templates-uniform-image/ about 9.6KB retained for review. Commit `use public images for helm deploys`, Ready MR `DevOps-884 use public images for Helm deploys`, same branch to master, assignee a.solonenko, squash and source deletion enabled. Template project CI disabled. Supersedes the conditional patch publication proposal. No staging, push, MR or deployment. Waiting for publication approval. No background operations.

### Uniform image MR published

User confirmed the exact commit, source/target, title, text and CI effects with `Подтверждаю`. Snapshot matched, staged whitespace passed, and both staged and committed diffs matched the prepared patch byte-for-byte. Pushed commit `e1a3d6ca4399cd0b38a250841809b78dd48408e3` (`use public images for helm deploys`) on DevOps-884-dev-single-public-image only. GitLab readback verified [MR94](https://gitlab.youdo.sg/sysadmins/devops-tools/gitlab-ci-templates/-/merge_requests/94), exact title/body/source/target/SHA, Ready, a.solonenko, squash and deletion after merge. The list GET separately confirmed the MR and SHA. Project builds are disabled, and pipeline listing returned HTTP403. No merge or deploy. Geocoder needs a fresh pipeline after this merge. The separate ai-qa Nexus migration remains pending. No background operations.

### Second geocoder deploy observed

User linked GitLab job3309911. Refreshed gitlab-ci-templates master 293b171 contains uniform APP_IMAGE_PUBLIC_NAME. Job used the public Nexus image tag devops-884-geocoder-dev-single-143645, and the pod pulled and started it. Namespace dev-single remained Deployed revision1, RabbitMQ1/1, and both application VaultStaticSecrets were SecretSynced and Ready. This verifies the registry and namespace reuse changes in the live second attempt.

Job ended failed at 15:13:39 Moscow with Helm upgrade context deadline exceeded. Cluster readback showed geocoder revisions1 and2 failed, deployment0/1 and public-image container restarted five times. Previous container termination showed exit134. Kubernetes returned only a CRI-O unable-to-retrieve-container-logs message. The one Loki stream for geocoder in the time window is integrations/docker from the Nomad job, not evidence for the Kubernetes pod. Exact application abort cause remains unknown. Direct Traefik ingress /hc returned503 and public DNS endpoint redirected301 to youdo.sg. No geocoding check because the application was unready. No writes, deployment retry, rollback or background local operations. The Kubernetes controller can continue container restarts; next diagnostic needs runtime logs tied to the new pod and container.

### Geocoder exit 134 root cause verified

User asked for the exact cause and reported the shared Logreader value is incorrect. Read-only Kubernetes log recovery eventually produced the real 25-line startup exception from the public Nexus pod instead of the earlier CRI-O unavailable message. `System.Net.Sockets.SocketException (13): Permission denied` originates in Socket.DoBind, Kestrel CreateDefaultBoundListenSocket and WebHost.StartAsync in GeoCoder.Api.Program.Main. The pod declares port80 without extra capabilities. Authenticated read-only Registry config for the exact deployed tag declares user nonroot:nonroot and `ASPNETCORE_URLS=http://+:80`. Current blocker is Kestrel binding the privileged port, not an SQL exception. The incorrect shared dev/logreader value reported by the user remains a separate issue and was not edited or independently assessed.

Proposed first-gate change: in geocoder reuse DevOps-884-geocoder-dev-single at 167988a (MR57, master base 328aef3) and set `ASPNETCORE_URLS: http://+:8080` and the api component port8080 in devops/dev.yml. Temporary Helm render confirmed Deployment and readiness port8080, Service stays port80 with targetPort8080. No repository change, retry, or Vault mutation. The failed deployment continues to reconcile pods in the cluster. No local background operations.

### Geocoder listener and private ingress prepared

User approved the listener change and selected geocoder.dev.youdo.corp for the only ingress host. Applied on the existing DevOps-884-geocoder-dev-single branch at 167988a, targeting master 328aef3 in MR57. Changed only devops/dev.yml: ASPNETCORE_URLS=http://+:8080, api component port8080, and private host replacing the .sg name. DNS for the .corp hostname already points to private Traefik 10.18.26.60. Helm lint passed. Chart master and prepared chart rendered identically, with readiness8080, Service80 to8080 and only the internal hostname. Shared Logreader unchanged. Prior matching cases are youdo.business dev-107 and youdo.kitcut dev-86. Saved the developer's container-port convention in the dev-deployment map.

Separate approved-object publication proposal prepared, still awaiting confirmation: add commit `fix geocoder port and internal ingress` to existing Ready MR57, preserving title/body, assignee and settings. Patch and bound snapshot under /home/slnnk/ai-data/gitlab-workflow/DevOps-884/geocoder-runtime/. Push will trigger the usual MR build and tests. Deploy remains manual and separately approved. Index empty; no commit, push, retry or cluster changes.

User also asked whether the RabbitMQ rollout wait in job3309911 means the broker was recreated. Read-only cluster check: namespace Helm revision1 and RabbitMQ Deployment generation1, revision1. Deployment and only ReplicaSet were created at 14:36:38 Moscow. Current pod rabbitmq-cbbd88fff-27smt was created at 15:06:52 Moscow by that same ReplicaSet. Container start was 15:06:55 and restartCount0. Job3309911 started at 15:07:55, after creation of the current pod. The log's rollout status command waits for availability and did not recreate the Deployment or issue a fresh rollout.

RabbitMQ event follow-up: original pod rabbitmq-cbbd88fff-jdxs5 received ScaleDown and Killing at 15:06:51 Moscow; the same ReplicaSet created the replacement at 15:06:52. The replacement's Ready transition was 15:08:34, after job3309911 had started. This explains the rollout status wait. No new RabbitMQ Helm release revision, Deployment, or ReplicaSet was created by the job. No local background operations.

### Geocoder listener and private ingress published

User explicitly approved publication of the prepared follow-up with `Опубликуй`. Bound snapshot matched. Index contained only devops/dev.yml; staged whitespace and staged and committed patch comparisons passed. Commit `626b264fc749d3f450c7573e675503d390a0d8ea` (`fix geocoder port and internal ingress`) was pushed to DevOps-884-geocoder-dev-single. GitLab verified existing MR57 source, target, exact new SHA, unchanged title/body and settings. The new MR pipeline143656 was running on readback. Job-details endpoint timed out on a separate optional query. No deploy job was played and no merge performed. The pipeline remains remote and can be viewed or cancelled in GitLab. Local checkout clean with no running command.

### Geocoder pilot passed on the third deploy

User linked job3310062. Independent GitLab status Success at 15:29:09 Moscow after 38 seconds. Helm reported geocoder revision3 Deployed in dev-single. Read-only cluster confirmed geocoder-api1/1 Ready, its public Nexus image from MR pipeline143656, zero restarts, and only the .corp ingress. Both geocoder VSO resources are SecretSynced and Ready. RabbitMQ1/1 and namespace release dev-single remained Deployed revision1. This is live evidence that the application redeploy reused the namespace release.

Internal http://geocoder.dev.youdo.corp/hc returned200. One search request for a public landmark via internal API returned HTTP200 and one result. The public .sg URL returned fallback301 to youdo.sg. This completes the pilot acceptance checks. Functional Logreader was not tested. No publication, merge, deployment initiation or other external changes by the agent. No background diagnostic operations remain. DevOps-884 overall and the ai-qa/Helm proposals remain open.

### Nonblocking manual dev deploy proposal

User reported deploy dev should not block other stages and explicitly selected allow_failure true so dev does not affect pipeline success. GitLab job3310071 (tag1.2.13, pipeline143657) succeeded but actual job metadata shows allow_failure false. The shared v3/.deploy-helm.yml sets manual via rule references and currently omits allow_failure. Existing test deploy jobs already set allow_failure true. GitLab documents that rule-defined manual jobs default to blocking and that an explicit true enables optional jobs.

Proposed first gate: sysadmins/devops-tools/gitlab-ci-templates, new DevOps-884-nonblocking-dev-deploy branch from master293b171. Add allow_failure true only to deploy dev in v3/.deploy-helm.yml. Retain MR/semver/master rules by service mode, artifact flow, namespace bootstrap, and all test/prod settings. Check CI lint for the manual job flag and equivalent rules and validate on a fresh pipeline that skipping or failing dev does not gate later stages. Job3310071 was success; a separate user-started deploy vk-test was running at the time of inspection. No edits, kicks or publication. Stage awaits explicit edit approval.

### Optional deploy dev prepared

User authorized the exact implementation stage with `Добавь, опубликуй мр`. Created DevOps-884-nonblocking-dev-deploy from refreshed master293b171 and added a single line allow_failure true only on deploy dev in v3/.deploy-helm.yml. Byte comparison confirmed all other template content is identical. Read-only GitLab CI lint simulated geocoder tag1.2.13 with the one-key job override and confirmed effective allow_failure true for the still manual deploy dev, with identical job names/stages/when. Real scheduling while dev runs remains untested. git diff --check passed and index is empty. GitLab project CI remains disabled, default squash and branch removal enabled, no matching open MR.

Publication proposal is Ready MR `DevOps-884 make dev deploy optional`, commit `make dev deploy optional`, source DevOps-884-nonblocking-dev-deploy and target master, assignee a.solonenko. Actual patch, body and bound snapshot under /home/slnnk/ai-data/gitlab-workflow/DevOps-884/gitlab-ci-templates-nonblocking-dev/. Waiting for the required exact publication confirmation. No staging, push, MR or new deployment. No local background commands.

### Optional deploy dev MR published

User approved the exact publication proposal with `Да`. Bound snapshot matched, staged diff contained exactly one insertion, staged whitespace passed, and staged and committed patches matched the reviewed diff. Pushed `19c1424a5f48b12954bedb70a62717be8af296b6` (`make dev deploy optional`) to DevOps-884-nonblocking-dev-deploy. GitLab verified Ready [MR95](https://gitlab.youdo.sg/sysadmins/devops-tools/gitlab-ci-templates/-/merge_requests/95), exact title/body/source/target/SHA, a.solonenko, squash and source deletion on merge. GitLab pipeline listing returned HTTP403 for the CI-disabled template project. No merge, fresh consumer pipeline, or deployment initiated. Actual scheduling acceptance remains after merge. Checkout clean; no local background work.

### Optional dev deploy and pilot merge verified

User reported merging the optional dev deployment change. GitLab GET confirmed MR95 merged at 15:42:05 Moscow and refreshed master equals 17d15809d9b109a1cf4e6726c3459a7be7938d79 with deploy dev allow_failure true. Geocoder MR57 is also merged at ad7aaa9e. Tag1.2.13 pipeline143657 is manual after the successful dev job and is older than the template fix. Verify the optional job on the next normal fresh consumer pipeline. No extra release, pipeline or deployment requested or triggered.

The next chart publication remains one helm-charts MR for the two prepared local diffs, subject to refreshing checks and second approval. The ai-qa Nexus migration and downstream service onboarding remain separate. No local background work.

### Candidates using chart master

After the geocoder pilot, user asked which other services can be onboarded using the current microservice chart. Rechecked local master sources for v3 CI/image layout and existing chart image override. Closest candidates: BlackListedEmailChecker (single ASP.NET component, use port8080 and valid readiness, outbound domain list and writable cache), tinkoff-e2c-sign-service (single Node component with configurable PORT and existing signing-file path), and pechkin (single Node component, existing unsubscribe link dependency). Additional chart-ready candidates: chat-content (two component images and S3), youdo-business-doc-generator (existing dev.yml and S3, retain/coordinate its existing Jenkins flow), and userinsurance-gotenberg (pinned upstream image via existing service.image, internal address and PDF smoke). The router and mocks can fit the chart but require callback ordering or legacy CI/Host work. No implementation, rollout or new scope selected. No background operations.

### BlackListedEmailChecker edit proposal

User requested publishing the next pilot MR. Local master is clean and refreshed at 3a23a85, correct project youdo/BlackListedEmailChecker. Proposed branch DevOps-884-blec-dev-single from origin/master, remote name available. Add only the existing manual Helm job include and devops/dev.yml for fixed release blec in dev-single, component web matching APP_SERVICE, explicit non-root ASP.NET 8080 listener and TCP readiness, internal blec.dev.youdo.corp ingress, and writable /tmp file settings for exact and suffix domain caches. The current private DNS resolves to the internal Traefik IP. Service refreshes raw.githubusercontent.com lists on startup in its current code. No application database or Vault secret is indicated. Preserve v3 manual release flow and existing test/prod jobs. Verify Helm, CI Lint and internal blocked/allowed fixtures after the first download. Existing chart master suffices. Waiting for first-stage approval of the exact code scope. No repository edits, publication, deploy or background operations.

### BlackListedEmailChecker MR prepared

After confirming that current source and both Nomad configs use no application secrets, the user authorized preparation with `Подготовь мр`. Created DevOps-884-blec-dev-single from refreshed master3a23a85. Only .gitlab-ci.yml and devops/dev.yml changed, preserving all existing CI bytes and line endings apart from one include. Added web component port8080, explicit ASPNETCORE_URLS, TCP readiness, /tmp cache paths and blec.dev.youdo.corp. Preserved CPU100m and memory512Mi from the Nomad spec. Current chart master and pending chart changes render byte-identical. Helm lint and diff whitespace passed.

Read-only GitLab CI Lint for tag1.0.2 showed 13 existing jobs unchanged and one new manual optional deploy dev. Comparison for master unchanged. Shared MR rules match existing build and .NET tests; dev/test jobs remain manual. No real build, upstream fetch or rollout check. GitLab project129 confirmed no matching MR, squash off and recent source removal on merge true. Prepared Ready publication proposal with commit `add blec dev-single deployment`, title `DevOps-884 add blec dev-single deployment`, source DevOps-884-blec-dev-single to master, assignee a.solonenko. Exact body, actual diff and bound snapshot under /home/slnnk/ai-data/gitlab-workflow/DevOps-884/BlackListedEmailChecker/. Awaiting exact publication approval. No stage, commit, push, MR or deploy. No background operations.

### BlackListedEmailChecker MR published

User confirmed the exact publication proposal with `Да`. Snapshot matched. CRLF-aware staged whitespace check passed; staged and committed patches matched the reviewed actual diff byte-for-byte. Pushed commit `a4eac923f0da9b42ca0df4b797fed183a7105167` (`add blec dev-single deployment`) only to DevOps-884-blec-dev-single. GitLab independently verified Ready [MR6](https://gitlab.youdo.sg/youdo/BlackListedEmailChecker/-/merge_requests/6), exact source/target, SHA, title/body, assignee a.solonenko, squash off and branch removal on merge.

GitLab returned MR pipeline143664 running for the exact SHA. build-web, dotnet-unit-tests and deploy dev were created. Actual deploy dev job3310270 has allow_failure true, proving the merged template flag is effective in the new consumer MR pipeline. No deploy started or merge performed. Remote pipeline can be inspected/cancelled from GitLab; local checkout is clean and no local background operation remains.

### BlackListedEmailChecker .NET 2.1 base images

User asked whether internal equivalents exist for BLEC base images. Application CI still uses mcr.microsoft.com/dotnet/core/sdk:2.1 and mcr.microsoft.com/dotnet/core/aspnet:2.1. Refreshed base-images master f898137 contains microsoft/dotnet-sdk/2.1 and microsoft/dotnet-aspnet/2.1 Dockerfiles, pinned to Microsoft's corresponding .NET 2.1 upstream image digests. Both release tags are present, and docker manifest inspect succeeded for registry.youdo.sg/youdo/base-images/microsoft/dotnet-sdk:2.1 and microsoft/dotnet-aspnet:2.1. Manifest access only, no layer pulls, images or configuration changes. No switch requested, no background work.

### BLEC base images follow-up prepared

After reviewing the two exact internal image paths, user requested switching them in the same MR. Confirmed MR6 open at a4eac92, branch matches and master remains3a23a85. Reused DevOps-884-blec-dev-single and changed only DOTNET_BUILD_IMAGE and DOTNET_BASE_IMAGE in .gitlab-ci.yml, preserving CRLF. Both tags stay2.1. Verified both internal manifests without pulling layers. GitLab CI Lint for tag1.0.2 merged config differs only in the two names, jobs and master behavior unchanged. Whitespace check passed and index empty. No real build or deploy of this follow-up.

Prepared exact existing MR6 update proposal: commit `use internal dotnet base images`, same branch to master and same title/settings; append a sentence to the existing MR body documenting the source. The patch, proposed body and bound snapshot are in /home/slnnk/ai-data/gitlab-workflow/DevOps-884/BlackListedEmailChecker-base-images/. Push triggers usual MR build and tests, no auto deploy. No staging, commit, push or MR update yet. Waiting for exact publication approval. No local background operations.

### BLEC internal images published and deploy verified

User confirmed the base-image publication proposal with `Да`. Snapshot matched; staged and committed patches matched the reviewed CRLF-preserving two-variable diff. Pushed `cd6ddb2b278dc0f5a6de3b1626c6354b1e7af31a` (`use internal dotnet base images`) on the existing MR6 branch. The helper API preflight and first direct description update timed out. Readback confirmed the old body before the approved retry. The retry and independent GET confirmed the exact new approved description and SHA, with title and MR settings unchanged. Pipeline143671 was running when checked and deploy dev remained optional.

User then linked job3310289. GitLab confirmed Success at 16:10:16 Moscow, 45 seconds, blec namespace dev-single revision1 Deployed. Read-only cluster shows blec-web1/1 Ready with zero restarts and only blec.dev.youdo.corp ingress. The namespace Helm release dev-single stayed at revision1. Functional internal API returned HTTP200 and true for synthetic@mailinator.com and HTTP200 and false for synthetic@example.org, demonstrating populated effective domain lists. The agent made no deployment operation and no merge. No local background processes remain.

### Tinkoff signing service edit proposal

User asked to prepare the next pilot MR. Confirmed clean existing checkout, refreshed master5daa847, correct project youdo/microservices/tinkoff-e2c-sign-service and available branch name DevOps-884-tinkoff-sign-dev-single. Propose changing only .gitlab-ci.yml and a new devops/dev.yml. Add v3/.deploy-helm.yml, configure fixed release tinkoff-e2c-sign-service in dev-single, component web matching the current image path, env PORT=8080, HTTP /health readiness and one internal ingress tinkoff-e2c-sign-service.dev.youdo.corp. DNS already resolves to private ingress 10.18.26.60. Preserve Nomad resource sizing and inherited manual CI release rules. Image Dockerfile copies repository files to /app and the application defaults to the existing signing file path. Only file location was checked, never key contents; no key, Vault or Dockerfile change proposed. Verify Helm lint/render and CI Lint before publishing, and perform separately authorized rollout validation with test signing material. Waiting for exact branch/base/edit approval. No repository edits, publication, deploy or background operations.

### Tinkoff signing service MR prepared

User confirmed the proposed first edit stage with `Да, опубликуй мр потом`. Refreshed master5daa847; created DevOps-884-tinkoff-sign-dev-single from the agreed base. Changed only .gitlab-ci.yml (one shared Helm include with original line endings) and devops/dev.yml (fixed single web release, PORT8080, /health, 500m CPU and 256Mi memory, internal tinkoff-e2c-sign-service.dev.youdo.corp). Checked the existing signing file path without reading key contents. No key or image-source changes.

Helm lint and render comparison passed using both current chart master and pending chart changes. GitLab CI Lint on semver0.0.10 confirmed nine prior jobs identical plus optional manual deploy dev, and master simulation unchanged. CI build-web will publish an MR image; NODEJS_UNIT_TESTS remains false. No runtime or signing check, no stage or push. Prepared Ready MR `DevOps-884 add tinkoff signer dev-single deployment` with commit `add tinkoff signer dev-single deployment`, source DevOps-884-tinkoff-sign-dev-single to master, assignee a.solonenko, squash off and branch removal on merge. Exact diff/body and bound snapshot are under /home/slnnk/ai-data/gitlab-workflow/DevOps-884/tinkoff-e2c-sign-service/. Waiting for exact publication confirmation. No background operations.

### Tinkoff signing service MR published

User approved the exact publication proposal with `Да`. Snapshot matched, staged whitespace and bytes verified, and committed patch was identical to the accepted review patch. Pushed commit `bc73e231798709ca3ecda5a1e21e7b2d48c2ef6e` (`add tinkoff signer dev-single deployment`) only on DevOps-884-tinkoff-sign-dev-single. GitLab confirmed Ready [MR13](https://gitlab.youdo.sg/youdo/microservices/tinkoff-e2c-sign-service/-/merge_requests/13), exact body/title/SHA and branches, a.solonenko, no squash and delete source on merge. MR pipeline143678 was running, with build-web3310440 and optional deploy dev3310441 created. No merge, deploy or signing request. Pipeline can be checked or cancelled in GitLab. No local background operations.

### Tinkoff signing service deploy verified

User linked job3310441. GitLab confirms Success at 16:57:34 Moscow after 89 seconds and tinkoff-e2c-sign-service Helm revision1 Deployed. Read-only Kubernetes showed 1/1 Ready, pod Running with zero restarts, only internal tinkoff-e2c-sign-service.dev.youdo.corp ingress, and shared dev-single release still revision1. Internal /health returned HTTP200. No signing request was sent, so functional signing and consumer verification are still untested. No external changes or local background operations by the agent.

### Pechkin edit proposal

User asked to prepare the next MR. Refreshed clean checkout base master78a4776, project youdo/mail/pechkin, proposed branch DevOps-884-pechkin-dev-single is available. Scope is .gitlab-ci.yml (existing v3 manual Helm job include) and devops/dev.yml (web component in dev-single, PORT8080, production=0, HTTP / readiness as in Nomad, three replicas and per-pod CPU/memory matching the current Nomad job, internal pechkin.dev.youdo.corp resolved to private Traefik). Existing templates and tag/build/test/production job eligibility are preserved. Current microservice chart supports this service.

The current stand unsubscribe generator URL is hardcoded and was unresolved from the workstation DNS during the planning check. Cluster reachability and unsubscribe rendering remain distinct acceptance checks. The initial proposal leaves the application endpoint contract unchanged. If runtime evidence confirms the need to replace it, scope an endpoint override separately. No repository work or deployment has started. Waiting for exact first-stage approval. No background operations.

### Pechkin MR prepared

User confirmed exact first-gate edits with `Да`. Created DevOps-884-pechkin-dev-single from refreshed master78a4776 in the existing clean checkout. Actual diff only adds the Helm include and devops/dev.yml. Values keep production=0, existing three replicas and resource sizing (1000m, 512Mi), PORT8080, / readiness and internal pechkin.dev.youdo.corp ingress. No application source change. Helm lint passed and chart master and pending chart output matched byte-for-byte. GitLab CI Lint on tag2.14.24 showed all 11 original jobs unchanged plus optional manual deploy dev; master unchanged. Diff whitespace passed, index empty. No runtime template or unsubscribe link check yet.

Prepared Ready MR `DevOps-884 add pechkin dev-single deployment`, commit `add pechkin dev-single deployment`, branch DevOps-884-pechkin-dev-single to master, assignee a.solonenko, squash off and source deletion on merge. Actual diff, approved candidate body and bound snapshot under /home/slnnk/ai-data/gitlab-workflow/DevOps-884/pechkin/. Opening MR is expected to build and publish its image; existing NODEJS_UNIT_TESTS false, deploy manual. Waiting for publication confirmation. No staging, commit, push, deployment or background operations.

### Pechkin CPU resource correction

User specified leaving both CPU limits and CPU requests at the defaults for dev services. The original Pechkin draft copied the Nomad CPU amount as a request; it had no CPU limit. Removed the explicit request after clarification. Updated the canonical dev-deployment map and learning rule. Current Helm render has neither CPU request nor limit, with 512Mi memory request/limit, three replicas, port8080 and private ingress. Chart master and pending chart render identically. Helm lint and diff whitespace pass; CI file still exactly matches the previous already-linted one-line include. The updated actual diff and bound `proposal-no-cpu.json`/`snapshot-no-cpu.json` replace the earlier publication snapshot. Merge request title, body and source/target remain as proposed. No stage, commit, push, deploy or background operations. Awaiting publication approval.

### Pechkin MR published

User authorized publishing the no-CPU proposal with `Публикуй`. Latest snapshot matched. CRLF-aware staged whitespace passed, and staged/committed bytes matched the reviewed no-CPU diff. Pushed `7d1eaf253c2423fde8f4e2acfe6848feedd6ef1e` (`add pechkin dev-single deployment`) only to DevOps-884-pechkin-dev-single. GitLab verified Ready [MR238](https://gitlab.youdo.sg/youdo/mail/pechkin/-/merge_requests/238), exact source/target/SHA/title/body, assignee a.solonenko, squash off and deletion after merge on. The matching MR pipeline143692 was pending; build-web3310880 and deploy dev3310881 created, with allow_failure true for the deploy. No merge or deploy started. Remote pipeline can be viewed or cancelled in GitLab. No local background commands.

### Pechkin deploy port mismatch diagnosed

User linked job3310881. GitLab confirmed failed at 17:38:04 Moscow with context deadline exceeded. Kubernetes had all three web containers running with zero restarts but 0/3 Ready and connection refused on readiness. Live pechkin-env ConfigMap has PORT8080. Logs from two pods both reported listening on 3005. The local exact MR SHA uses npm start in the existing Dockerfile, and package.json start explicitly sets PORT=3005 via cross-env. This overrides the Helm-provided value. Application code falls back to 3005 naturally when PORT is unset. Shared namespace dev-single remains Deployed revision1 and RabbitMQ1/1; pechkin release revision1 is failed.

Proposed follow-up first gate: in youdo/mail/pechkin reuse DevOps-884-pechkin-dev-single at 7d1eaf2, existing open MR238 targeting master base78a4776. Remove only PORT=3005 from package.json scripts.start, keeping NODE_ENV and npm run server. This restores environment-based port selection while preserving the existing 3005 default. Require new build and separately approved deploy, then validate readiness and test template rendering. No source edit, MR change, deploy or retry performed. No local background operations.

### Pechkin values-only port follow-up prepared

User chose the values-only solution after the port mismatch diagnosis and authorized the exact edit with `Сделай и опубликуй`. Reused the existing branch DevOps-884-pechkin-dev-single at 7d1eaf2, target master78a4776. Changed only devops/dev.yml by removing PORT and setting component port3005 to match npm start. Helm lint and both chart renders passed. Service80 targets3005, readiness path / port3005, internal ingress and three replicas verified, CPU defaults and memory unchanged. GitLab GET confirmed MR238 still open at the baseline with original title and body. No app/CI modification or live retry.

Prepared exact update proposal with `match pechkin helm port to application` for existing Ready MR238, preserving its title and body. Actual diff, proposal and bound snapshot under /home/slnnk/ai-data/gitlab-workflow/DevOps-884/pechkin-port/. Push triggers the existing MR build, optional manual deploy. Awaiting separate exact publication approval. No stage, commit, push, deploy or background operations.

### Pechkin port follow-up published

User confirmed the exact existing-MR update with `Да`. Snapshot matched, the staged/committed patch matched the reviewed diff byte-for-byte, and staged whitespace passed. Pushed commit `ee10032f9777130eb0aa9939a101f9a689c2814b` (`match pechkin helm port to application`) to DevOps-884-pechkin-dev-single. GitLab confirmed [MR238](https://gitlab.youdo.sg/youdo/mail/pechkin/-/merge_requests/238) exact SHA and unchanged metadata. Pipeline143693 running, build-web3310885 running, manual optional deploy dev3310886 created. No deployment or merge by the agent. GitLab pipeline is the only remote work in progress; local checkout clean with no active local commands.

### Pechkin dev deploy verified

User linked job3310886. GitLab confirms Success at 17:47:44 Moscow after 154 seconds. Helm release pechkin revision2 Deployed. Kubernetes showed all three web pods Ready, zero restarts, public Nexus image from pipeline143693 and only internal pechkin.dev.youdo.corp ingress. RabbitMQ1/1 and shared dev-single remained on Deployed revision1. Internal root returned HTTP200 and the GET sample BusinessEmailConfirmation v1 rendered valid HTML with HTTP200. No message was sent.

Source follow-up corrected the earlier dependency assumption: generatorRoutes._getTplParams calls UnsubscribeLink.getLink only when config.isProd and the default layout are selected. The deployed production=0 mode does not use that external generator for the tested preview. Its legacy DNS status is not an acceptance blocker for this preview. No agent-initiated deployment or other external change, no background operations.

### Chat-content edit proposal

User asked to prepare the next MR. Refreshed clean checkout at master f47a22b, project youdo/chat-content, branch DevOps-884-chat-content-dev-single is available. Proposed edits only .gitlab-ci.yml and devops/dev.yml: add shared manual Helm deploy, stable chat-content release in dev-single, uploader and downloader component names matching current build artifacts, existing listener18180 and /debug/vars readiness, 1Gi memory per component and CPU chart defaults. Internal chat-content-uploader.dev.youdo.corp and chat-content-downloader.dev.youdo.corp resolve to the private ingress. Preserve existing custom build and manual release rules. Chart master already supports both Deployments.

Read-only VK test Vault check found S3ACCESSKEYID, S3ACCESSKEY, S3ENDPOINT and S3BUCKET nonempty at the legacy Nomad source secret/dotnet/chat-content and 404 at secret/dev/projects/chat-content. Proposed dev.yml reference targets the dedicated dev path. Copying the four existing test fields into that path requires separate explicit external-write approval. No values printed, no provision, repo edit, publication or deployment. Exact first edit gate awaits approval. No background operations.

### Chat-content configuration prepared and Vault verified

User approved the scoped edits and exact dev Vault write with `Создай секреты в vault dev/projects/chat-content, и опубликуй мр`. Created DevOps-884-chat-content-dev-single from refreshed master f47a22b. Only .gitlab-ci.yml (one include, existing line endings) and devops/dev.yml changed. The values render the two existing images on18180 with /debug/vars, internal .corp hosts, 1Gi memory and CPU defaults. The shared app VaultStaticSecret maps the exact four keys. Helm lint, exact render comparison and whitespace check pass; index empty. CI Lint 1.1.16 preserves 11 previous jobs and adds one optional manual deploy dev; master simulation unchanged.

Verified all source fields nonempty in VK test secret/dotnet/chat-content and confirmed destination absent before the approved write. One POST to secret/dev/projects/chat-content returned HTTP204. Independent readback matched exactly the four authorized S3 fields. No secret values printed or stored in local artifacts. No app deployment or S3 object operations.

Prepared Ready MR publication proposal for youdo/chat-content: branch DevOps-884-chat-content-dev-single to master, commit `add chat-content dev-single deployment`, title `DevOps-884 add chat-content dev-single deployment`, a.solonenko, squash off and branch removal on merge. Opening MR builds and publishes both images; dev deployment stays manual. Exact diff/body and bound snapshot under /home/slnnk/ai-data/gitlab-workflow/DevOps-884/chat-content/. Awaiting second-stage publication approval. No stage, commit, push or MR. No background operations.

### Chat-content MR published

User confirmed the exact publication proposal with `Да`. Snapshot matched, CRLF-aware staged whitespace passed, and the staged/committed diff matched the reviewed patch. Pushed `c02f1a5d8ac740909cd7441ed389515e0d501e56` (`add chat-content dev-single deployment`) only to DevOps-884-chat-content-dev-single. GitLab verified Ready [MR14](https://gitlab.youdo.sg/youdo/chat-content/-/merge_requests/14), exact title/body/source/target/SHA, a.solonenko, squash disabled and source deletion on merge. Matching MR pipeline143695 was running, build3310921 running and optional deploy dev3310922 created with allow_failure true. No merge, deployment or S3 test. Pipeline can be checked or cancelled in GitLab. Local checkout is clean and no local background operations remain.

### Chat-content first deployment checked

User linked job3310922. Job started 18:36:59 and failed at 18:42:15 Moscow, Helm context deadline exceeded. Uploader initially served internal /debug/vars HTTP200. Downloader required1Gi and scheduler reported insufficient memory on all three workers. Kubernetes requested autoscale3 to4; only three nodes were registered at 18:41:37 and downloader was still Pending. Namespace release dev-single was Deployed revision1 and RabbitMQ ready throughout; app VSO SecretSynced and Ready.

After failure, read-only checks observed four Ready nodes, both uploader/downloader Deployment1/1 and zero restarts. Each /debug/vars returned JSON through the Kubernetes Service proxy. App Helm release chat-content revision1 remains failed despite current pod readiness. Private ingress checks from the workstation timed out for both chat-content names and also for a geocoder control request, so ingress response was not verified in the final observation. No object uploaded or downloaded from S3; no retry/deploy initiated by the agent. No background job or local operation remains.

### Seven-minute Helm timeout edit proposal

User requested increasing dev deploy timeout from 5 to 7 minutes after chat-content readiness arrived after autoscaling. Refreshed shared template master17d1580 and confirmed DEV_HELM_TIMEOUT:5m. The existing variable is passed to Helm namespace/app waits and readiness waits for registry, RabbitMQ and PostgreSQL. Proposed first gate: sysadmins/devops-tools/gitlab-ci-templates, new DevOps-884-dev-helm-timeout from origin/master17d1580, change only the default DEV_HELM_TIMEOUT to 7m in v3/.deploy-helm.yml. Validate the one-line diff and effective CI value; no new cluster or deployment work. Awaiting edit approval. No repository edits or background operations.

### Seven-minute Helm timeout prepared

User approved the exact edit with `Сделай`. Created DevOps-884-dev-helm-timeout from refreshed master17d1580. Only v3/.deploy-helm.yml default DEV_HELM_TIMEOUT changed from5m to7m; byte comparison verified other content is identical. GitLab CI Lint simulated chat-content tag1.1.16 using the new effective default, all remaining merged YAML identical and manual optional deploy present. Whitespace check passed and index empty. No live deploy.

Prepared Ready MR proposal `DevOps-884 increase dev Helm timeout`, commit `increase dev helm timeout`, source DevOps-884-dev-helm-timeout to master, assignee a.solonenko, squash and source deletion on merge. CI-disabled project means no job or deploy on publication. Reviewed diff, body, proposal and bound snapshot retained under /home/slnnk/ai-data/gitlab-workflow/DevOps-884/gitlab-ci-templates-dev-timeout/. Awaiting publication confirmation. No stage, commit, push or background operations.

### Seven-minute Helm timeout MR published

User approved the exact publication proposal with `Да`. Bound snapshot matched, and staged/committed diff and whitespace check passed. Pushed `c7677171f048f21febc379280b78839c119ad0db` (`increase dev helm timeout`) only on DevOps-884-dev-helm-timeout. GitLab confirmed Ready [MR96](https://gitlab.youdo.sg/sysadmins/devops-tools/gitlab-ci-templates/-/merge_requests/96), exact title/body/source/target/SHA, a.solonenko, squash and removal after merge. Pipeline listing returned HTTP403 for the CI-disabled template project. No merge, new consumer pipeline or deploy started. Checkout clean; no local operations remain.

### ai-qa namespace scope

User clarified on 2026-11-19 that ai-qa is intended to remain in dev-ai-qa. This supersedes the earlier proposal to move its controller, state and routes into dev-single. The previous 19-item inventory comprised 18 shared rollout targets and ai-qa. Five of the 18 have prepared MRs, and four have successful dev-single deployments. Chat-content workloads became Ready after its Helm job timed out, so ingress and S3 acceptance remain open. The proposed separate Nexus image publication change for ai-qa still uses dev-ai-qa; this clarification grants no edit or rollout approval. Updated active plan, system summary and the central backlog. No runtime changes or background operations.

### Proposed next five outside GitLab Data

User prefers the next batch outside the GitLab data group. Proposed order: userinsurance-gotenberg (pinned converter only), youdo-business-doc-generator (reuse service values and preserve Jenkins compatibility), taskqualitycontrol (the sysadmins test mock and tagged/MR image handoff), HoustonV2Mock (mock ingress preserving per-stand Host fixture isolation), escrow-tinkoff-router (router subimage and test callback routing). All fit the stock microservice chart without app DB/migrations. This is batch selection for review, not an edit or rollout approval. No infrastructure or repository changes, no background operations.

### Gotenberg shared dependency and C2C userinsurance design

User specified that userinsurance itself will use a B2B-like ephemeral deployment in the C2C group. Keep the application's per-stand lifecycle and the shared converter's lifecycle independent.

Propose a Gotenberg-only values file devops/gotenberg-dev.yml and the existing manual Helm job in youdo/vsk/youdo.userinsurance with a job-scoped DEV_HELM_VALUES_FILE. Keep devops/dev.yml for the future C2C userinsurance deploy. The current Nomad Gotenberg image is gotenberg/gotenberg:8.21.1. A stock-chart render produced only Deployment and ClusterIP Service, fixed release userinsurance-gotenberg plus component api, /health on3000, and Service80 to3000. Same-cluster clients can use http://userinsurance-gotenberg-api.dev-single.svc.cluster.local. The full services[].image override preserves the explicit pinned image regardless of ordinary application image/tag arguments.

Wire Policy__GotenbergServiceUrl for the future C2C API/worker/scheduler via their dev values, reusing the existing configurable key. Confirm C2C uses the same dev cluster before selecting Service DNS. Existing Nomad stage/prod job definitions have their own Gotenberg release logic. Check conversion of a test policy from one C2C namespace and verify creation/destruction of a second C2C stand does not change the shared converter release revision. No current C2C-specific template entry was found in the two inspected CI repos. This is a design proposal and temporary render only. No repo or external changes; no background operations.

### Escrow router shared dependency and C2C escrow design

User extended the same placement decision to escrow.tinkoff and escrow-tinkoff-router. Keep escrow.tinkoff ephemeral in the C2C catalog, and deploy the router separately in dev-single, using an independent values file and optional manual Helm job in the same repository. The current build-router produces the /router image. A stock-chart temporary render using the explicit full component image, ASPNETCORE_URLS8080 and /hc yielded ConfigMap, Deployment and a ClusterIP Service http://escrow-tinkoff-router-api.dev-single.svc.cluster.local. A same-cluster C2C consumer sets Router__Url to that address.

Existing code caches route registrations by request key for eight hours in the process. Keep a single serving router instance for the test flow and verify that both registration and the Tinkoff test callback reach that same router and route to the intended stand. Determine the callback network route before switching test consumers; existing Nomad test and production routes are part of the current lifecycle. Include two C2C fixtures to check independent request keys and routing. No application, CI or infrastructure change; this is a design and temporary render only. No background operations.

### Custom shared dependency job names verified

User asked whether the shared jobs can be named deploy dev gotenberg and deploy dev router. Tested the repository-local GitLab CI composition without editing files: include the existing v3/.deploy-helm.yml, suppress its visible deploy dev alias in that project with rules when never, and create the named job extending the shared job with its own MR/manual release rule references and DEV_HELM_VALUES_FILE for the dependency. CI Lint simulations on userinsurance0.0.69 and escrow.tinkoff13.8.12 retained all39 and40 existing jobs respectively and added exactly one optional manual job with the proposed name. Shared template and chart require no changes for this design. The future C2C jobs can remain separate. No repository edits, pipeline trigger, deploy or background operations.

### Gotenberg and Escrow shared deployment edit proposals

User requested separate MRs for both shared dependencies, Ingress for both, and private plus public entrypoint t-escrow-router.dev.youdo.sg for Escrow. User explicitly excluded values for the main C2C applications. Refreshed repo bases: youdo/vsk/youdo.userinsurance master397ed0c, youdo/microservices/escrow.tinkoff master3ceb86f; existing checkouts clean and proposed branches available. Proposed first gates: DevOps-884-gotenberg-dev-single and DevOps-884-escrow-router-dev-single. In each application repo only add the named optional manual job and its dedicated devops/gotenberg-dev.yml or devops/router-dev.yml. Use existing microservice chart, private userinsurance-gotenberg.dev.youdo.corp and t-escrow-router.dev.youdo.corp, CPU defaults, existing component images/ports and readiness. Router uses the /router build, ASP.NET8080, one replica with Recreate appropriate to its process-local routes. Main devops/dev.yml and C2C catalog remain outside scope.

Independent read-only review confirmed the router registration controller has no local authentication attribute or configured auth middleware. Its public callback paths and private registration must be separated. The chart applies the same path to all hosts. Current public hostname resolves to the public edge and HTTPS returned301 to youdo.sg. Refreshed sysadmins/automation-services master60fc7e85 inventories/yandex/group_vars/balancers_test has explicit public dev vhosts routed to traefik.dev.youdo.corp but no t-escrow-router host. Recommended keep the Kubernetes router Ingress private and configure an explicit public nginx vhost in a separate edge MR. Allow only the four GET callback paths and two POST notification paths, with fixed private upstream Host and preserved path/query/body. Validate no public access to route registration, then prove a sandbox callback for a newly registered route reaches its intended C2C stand. Current Nomad routes and banking sandbox endpoint selection are separate rollout concerns. No confirmed public router flow existed at planning time.

Await explicit approval for the two application changes and, separately, the public edge scope. No code, pipeline, router or infrastructure edits performed, no deployments or active background reviewer.

### Gotenberg and Escrow router service MRs prepared

After the exact two service proposals and public edge separation, user requested preparation with `Подготовь МР`. Created agreed branches DevOps-884-gotenberg-dev-single from 397ed0c and DevOps-884-escrow-router-dev-single from 3ceb86f. In each repo changed only .gitlab-ci.yml and the dedicated dependency values file. Both named jobs inherit shared deploy dev, retain its optional/manual eligibility and select their dedicated DEV_HELM_VALUES_FILE. The generic job is suppressed locally. Main C2C values remain outside scope.

Gotenberg uses gotenberg/gotenberg:8.21.1 with port3000 and /health on userinsurance-gotenberg.dev.youdo.corp. Router uses the /router built component, ASP.NET8080, Staging env, one replica with Recreate and /hc on t-escrow-router.dev.youdo.corp. Both follow CPU defaults; memory follows the existing Nomad sizing. Helm lint and identical stock/pending chart render checks passed for both. GitLab CI Lint retained all39 job definitions on userinsurance tag0.0.69 and all40 on escrow tag13.8.12, adding only the respective named optional manual dev job. Master simulations unchanged. Whitespace passed and both indexes empty.

Prepared two Ready publication proposals with exact diffs, body and bound snapshots under /home/slnnk/ai-data/gitlab-workflow/DevOps-884/youdo.userinsurance/ and escrow.tinkoff/ (20KiB allocated each). Commits `add gotenberg dev-single deployment` and `add escrow router dev-single deployment`, each with DevOps-884 MR title prefix to master, a.solonenko, squash off and source deletion on merge. Publishing runs existing MR builds, no deployment. The public Escrow entrypoint needs the separately approved edge change; these two service diffs contain internal ingress only. No commits, publication, runtime changes or background operations. Awaiting both publication confirmations.

### Escrow public Host routing clarification

User explained the public proxy forwards the original Host to Traefik, which selects the Service by that host. Current router-dev.yml still has only the .corp ingress host, as prepared in the prior split. A temporary stock-chart render with the requested .sg host showed both names route / Prefix. For the clarified topology, propose adding t-escrow-router.dev.youdo.sg to the router MR values, and preserving that Host on the external Nginx callback-only vhost. Access to registration stays private. This supersedes rewriting the public request Host to .corp in the earlier edge proposal. No new chart changes needed if the edge allowlists callbacks and notifications. The new host is not yet in the checkout, and no Nginx or external change has been applied. Awaiting explicit approval on this material source tweak. No local background operations.

### Escrow router public Host added to local draft

User authorized adding the public host to the router values and requested publication with `Да и опубликуй МР`. Checked the earlier private-only bound snapshot, then added t-escrow-router.dev.youdo.sg as the second ingress host on the existing uncommitted DevOps-884-escrow-router-dev-single branch. Helm lint passed; stock/pending renders are identical. Both host rules route the same Service at80 to the same single Recreate router on8080. CI file matches the already-linted custom job draft exactly. Whitespace check passed; index empty. Main C2C values remain out of the patch.

Refreshed exact Ready MR proposal DevOps-884 add escrow router dev-single deployment, commit add escrow router dev-single deployment, same branch to master, a.solonenko, squash off and remove source on merge. Actual updated diff, MR text and bound snapshot are in /home/slnnk/ai-data/gitlab-workflow/DevOps-884/escrow.tinkoff-public-host/. The public Nginx rule is separately pending and must preserve the .sg Host and only forward callback/notification. No app deployment or edge edits. The earlier private-only snapshot is superseded. Gotenberg draft remains separate. Awaiting second-gate approval of this exact updated publication. No background operations.

### Escrow router MR published

User replied `Да` to the exact public-host publication proposal. Bound snapshot matched. Staged and committed diff matched the reviewed two-file patch byte-for-byte with CRLF-aware whitespace checks. Pushed `431e5349ee10477299a1447d70f30e12d61d30ef` (`add escrow router dev-single deployment`) only to DevOps-884-escrow-router-dev-single. GitLab verified Ready [MR52](https://gitlab.youdo.sg/youdo/microservices/escrow.tinkoff/-/merge_requests/52), exact body/title/SHA/source/target, a.solonenko, squash off and source deletion on merge. Pipeline143703 was running; build-router3310985 and optional manual deploy dev router3310988 were created. No deploy, merge, Nginx or Gotenberg change. Remote pipeline can be viewed or cancelled in GitLab; local checkout clean, no local operations remain.

### Gotenberg MR published

User confirmed the exact Gotenberg publication with `Да`. Snapshot matched, CRLF-aware whitespace passed and staged/committed diff matched approved bytes. Pushed `60f2a4f47625f42f7cbe74a8593f0d6c0b762204` (`add gotenberg dev-single deployment`) only on DevOps-884-gotenberg-dev-single. GitLab independently verified Ready [MR77](https://gitlab.youdo.sg/youdo/vsk/youdo.userinsurance/-/merge_requests/77), exact metadata and body, a.solonenko, no squash and source deletion on merge. Matching MR pipeline143704 was running and optional manual deploy dev gotenberg3311017 was created. No merge or deploy triggered. GitLab pipeline can be checked or cancelled in the UI; checkout clean and no local background operations.

### Chat-content tag deployment verified

User linked job3310972. GitLab confirmed success at 19:08:49 Moscow after 26.6 seconds, Helm chat-content revision3 Deployed. Both /debug/vars endpoints returned HTTP200 over their respective internal .corp ingresses. Read-only Kubernetes confirmed both tag1.1.17 images running with zero restarts, Deployments1/1 Ready, app VaultStaticSecret Ready and SecretSynced. RabbitMQ1/1 and dev-single remains Deployed revision1. Earlier revision1 and2 status is superseded. S3 upload/download remains untested. No deployment or S3 operation initiated by the agent, no background operations. Refreshed aggregate scope counts in the plan and system map.

### Escrow router deployed; chat-content S3 check waived

User linked job3310988 and explicitly waived chat-content upload/download verification. The functional S3 round trip is removed from chat-content's open acceptance, with no claim it ran. Health and ingress evidence for chat-content remains verified.

Read-only checks confirm Escrow job3310988 Success at 19:34:26 Moscow, about35 seconds, router Helm revision1 Deployed. Deployment1/1 Ready and zero pod restarts. Both requested .corp/.sg host rules exist in the Kubernetes Ingress and private /hc returned200. External .sg root still returned301 to youdo.sg; the public Nginx Host forwarding and path allowlist remain pending. Shared dev-single stayed revision1. No callback or S3 request was sent, no edits or deployments initiated, and no background operations.

### Shared Gotenberg deploy verified

User linked job3311017. GitLab confirmed Success at19:35:51 Moscow after approximately40 seconds. The userinsurance-gotenberg Helm release is revision1 Deployed. Kubernetes confirmed Deployment1/1 Ready, pod Running with zero restarts, and only internal userinsurance-gotenberg.dev.youdo.corp ingress. Its internal /health returned HTTP200. The shared dev-single release remains revision1 Deployed. Document conversion through C2C userinsurance remains to verify after it is wired to the converter. No deployment, conversion call or other external mutation initiated by the agent. No background operations.

### Gotenberg PDF conversion check waived

User explicitly waived the proposed PDF conversion verification after C2C userinsurance is connected. Removed that check from the active acceptance criteria and retained successful deploy, Ready pod and private /health HTTP200 evidence. This does not change the already agreed C2C dependency design. No PDF conversion performed or claimed. No deployment, configuration or external changes. No background operations.

### Live dev-single service count

A fresh Kubernetes Deployment read for dev-single confirmed seven application releases, all Ready: geocoder, blec, tinkoff-e2c-sign-service, pechkin, chat-content, escrow-tinkoff-router and userinsurance-gotenberg. Counting by release keeps both chat-content components under one service. Pechkin is 3/3; each other Deployment is 1/1. RabbitMQ is namespace infrastructure and ai-qa uses its own namespace. This is 7 of the 18 shared service targets. No changes or background operations.

### YouTrack deployment progress update proposed

User requested striking out the services already deployed and adding all related MRs in the issue. Fresh authenticated GET confirmed DevOps-884/id71-138332 and the original19-item list. Prepared a single description-only change: strike exactly the seven verified dev-single releases and append an MR section containing the seven service MRs and four template MRs. GitLab global title search found exactly those11 MRs, all merged. The helm-charts edits are still local. Other issue text, order, ai-qa and undeployed entries are preserved.

Exact current and proposed descriptions and actual diff are retained for review and guarded readback under /home/slnnk/ai-data/devops-884/description-rollout-proposal.json and description-rollout.diff. Waiting for explicit approval of this description edit. No YouTrack mutation, no comments, no background operations.

### YouTrack deployment progress updated

User confirmed the exact description-only change with `Да`. Fresh GET matched task DevOps-884/id71-138332 and the saved original description. One approved POST returned HTTP200. Independent GET confirmed byte-for-byte approved description, unchanged issue title, seven struck service names and eleven exact MR links (seven service and four shared CI). Sanitized receipt saved at /home/slnnk/ai-data/devops-884/description-rollout-receipt.json. No comment, status, repository or cluster mutation. No background operations.

### YouTrack dedicated Merge Request field proposal

User pointed out the issue's dedicated MR field after the description edit. Authenticated GET confirmed Merge Request id222-47, type TextIssueCustomField and empty value. Proposed one guarded issue update moving the 11 exact MR URLs into that field as a Markdown list and removing only the previously added duplicate section from description, preserving all seven strikethroughs and other text. Checked the official YouTrack TextFieldValue update schema. Exact two-field proposal and previews in /home/slnnk/ai-data/devops-884/move-mr-field-proposal.json, move-mr-field.diff and merge-request-field-preview.md. Waiting for confirmation. No YouTrack mutation or background operations.

### YouTrack MR links moved to the dedicated field

User confirmed the exact two-field update with `Да`. Fresh GET matched approved prior description and empty Merge Request field. One approved POST returned HTTP200. Independent GET confirmed exact updated description with seven struck service entries and the dedicated Merge Request field containing all11 URLs in the approved order. Also checked that the rendered text contains all11 clickable link targets. Removed the duplicate description section; issue title preserved. Receipt retained at /home/slnnk/ai-data/devops-884/move-mr-field-receipt.json. No comments, state or other changes, no background operations.

### Template-only YouTrack comment draft

User requested a draft with linked MR number and concise change per entry, only CI template MRs. Read-only GitLab GET verified !93–!96 merged, and issue inspection found zero existing comments. Exact four-entry Russian Markdown draft at /home/slnnk/ai-data/devops-884/template-mrs-comment.md. Draft only; no comment or issue update requested or performed, no background operations.

User requested the repository name at the start of the template-only draft. Updated the saved draft header to sysadmins/devops-tools/gitlab-ci-templates and retained the four entries. No comment posted.

### Template-only YouTrack comment published

User approved publishing the exact revised draft and directed adding a new comment without checking the existing comment list again. One POST to DevOps-884/id71-138332 returned HTTP200 and created comment74-125683. Direct GET of that comment matched the exact Russian draft: repository heading and four linked template MRs only. No existing comment list requested for publication. No other issue field changes. Receipt at /home/slnnk/ai-data/devops-884/template-mrs-comment-receipt.json. No background operations.

### Separate service YouTrack comment drafts

User requested one comment per deployed service, following the existing template-comment format. Verified the seven struck entries in the issue, the repository heading in comment74-125683 and the seven merged service MRs via GitLab. Prepared seven separate concise Russian drafts with repository heading, linked MR number and description of its actual diff. The Escrow description covers configured host rules and does not claim public Nginx availability. Exact drafts saved under /home/slnnk/ai-data/devops-884/service-mr-comments.json for review. No publication or other background operations.

### Separate service comments published

User approved the seven exact service drafts with `Опубликуй эти комментарии`. Confirmed issue DevOps-884/id71-138332 and no existing matching service drafts or MR references in comments. Created one comment per service, IDs74-125685 through74-125691. Independent direct GET of each verified its exact approved text and single MR link. All seven IDs are distinct. Receipt retained at /home/slnnk/ai-data/devops-884/service-mr-comments-receipt.json. No issue field, template comment or other change. No background operations.

### TaskQualityControl edit proposal (2026-11-23)

The user requested preparation of a service MR. The clean checkout is on the earlier attestation branch. GitLab master and local origin/master both point to a81f45eac2e4c472ec1e9ba917be17a64a0d0995. The proposed branch DevOps-884-taskqualitycontrol-dev-single is available locally and on origin. Repository sysadmins/taskqualitycontrolfortest targets master.

Propose limiting changes to .gitlab-ci.yml and devops/dev.yml. Build a unique image in the MR pipeline and pass the published image to an optional manual Helm job. Use the existing microservice chart in dev-single and a private dev ingress. The old Dockerfile exposes port 80, and the Nomad spec uses TCP health. Preserve the master/tag builds, tag naming, attestation setting and manual VK test deployment. Before publication verify effective CI for MR/master/tag and the rendered image, probes and ingress. Runtime fixture acceptance follows a separately authorized deployment. First edit approval is pending. No repository changes or jobs were started.

### HoustonV2Mock edit proposal (2026-11-23)

The user requested preparation of an MR for HoustonV2Mock under DevOps-884. YouTrack confirms the service is a shared dev target and replaces both Houston V2 test interfaces. The clean checkout at /home/slnnk/git/houstonv2mock is on the previous Nomad fix branch. GitLab default branch master and local origin/master agree at e10c1e21f4327060d36edbab0e4dfeda89763165. No matching DevOps-884 branches or open MRs were found. Propose new branch DevOps-884-houstonv2mock-dev-single in youdo/mock/houstonv2mock targeting master.

Propose a scoped MR image build, exact per-pipeline handoff to the optional manual Helm job and service values for a single replica in dev-single. Preserve existing master/tag builds and manual Nomad jobs. The cache and both test interfaces already share a hostname-derived key, but the default regular expression matches test labels only. Propose dev-only HostToDataKeyRegex and a private *.houstonv2mock.dev.youdo.corp ingress with one label per stand. The two candidate hostnames stand-a.houstonv2mock.dev.youdo.corp and stand-b.houstonv2mock.dev.youdo.corp resolve via DNS. Routing and runtime isolation have yet to be verified. Verify Helm rendering, MR/master/tag job selection and cache key isolation locally before the publication proposal. Live checks follow an authorized deployment. Consumer configuration is outside this service MR proposal.

Checkpoint: waiting for the first edit approval for this repo, branch and scope. Repository files and remote GitLab state were read only. All commands finished.

## Task metrics: DevOps-884-houstonv2mock

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "DevOps-884-houstonv2mock",
  "created": "2026-11-23T18:57:33.460175+03:00",
  "first_result": "unknown",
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
  "evidence": "Ready MR !22 published, pipeline 143941 passed, and user-started job 3316923 deployed Ready with both ingress hosts returning HTTP 200.",
  "updated": "2026-11-24T00:22:20.477014+03:00"
}
```

### TaskQualityControl template migration direction (2026-11-23)

The user replaced the additive legacy CI proposal with a migration to gitlab-ci-templates and explicitly excluded production deployment. Use v3 main, dotnet and Helm templates. Preserve builds for master and existing tags, including staging-*; the default v3 manual-mode rule only matches semver tags, so scope the required rule overrides to this project. Keep a manual VK test deploy on tags, the same Nomad target and the same datacenter/proxy routing. The v3 .NET build publishes a component image. Pass that exact build output to both dev and VK test, preserving the previous Nomad image path as its default for other callers. Check .NET 2.1 build compatibility, incl. the known internal images and public image name, before publication. Production jobs are excluded. Proposed branch and base from the previous section still match GitLab. Repository edit confirmation is pending for the revised scope.

#### HoustonV2Mock CI scope correction

The user directed that CI move to gitlab-ci-templates with no production deployment. This supersedes the earlier proposal to add an MR build beside legacy CI. The repository, proposed branch and base remain youdo/mock/houstonv2mock, DevOps-884-houstonv2mock-dev-single and master e10c1e2.

Use shared v3 image variables and registry login, the dev Helm job and the single-instance Nomad test jobs. Keep the current .NET 3.1 Dockerfile for the service-specific build. Plan to publish the image to Nexus and adapt the Nomad spec to consume the same image reference used by the pipeline. Preserve automatic build entry points for master and tags and keep VK test and public-test deployments manual and tag-only. Preserve the distinct public-test proxy suffix and the explicit VK target. Production deploy and release templates are out of scope. Before publication verify the effective MR, master and tag jobs, including absence of production jobs, and image selection in Helm and Nomad. The previously proposed dev-single ingress and Host-based isolation are still in scope. No repository edits or publication. First edit approval remains pending. No background operations.

### TaskQualityControl publication proposal (2026-11-23)

The user approved the revised branch/base and edit scope with `Да`. Created DevOps-884-taskqualitycontrol-dev-single from a81f45e in the clean registered checkout. The prepared patch contains .gitlab-ci.yml, staging.nomad and devops/dev.yml. It uses v3 main, .NET, Helm and single-test templates with .NET 2.1 and the existing attestation setting. Shared build publishes an api component image. The service rules retain master and tag builds, including staging-*; MR images use pipeline-specific tags. The optional MR Helm job targets dev-single. Manual VK test on tags receives the exact api image and port 8080. Other Nomad callers keep the old image path and default port 80. Production jobs are absent and the inherited Yandex public test job is disabled.

CI Lint simulations passed for master and staging-0.0.8. The merged MR rules admit prepare-nuget, set-variables, build-api and optional deploy dev. Ordinary feature-branch push has no jobs. The shared CI ref c74bea9 matches GitLab. Helm lint and render on chart master 3254a7f confirmed the image, private ingress, listener and both TCP probes. Offline Nomad serialization checked legacy and template image and port handling, as well as VK routing. Whitespace checks passed, the index is empty, the base matches GitLab, and the source branch and matching MR are absent remotely. A real build and a live deployment are pending.

Propose Ready MR DevOps-884 migrate taskqualitycontrol to shared ci templates, source DevOps-884-taskqualitycontrol-dev-single to master, commit migrate taskqualitycontrol to shared ci templates. Exact body, patch, checks and bound snapshot are in ~/ai-data/gitlab-workflow/DevOps-884/taskqualitycontrolfortest/. Creating the MR triggers build-api and publication of an MR-specific api image to Nexus; deploy dev is optional and manual. Publication approval is pending. No stage, commit, push, MR creation or deployment was attempted. No background operations remain.

### TaskQualityControl MR publication verified (2026-11-23)

User confirmed the exact publication and the MR-triggered Nexus image publication with `Да`. The approved snapshot and remote base matched before staging. The index was initially empty. The staged diff matched the approved patch byte-for-byte per file after normalizing path order. The committed patch matched the staged patch. Pushed f63c5dee9da7c5270090a75550b5506b59225d32 on DevOps-884-taskqualitycontrol-dev-single, then created and read back [Ready MR !12](https://gitlab.youdo.sg/sysadmins/taskqualitycontrolfortest/-/merge_requests/12) to master. Verified title, exact description, SHA, source, target, assignee, squash disabled and source deletion enabled. The task branch is clean and tracks origin.

[MR pipeline 143931](https://gitlab.youdo.sg/sysadmins/taskqualitycontrolfortest/-/pipelines/143931) was running at the last read. set-variables succeeded, prepare-nuget was running, and build-api was created. The deploy dev job exists with allow_failure true and has not run. The actual job list has no prod or VK test jobs in this MR pipeline. Image publication and dev acceptance remain unverified. No local background process remains. No merge, tag, manual play, deployment or tracker write was performed.

### HoustonV2Mock CI migration prepared

The user replied `Да` to the revised edit proposal for youdo/mock/houstonv2mock, branch DevOps-884-houstonv2mock-dev-single from master e10c1e2. Created that branch in the clean existing checkout. The task diff contains .gitlab-ci.yml, devops/dev.yml and staging.nomad. The v3 main, Helm and single-instance test templates provide the common CI behavior. The service keeps the Dockerfile and builds the /api image in Nexus. Both Nomad jobs still use the staging environment and are manual on tags. They retain explicit target variables and the distinct public-test proxy suffix. Direct HCL callers keep the old image default. The dev ingress uses a dev-only host regex and Recreate strategy for the singleton in-memory service. CI includes no production jobs.

GitLab CI Lint verified master and 0.0.35 job selection. Merged rules cover MR build and optional manual dev, and both manual tagged Nomad jobs. Helm lint and render verified port 8080, the exact public Nexus /api image and private ingress. Local Nomad rendering verified both targets and the legacy default. Docker build passed, and a loopback HTTP test verified that the same experiment and subject yielded distinct groups for two stand hosts in both APIs. The container stopped. Live runner build, Nexus publication and cluster rollout are pending.

Prepared changes.patch, proposal.json, exact body and bound snapshot under /home/slnnk/ai-data/gitlab-workflow/DevOps-884/houstonv2mock/. Commit is `migrate houstonv2mock ci to shared templates`. Ready MR title is `DevOps-884 migrate HoustonV2Mock CI to shared templates`, targeting master, assignee a.solonenko, squash off and source deletion on merge. Opening the MR will build and publish a pipeline-specific Nexus image. The first repo-edit gate is complete. Waiting for the separate publication approval. The Git index is empty, and no commit, push, MR or deployment was performed. No background operations remain.

### TaskQualityControl default CI rules correction (2026-11-23)

The user questioned the local .build-rules and directed the build to use template defaults. The local rules were introduced to preserve the legacy master and arbitrary tag builds from the first proposal. The user rejected that override in favor of the shared v3 policy. On the default manual mode, .rules-mr and .rules-prod admit MR pipelines and plain semver tags; they skip master and staging-* tags. Default prod rule names select refs, and the service includes no prod jobs.

Propose a follow-up to existing Ready MR !12, reusing DevOps-884-taskqualitycontrol-dev-single at f63c5de with target master a81f45e. Change only .gitlab-ci.yml. Remove .build-rules, the set-variables override and build-api.rules. Restrict the existing tag-only VK test job through the shared .rules-prod-manual rule, so a staging-* pipeline cannot offer deploy without a corresponding build. Preserve the MR-only optional dev job. Verify the effective MR and semver job lists and show the skipped master and staging-* cases before publication. Changed pipeline eligibility requires first-stage confirmation for this revised scope. Local and remote refs were verified, and the checkout is clean.

### TaskQualityControl standard single test jobs prepared (2026-11-23)

The user requested v3/.deploy-test.yml with DEPLOY_TEST_PER_STANDS set to the string false, then specified matching the standard single deploy flow for both vk-test and yandex-public-test, citing youdo-business-doc-generator. Verified its master bdee550 matches GitLab and uses the regular test include and devops/test.hcl. Applied those changes on the current !12 source at f63c5de. Removed local build rules, the dedicated test include and both local test job definitions. The existing MR-only Helm dev job is retained. New devops/test.hcl resolves the standard APP_IMAGE_PUBLIC_NAME and APP_IMAGE_TAG through the template vars and uses port 8080, existing TCP health and test ingress routing. Restored staging.nomad to the exact target base for legacy callers.

GitLab accepted the merged configuration. MR rules allow build plus manual dev, VK and Yandex public test. Semver allows build plus manual VK and Yandex public test. Master, staging-* and ordinary branch pushes are empty under the default mode. No prod deploy jobs. Offline Nomad serialization passed for vk-test and public-test, with the correct /api image, port and ingress. !12 is open and verified at f63c5de, and previous pipeline 143931 succeeded.

Propose commit use standard single test jobs for taskqualitycontrol on the current source and update the existing Ready !12 description, keeping title and target. Patch, exact body, checks and bound snapshot are in ~/ai-data/gitlab-workflow/DevOps-884/taskqualitycontrolfortest/single-test/. A push to !12 triggers the automatic build and publishes a unique MR image to Nexus. Deployments are manual. Publication approval is pending. No new commit, push, MR update or deployment was started. No background operations remain.

### TaskQualityControl Nexus image path verified (2026-11-23)

The user clarified that the shared templates publish to Nexus. Verified v3 maps APP_IMAGE_NAME to NEXUS_HOST and APP_IMAGE_PUBLIC_NAME to NEXUS_PUBLIC_HOST. The successful build-api job 3316865 confirms the push repository msk3-nexus.youdo.corp/sysadmins/taskqualitycontrolfortest/api with the pipeline-specific tag from 143931. The standard single test jobs supply the Nexus pull endpoint through APP_IMAGE_PUBLIC_NAME, and Helm also uses APP_IMAGE_PUBLIC_NAME. The earlier registry.youdo.sg input was only a sample in offline serialization, and the legacy staging.nomad retains its master image path outside the shared CI flow. Repeated offline serialization for both test targets using the observed Nexus repository path and MR tag. No project edit or CI job started in this clarification.

### TaskQualityControl unused Dockerfile removed (2026-11-23)

User authorized removal if the root Dockerfile is unused. The old master CI references it, but the task branch extends .dotnet-build-docker and has no local Dockerfile reference. The successful build-api job 3316865 loaded the shared dotnet.Dockerfile, and no other build or compose reference was found in the working tree. Removed the root Dockerfile, without other code edits in this step, and repeated the merged CI rule checks successfully. This removal is part of the same MR as the CI migration. The updated patch, MR description, checks and snapshot are in ~/ai-data/gitlab-workflow/DevOps-884/taskqualitycontrolfortest/final-single-test/ and supersede the earlier single-test proposal. Publication is pending. No pipeline or background work was started.

### TaskQualityControl standard single test update pushed (2026-11-23)

The user authorized the branch push with `Сделай push`. The final-single-test snapshot and both remote refs matched. The index was empty before staging the four approved paths. The staged file patches matched the proposal after normalizing file order. The resulting commit patch matched the staged patch exactly. Pushed commit 3618c13f410aea22d889c3b0014d90cbec187889 to the existing source branch and verified [Ready !12](https://gitlab.youdo.sg/sysadmins/taskqualitycontrolfortest/-/merge_requests/12) at that SHA. Its description is still the previously published text. [Pipeline 143932](https://gitlab.youdo.sg/sysadmins/taskqualitycontrolfortest/-/pipelines/143932) was running during verification. No manual deploy was started. The branch is clean and no local background work remains. The task remains in the existing central TODO until rollout and acceptance.

### TaskQualityControl obsolete staging spec removed (2026-11-23)

The user explicitly requested the single-file deletion and push with `Удали и сделай push` after confirming both template jobs use devops/test.hcl. Removed staging.nomad, superseding the earlier decision to retain it for hypothetical legacy manual callers. GitLab CI Lint merged rules and offline Nomad renders for vk-test and public-test passed. The staged and committed patches matched the reviewed single-file deletion byte-for-byte. Pushed 02609f369084f09933fde1c6d55de95600dbe27a and verified [Ready MR !12](https://gitlab.youdo.sg/sysadmins/taskqualitycontrolfortest/-/merge_requests/12) at that SHA. [Pipeline 143933](https://gitlab.youdo.sg/sysadmins/taskqualitycontrolfortest/-/pipelines/143933) was running at readback. No manual deployment or description update requested. Checkout clean and no local background operations.

### TaskQualityControl default dev deploy rules assessment (2026-11-23)

The user questioned the project-local deploy dev MR-only override. It originated in the first rollout scope as an explicit restriction to MR. The shared v3 Helm job already has optional manual rules for MR and semver tags in the default manual mode. Evaluated the merged CI configuration with the local block removed in a temporary copy. MR jobs were unchanged, semver gained optional manual deploy dev, and master, staging-* and ordinary branch pushes remained empty. No prod jobs appeared. Propose removing only the project override in .gitlab-ci.yml on the existing !12 source at 02609f3. This would expand manual dev eligibility to semver tags. No repository edit or additional push was made in this assessment.

### TaskQualityControl default Helm deploy rules pushed (2026-11-23)

User authorized removal and push with `Удали и сделай push`. Removed only the project-local deploy dev override. GitLab accepted the merged configuration. MR and semver rules both expose the optional manual deploy dev and single VK and Yandex test jobs; master, staging-* and ordinary branch pushes are empty. The committed patch matched the reviewed and staged patch byte-for-byte. Pushed 367e4b966e464d19f037abf18a8b6e3eb65b5d64 and verified Ready !12 at that SHA. Pipeline 143934 was running on readback. There was no manual deploy or description update. Checkout clean; no local work remains.

### TaskQualityControl build delay traced to Docker Hub frontend (2026-11-23)

Job 3316875 spent 26 seconds preparing the Docker executor and less than one second queued. The main delay was step #4 of the shared v3 dotnet.Dockerfile, which declares `# syntax=docker/dockerfile:1`. BuildKit resolved the Docker Hub frontend in 1.4 seconds, then had downloaded only 8.39 of 15.19 MB after 162.1 seconds. The job remained running at 199 seconds. Completed comparison jobs 3316865 and 3316869 took 462 and 117 seconds overall, with 407.2 and 57.0 seconds respectively on this same frontend step. Both confirmed internal registry.youdo.sg base images for .NET SDK and ASP.NET 2.1. The GitLab executor and dind images also come from registry.youdo.sg; the app image/cache use Nexus. The observation identifies the stalled pull, with no evidence for assigning the slowness to a particular network component. Read-only investigation; no background operation started by the agent.

### TaskQualityControl built-in Dockerfile frontend pilot (2026-11-23)

The user requested a build without the syntax directive. Archived TaskQualityControl 367e4b9 and the v3 .NET Dockerfile and required companion files from templates c74bea9 into a disposable context. Removed only the syntax directive from the copied Dockerfile. Ran an isolated local DinD using the exact digest from job 3316875 (25d0dc3), with Docker Engine 20.10.17. The first build reached dockerfile.v0 and hit anonymous registry authorization 403 for the .NET images. Pulled the internal SDK and runtime images through the workstation client and loaded them into the isolated daemon.

Full build and export succeeded in 62 seconds after image preload. No docker/dockerfile frontend resolution or download appeared. Output image d5080e086d0dc10c23d53c07258704722e17eab5d8d41bd64df98aa33c06c0da uses nonroot:nonroot. A container smoke check confirmed the DLL exists and the nonroot user owns the executable entrypoint. The test used the CI DinD image on the workstation, with vfs storage and preloaded base images. It did not run in GitLab or publish an image. Test container and raw scratch data were disposable. Neither repository was edited during the pilot.

### Shared .NET Dockerfile frontend MR edit proposal (2026-11-23)

The user asked to prepare an MR in the shared templates after the TaskQualityControl pilot. Existing checkout ~/git/gitlab-ci-templates is clean on the earlier dev Helm timeout branch. Project sysadmins/devops-tools/gitlab-ci-templates defaults to master. Local origin/master and GitLab agree at c74bea9f816a9e127169e0f35f8314450a2aac3a. Proposed branch DevOps-884-bundled-dotnet-frontend is absent locally and remotely and has no open MR. The GitLab project has no custom CI config path and repository master has no root .gitlab-ci.yml.

Proposed edit deletes only the syntax directive in v3/files/dotnet.Dockerfile. v3 .NET builds will select the BuildKit frontend bundled in the runner image. The TaskQualityControl pilot validated an application build, export and file permissions using the same exact DinD as CI. Validate the actual diff against the tested input before publication. Later consumers will load the revised main branch Dockerfile once the shared change merges. First edit approval is pending. No repository change or background process started.

### Shared .NET frontend MR publication proposal (2026-11-23)

User confirmed the exact branch, base and edit scope with `Да`. Created DevOps-884-bundled-dotnet-frontend from current master c74bea9 in the registered checkout. The diff deletes exactly the first line of v3/files/dotnet.Dockerfile; resulting bytes match the locally tested TaskQualityControl pilot input. Whitespace check passed and the index is empty. No existing matching branch or MR, and the repo has no .gitlab-ci.yml or CI config override.

Propose commit use bundled buildkit frontend for dotnet builds and Ready MR DevOps-884 use bundled buildkit frontend for dotnet builds to master. Patch, exact description, checks and bound snapshot are in ~/ai-data/gitlab-workflow/DevOps-884/gitlab-ci-templates-bundled-dotnet-frontend/. Push and MR creation are not expected to start any pipeline or app deploy. Subsequent builds consume the change after a separate merge to master. GitLab runner execution remains unverified for the modified Dockerfile; the pilot used the exact CI DinD locally. Publication approval pending. No staged changes, commit, push, MR or background operation.

### Shared .NET frontend MR published (2026-11-23)

User authorized publication with `Публикй мр`. Snapshot and remote master matched. Staged and committed patch matched the approved one-line deletion byte-for-byte. Pushed b6e036c96721c9df391b5b332ae21e8137a84051 on DevOps-884-bundled-dotnet-frontend and published [Ready MR !97](https://gitlab.youdo.sg/sysadmins/devops-tools/gitlab-ci-templates/-/merge_requests/97) to master. Verified exact title/body, branch/target, SHA, assignee, default squash enabled and source deletion enabled. MR shows no head pipeline and no conflicts. The pipeline listing API returned HTTP 403, so it could not independently verify pipeline absence. This project has no configured CI file. Checkout is clean and tracks origin; no agent-started process remains. Merge and the first downstream CI run with the new template remain pending.

### TaskQualityControl Nomad group port prepared (2026-11-23)

User requested the generator's group port pattern and explicit platform ports: Nomad 80, Kubernetes 8080. Verified generator master bdee550 in GitLab. In the existing !12 branch at 367e4b9 changed only devops/test.hcl. Docker config now uses ports = ["api_port"], group network maps api_port to container port 80, and registration and TCP check use api_port. The Nomad application listener is 80. Helm values remain unchanged and the rendered Kubernetes listener, probes and Service targetPort are 8080.

Offline Nomad renders passed for vk-test and public-test. The actual Nexus image from MR pipeline 143933 (manifest digest 5a806dee3a3faeb28e2f090e0e98f4799c56a1d2eb424e460fe0db2e0c3370c9) responded with HTTP 200 and true to local POST /evaluation/testdata on port 80 while running as nonroot. This was a local Docker smoke check. No Nomad deployment was run. The prepared diff, proposal and snapshot are in ~/ai-data/gitlab-workflow/DevOps-884/taskqualitycontrolfortest/nomad-port80/. Proposed commit use port 80 for taskqualitycontrol nomad jobs. Push to the existing Ready !12 triggers the normal MR build and Nexus publication, with deploy jobs manual. Publication pending. Test containers are removed and no background operations remain.

### TaskQualityControl Nomad group port pushed (2026-11-23)

The user authorized publication with `Публикуй`. The approved snapshot and remote refs matched. Only devops/test.hcl was staged, and its staged and committed patches exactly matched the approved patch. Pushed 3b45381efae317a5945b5410a9da08d942e5fcbd to the existing branch and verified [Ready !12](https://gitlab.youdo.sg/sysadmins/taskqualitycontrolfortest/-/merge_requests/12) at that SHA. [Pipeline 143935](https://gitlab.youdo.sg/sysadmins/taskqualitycontrolfortest/-/pipelines/143935) was running on readback. Nomad port is 80 and Kubernetes port remains 8080. No manual deploy was started. Checkout is clean and no local background work remains.

### TaskQualityControl first dev install timed out (2026-11-23)

The user provided [deploy dev job 3316888](https://gitlab.youdo.sg/sysadmins/taskqualitycontrolfortest/-/jobs/3316888) from pipeline 143935 at 3b45381. Job failed at 19:57:46 MSK after 428.7 seconds. The existing RabbitMQ deployment rolled out successfully. Helm began the first install of taskqualitycontrol and returned context deadline exceeded after its seven-minute wait. No pod-level cause is printed in the job trace. Current ingress returned HTTP 503 for TaskQualityControl; geocoder returned HTTP 200 through the same dev ingress path.

Build-api 3316887 succeeded and the exact MR image was pulled from Nexus (manifest efdf047a359e23191641ebb0993ac0ff5e1f128605983c28bb590fb1f34be706). In local Docker with 256 MiB, its nonroot app listened on 8080 and returned HTTP 200/true to POST /evaluation/testdata. Kubernetes events could not be retrieved: the historical endpoint and the recovery kubeconfig default context both timed out, including the outside-sandbox retry. The cloud CLI lookup under its active profile returned NotFound for the previously documented cluster ID, so it did not supply another API route. Pod events and logs remain the missing evidence. No deployment retry, cluster edits or repo changes were made. Test container stopped and no background operation remains.

### TaskQualityControl dev image failure confirmed in VK (2026-11-23)

Group KUBECONFIG_DEV for the shared v3 Helm job targets vk-ms1-k8s-test (10.18.26.57:6443), as documented in the DevOps-918 group credential readback. The existing BuildAPI VK operational kubeconfig and Keystone helper provided read access to dev-single. The previous Yandex kubeconfig attempts targeted different clusters. In VK, deployment taskqualitycontrol-api has zero Ready replicas. Pod events record InvalidImageName and the exact invalid reference /sysadmins/taskqualitycontrolfortest/api:devops-884-taskqualitycontrol-dev-single-143935. It never started.

GitLab project 233 and owning sysadmins group both returned 404 for NEXUS_PUBLIC_HOST. The sysadmins group does define NEXUS_HOST=msk3-nexus.youdo.corp, so the build could publish. The youdo group defines NEXUS_PUBLIC_HOST=nexus.youdo.com with scope * and unprotected, and the Ready geocoder in dev-single uses that host. Verified the exact TaskQualityControl image manifest through nexus.youdo.com. v3 set-variables builds APP_IMAGE_PUBLIC_NAME from the empty NEXUS_PUBLIC_HOST plus the project path; the resulting nonempty leading-slash string passes the Helm shell check and becomes an invalid Kubernetes reference.

The narrow correction is to set NEXUS_PUBLIC_HOST=nexus.youdo.com with scope * at project 233, then run a fresh pipeline so set-variables regenerates its dotenv before manually deploying. No GitLab, cluster or repo change requested in this diagnostic turn. No background operations.

### TaskQualityControl required CI variables audited (2026-11-23)

The user asked for a full variable check for the service pipeline. Paginated GitLab project and owning sysadmins group variable reads showed no required project-level overrides. The group now supplies NEXUS_PUBLIC_HOST=nexus.youdo.com, scope * and unprotected, correcting the previously observed absence. NEXUS_HOST, NEXUS_DOCKER_USER, NEXUS_DOCKER_PASSWORD, KUBECONFIG_DEV, NOMAD_TOKEN_VK_TEST and NOMAD_YANDEX_PUBLIC_TEST_TOKEN are nonempty group variables with scope * and unprotected. The source branch is unprotected. CI derives APP_IMAGE_NAME, APP_IMAGE_PUBLIC_NAME, APP_IMAGE_TAG and NuGet variables. Both service configs contain only their normal nonsecret runtime values and have no separate Vault variables.

The remaining variable gap is NOMAD_YANDEX_PUBLIC_TEST_ADDR, absent in both project and owning group. The equivalent config in the youdo group supplies http://nomad.service.public-test.consul:4646. VK address is built into the template; the generic NOMAD_ADDR is separate from the explicit Yandex address. Token values were neither printed nor persisted. Token presence was verified, while Nomad ACL effectiveness was not tested. The MR head pipeline is still 143935, which predates the confirmed pull variable and contains the failed optional deploy. No change or new pipeline was requested during this check. All operations finished.

### DevOps-884 unpublished work checked (2026-11-23)

Verified two local unpublished drafts: helm-charts DevOps-884-microservice-command-args based on 3254a7f, and houstonv2mock DevOps-884-houstonv2mock-dev-single based on e10c1e2. Both proposal snapshots match the checkout, both masters match GitLab and neither source branch exists on the remote. TaskQualityControl checkout is clean and MR !12 is open at the pushed 3b45381. The shared .NET frontend MR !97 is merged. The seven earlier service checkouts and the ai-qa and doc-generator checkouts have no outstanding worktree edits. No GitLab changes were made.

### TaskQualityControl dev rollout verified (2026-11-23)

User provided [deploy dev job 3316899](https://gitlab.youdo.sg/sysadmins/taskqualitycontrolfortest/-/jobs/3316899) from pipeline 143937 at 3b45381. Job succeeded at 20:21:41 MSK after 25 seconds. Helm release taskqualitycontrol in dev-single is deployed at revision 2. The new pod is Running and Ready with zero restarts and pulls nexus.youdo.com/sysadmins/taskqualitycontrolfortest/api:devops-884-taskqualitycontrol-dev-single-143937. A harmless GET to a unique path returned 404 and appeared in the application pod logs, confirming ingress forwards to the backend. No fixture was written to the live mock. A fresh deployment listing showed eight Ready application releases; RabbitMQ is infrastructure and both chat-content components belong to one release. User started the deployment. No GitLab, YouTrack or cluster mutation was made by the agent. No background operations remain.

### HoustonV2Mock comparison with TaskQualityControl (2026-11-23)

The user asked to compare the unpublished Houston draft with the final TaskQualityControl migration. Houston currently uses a project-local Docker build with upstream .NET 3.1 images, local rules for master/all tags and MR-only Helm, and overrides the single-test jobs to keep tag-only staging deployments. Its checked-out master still matches GitLab at e10c1e2. The existing proposal was explicit about those legacy behaviors and its scope predates the request for similar changes.

The analogous revision would reuse the same branch and base, use v3/.dotnet.yml with publish for HoustonV2Mock.csproj and internal .NET 3.1 SDK/runtime, include v3/.deploy-test.yml with DEPLOY_TEST_PER_STANDS false, and inherit default build, Helm and VK/Yandex test rules. The existing semver release tags remain covered. This drops the legacy master build and allows manual test and dev deploys in MR and semver pipelines. Leave production templates out. Verified internal dotnet-sdk:3.1 and dotnet-core-aspnet:3.1 manifests. The project has no relevant overrides and inherits all required Nexus, Kubernetes and both Nomad settings from youdo; token permissions remain untested.

Move the Nomad spec to devops/test.hcl with api_port mapping to 80 and remove the now-replaced staging.nomad and Dockerfile. Preserve the Houston-specific public-test.public-test proxy and Nomad HostRegexp routing, plus the dev-only wildcard ingress, distinct Host fixture keys and Kubernetes port 8080. Recheck shared .NET build/runtime and fixture isolation with the resulting image. The repository NuGet.Config still uses Baget for its private YouDo.Microservices.Core dependency; verify restore during the migration and preserve the existing source configuration until a build proves any repository change is safe. The revised scope requires the edit confirmation; existing local files and publication snapshot were left alone. No background operations.

### HoustonV2Mock standard CI and port layout published (2026-11-23)

The user approved the revised edits and publication with `Сделай и опубликуй МР`. The prior local draft matched its snapshot. Reused DevOps-884-houstonv2mock-dev-single from e10c1e2. The final diff uses shared v3 .NET build with publish and verified internal .NET 3.1 images, standard MR/semver rules and optional single-test deploys. It removes the root Dockerfile and moves staging.nomad to devops/test.hcl. Nomad uses group api_port to 80 and preserves public-test.public-test routing. Kubernetes uses 8080, the dev-only wildcard Host regex and Recreate. No production template.

GitLab CI Lint passed including 0.0.35 dry run. Helm and offline Nomad renders passed. The full shared Dockerfile build from templates a7f0b44 restored private packages with the existing NuGet configuration and produced nonroot image 92166a7. Local smoke returned separate results for the same subject/experiment on two Host values in both choice APIs, on ports 80 and 8080. Tests used local Docker 27.2 and disposable fixtures. Scratch data and the tagged image were removed.

The staged and committed patches matched the proposed per-file diff. Pushed e1d73b43b8208d594309b57a08d8c13e28b4b255 and verified [Ready MR !22](https://gitlab.youdo.sg/youdo/mock/houstonv2mock/-/merge_requests/22) to master with the exact title/body, assignee and expected merge settings. At first readback [pipeline 143941](https://gitlab.youdo.sg/youdo/mock/houstonv2mock/-/pipelines/143941) was running, with set-variables and prepare-nuget successful and build-api in progress. All three deploy jobs are optional. No manual job or tracker change started. Checkout clean; no local background operations. Final patch, proposal, snapshot and receipts are in ~/ai-data/gitlab-workflow/DevOps-884/houstonv2mock/taskqualitycontrol-parity/.

Final CI readback: pipeline 143941 and build-api 3316922 succeeded. The build job took 42.4 seconds and the trace shows the shared dotnet.Dockerfile without a Docker Hub frontend pull. The exact image manifest is reachable at nexus.youdo.com/youdo/mock/houstonv2mock/api:devops-884-houstonv2mock-dev-single-143941. All three deployments were still manual; live rollout remains pending.

### HoustonV2Mock dev rollout verified (2026-11-23)

User provided [deploy dev job 3316923](https://gitlab.youdo.sg/youdo/mock/houstonv2mock/-/jobs/3316923) from pipeline 143941 at e1d73b4. The job succeeded in 27.2 seconds at 20:45:38 MSK. Helm installed release houstonv2mock in dev-single at revision 1. The pod is Running and Ready with zero restarts and the expected Nexus image tagged devops-884-houstonv2mock-dev-single-143941. GET /experiments returned HTTP 200 through both stand-a and stand-b wildcard ingress hosts. Live fixtures were not modified; distinct fixture selection by Host was verified in the previous local smoke. Fresh Kubernetes listing confirms nine Ready application releases, excluding RabbitMQ and counting chat-content once. No agent-started deployments, tracker writes or background operations.

### Recommendations mock MR edit proposal (2026-11-23)

User asked to prepare the next MR for sysadmins/youdo_recommendations_mock (project 205). Registered checkout is clean on the prior attestation fix branch. Local origin/master and GitLab both point to 74f4115e6e8703775deac45b6f9111dcc417d3de. Proposed branch DevOps-884-recommendations-mock-dev-single is available and has no open MR. The current CI uses a Python Dockerfile and one manual VK Nomad job; latest releases are semver. The v3 templates have no Python build job. The Dockerfile declares EXPOSE 5000, but app.py actually binds PORT with default 80, matching the existing Nomad port_map.

Propose v3 main/Helm/single test through the common deploy-test include, with one small Docker build using the repository Dockerfile, Nexus image handoff and preserved no-attestation setting. Use the already adopted defaults for MR and semver, keep VK test manual and disable the inherited Yandex public test job because the project previously only deployed to VK and the sysadmins group lacks its address. Do not include production jobs. The group supplies Nexus image, kubeconfig and VK token variables. Move staging.nomad to devops/test.hcl with group api_port mapped to 80 and preserve VK ingress. Add one replica with Recreate, PORT 8080, internal ingress and GET / probe in devops/dev.yml. Keep the fixture files writable as today without adding persistent storage. Verify the actual CI matrix, image, Nomad/Helm and reading and writing synthetic fixtures locally. First edit approval pending. No repository or remote changes.

### Recommendations mock CI template and Dockerfile layout preview (2026-11-23)

The user directed use of the shared templates as on the previous services, with a dedicated build job allowed and the local Dockerfile under devops. Current clean checkout and remote master 74f4115 were verified. Prepared a disposable archived preview without editing the checkout. It moves the Dockerfile unchanged to devops/Dockerfile and builds with -f devops/Dockerfile using the repo root as context. The build-api job uses the shared rules, generated image variables, Nexus login and the existing no-attestation setting. v3 main, Helm and single test mode are enabled. The previous VK-only scope is retained. Nomad moves to devops/test.hcl and uses the group api_port mapped to 80. Kubernetes uses PORT 8080, one Recreate replica and the existing writable fixture directory.

GitLab CI Lint passed for semver tag 0.0.16. Merged MR and semver rules select set-variables, build-api and optional manual dev and VK jobs, while master and test-0.0.4 have no jobs. Helm lint/render and offline Nomad render passed. The unchanged recipe built from the new location in local Docker. Disposable app containers returned HTTP 200 for GET / and saved/read a synthetic JSON fixture on both 80 and 8080 under a 128 MiB limit. No deployment or push started. Patch is retained at ~/ai-data/gitlab-workflow/DevOps-884/recommendations-mock/preflight/change.patch and applies to the archived base. Test containers, tagged image and scratch tree were removed. First approval to apply in the repository is pending.

### Recommendations mock v3 CI MR published (2026-11-23)

User approved applying the preflight patch and publishing with `Опубликуй МР`. GitLab master matched the tested 74f4115 base. Applied the preflight diff in DevOps-884-recommendations-mock-dev-single; the staged file patches matched the approved patch after normalizing path order and disabling rename detection. The committed patch matched the staged diff exactly. Pushed 07d6845f68859e2f4b3017fa31d3ab3f1e5dedd5 and verified [Ready MR !15](https://gitlab.youdo.sg/sysadmins/youdo_recommendations_mock/-/merge_requests/15) to master with exact title/body, assignee, no squash and source deletion on merge. The MR has the shared v3 templates, a distinct Python build-api job, moved devops/Dockerfile, dev-single values and a single VK Nomad job. No manual rollout started. Preflight BuildKit build, local fixture write/read on both ports, CI Lint and both platform renders passed. The first MR readback shows pipeline 143945 running. Local checkout clean and no local background operations.

### Recommendations mock dev rollout verified (2026-11-23)

User supplied [deploy dev job 3316946](https://gitlab.youdo.sg/sysadmins/youdo_recommendations_mock/-/jobs/3316946) from pipeline 143945 at 07d6845. It succeeded in 19.3 seconds at 21:19:01 MSK. Helm installed recommendations-mock revision 1 in dev-single. The pod is Running, Ready and has zero restarts with the expected nexus.youdo.com image for pipeline 143945. The internal ingress GET / returned HTTP 200. The live fixture store was left untouched; synthetic write/read passed in the previous local preview. Fresh Kubernetes readback shows ten Ready application releases, excluding RabbitMQ infrastructure. No external mutation or background operation was started by the agent.

### Per-service PostgreSQL for dev-single (2026-11-23)

User selected a per-service PostgreSQL instance next to each application that needs it, following the existing B2B deploy. This supersedes the external or shared database option in the placement discussion for the DevOps-884 rollout. Keep PostgreSQL in the same app release and namespace, with names scoped by the project. textvalidation is the first candidate and already produces separate API and migration images.

Verified the Billing B2B values use database.type pg and the same stock chart. Offline renders on helm-charts master 3254a7f with synthetic values produced separate textvalidation-postgres and mailer-postgres StatefulSets, Services and claim templates. The PostgreSQL hook runs before the pre-migration hook, and migration CON_STR points to the corresponding service DNS. The current hooks recreate PostgreSQL workload resources on upgrade; validate PVC reuse and data retention on the first service before considering that sequence proven. No actual PostgreSQL or application deployment, counter of ready releases change, or repo edit was authorized by this decision.

### Textvalidation dev-single MR edit proposal (2026-11-23)

User requested the next MR after selecting service-local PostgreSQL. Repository youdo/microservices/textvalidation (project 383) has a clean registered checkout and local and remote master agree at 1fa4239704ff4d99e1b5e58a2dbccb3261375036. Proposed new source DevOps-884-textvalidation-dev-single is free locally and remotely. No matching MR. Target master. Current CI v3 already builds api and migrations and runs unit tests. Preserve existing test, production-manual and monitoring behavior.

Propose changing only .gitlab-ci.yml to include v3/.deploy-helm.yml and adding devops/dev.yml. The release uses its own PostgreSQL, PVC and pre-migration with chart-provided connection strings (the API uses ConnectionStrings__Pg). The API uses 8080 and /hc on its private textvalidation dev ingress. VK has no default StorageClass; explicitly select csi-ceph-ssd-ms1, observed Bound for the ai-qa PostgreSQL PVC in the same cluster. A synthetic helm template on chart master 3254a7f verified the StatefulSet, claim class, generated connections, same-tag api/migrations images and readiness. Live migration, health and PVC reuse require a separate deployment after review. First repo-edit approval pending; no repo or cluster changes or background operations.

Textvalidation StorageClass clarification: verified chart master still 3254a7f. The PostgreSQL claim template defaults to ReadWriteOnce and 5Gi and writes storageClassName only if database.storageClassName is present. B2B Jenkins supplies csi-ceph-ssd-ms1 through --set-string on both Helm paths. The GitLab v3 Helm job supplies no storage-class override. The VK cluster has no default StorageClass. Therefore the proposed dev.yml setting reproduces the B2B input for this service. No repository changes.

### Textvalidation dev-single MR published (2026-11-23)

User approved the exact branch, two-file change and publication with `Понял, опубликуй` after comparing with B2B StorageClass handling. Applied .gitlab-ci.yml Helm include and devops/dev.yml on DevOps-884-textvalidation-dev-single from 1fa4239. Values use the service's own chart PostgreSQL, csi-ceph-ssd-ms1, pre-migration, ConnectionStrings__Pg through pgService, Staging and /hc:8080. Disabled tracing in dev-single so the rollout has no dependency on the legacy Jaeger route.

Helm lint and render confirm hook order, PVC class, API/migration image tags and database connections. GitLab CI Lint before/after on tag 1.0.4 shows only optional deploy dev added with all existing jobs and modes preserved. In an isolated Docker network, the same PostgreSQL 16 base image and published API/migrator 1.0.4 (no app or migration source changes since tag) ran pre-migration successfully, created three tables and returned HTTP 200 Healthy from /hc. Network and containers were removed. The test does not prove live PVC reuse or cloud provisioning.

Approved snapshot matched the actual checkout. Staged and committed patches matched the approved patch byte-for-byte. Pushed 5ac334c98a9deb98d16821f963bd8be303d61006 and verified [Ready MR !38](https://gitlab.youdo.sg/youdo/microservices/textvalidation/-/merge_requests/38) to master with exact title/body, assignee and merge defaults. MR [pipeline 143947](https://gitlab.youdo.sg/youdo/microservices/textvalidation/-/pipelines/143947) was running on readback; set-variables succeeded, and the actual list has build-api, build-migrations, unit tests and optional manual dev/VK/Yandex jobs, with no prod, release or monitoring job executed. No manual deployment, tag or tracker action. Branch clean; no local background operations.

### Textvalidation first PostgreSQL-backed rollout verified (2026-11-23)

User provided [deploy dev job 3316957](https://gitlab.youdo.sg/youdo/microservices/textvalidation/-/jobs/3316957) from pipeline 143947 at 5ac334c. It succeeded in 98.1 seconds at 21:38:36 MSK. Helm installed textvalidation revision 1. Kubernetes reports textvalidation-api and textvalidation-postgres 1/1 Ready, without restarts. The csi-ceph-ssd-ms1 PVC postgres-data-textvalidation-postgres-0 is Bound. Pre-migration job textvalidation-mpre succeeded and API/migrations images both use the pipeline 143947 tag from nexus.youdo.com. Internal GET /hc returned HTTP 200 with Healthy and npgsql Healthy. First install of the per-service database pattern is verified. PVC reuse and data retention on repeated deploy remain to verify. Fresh cluster readback has 11 Ready application releases, excluding RabbitMQ. No repeat deploy, merge or tracker write was performed by the agent; no background operations.

### Call service dev-single MR edit proposal (2026-11-23)

User requested preparation of the next MR for youdo/microservices/youdo-call-service, project 539. Its registered checkout is clean on the earlier production work branch. Local origin/master and GitLab agree at 040cf5b1ef2e416f8fc91c84b0af3298d6a181f0. The proposed new branch DevOps-884-call-service-dev-single is available locally and remotely; no matching open MR. Preserve existing v3 web/worker/migrations builds, unit tests and Nomad, monitoring and manual production behavior.

Propose only the Helm include in .gitlab-ci.yml and new devops/dev.yml. Create web and worker on container port 8080 with a private web ingress and /_/heartbeat, worker readiness via TCP. Both get the release-local PostgreSQL via ConnectionStrings__default=pgService. Run the existing Pre and Post migration modes with csi-ceph-ssd-ms1 storage, matching the now verified textvalidation layout. Enable UseMockProvider for the dev release. Only the worker adds the RabbitMQ client in code. The live shared RabbitMQ is Ready and exposes port 5672. Use its existing non-admin rabbitmq-auth key references and compose RabbitMq__Url in the worker env after Kubernetes expands the username/password references. Checked URI compatibility of the two existing fields without recording any credentials. The mock does not invoke the paid provider callback.

A secret-free synthetic render on chart master confirmed separate database/PVC, both hooks, same-tag images and env injection order. After approval check the literal values, CI matrix and ideally a local web/worker/migration smoke. Live dev deploy remains separate. No repository, cluster or GitLab mutation and no local background operations.

### Call service dev-single MR published (2026-11-23)

User approved the scoped edits and publication with `Публикуй`. Created DevOps-884-call-service-dev-single from master 040cf5b. Applied only the Helm include and devops/dev.yml with web/worker, own PostgreSQL/PVC, pre/post migrations, mock provider and shared RabbitMQ app-key refs for the worker. The first local smoke showed ASPNETCORE_URLS did not configure the service-core listener; the final values use YouDo__Core__Port=8080, matching the existing Nomad application's configuration mechanism. Helm lint/render confirmed the correct pod ports and probes, pre/post jobs, storage and env declaration order. CI Lint on release tag 0.0.9 showed only the optional manual deploy dev added and all 19 previous jobs and modes identical.

Local integration in a disposable isolated Docker network used published 0.0.9 web/worker/migrations with PostgreSQL 16 and the same RabbitMQ version as the cluster, 3.8.34. The final smoke proved pre/post migration success, web heartbeat HTTP 200 on 8080, worker TCP on 8080 and a live consumer on youdo.call.send.flashcall. No actual provider call was made. Containers and network removed, and the small sanitized reproducibility script is retained beside the proposal.

Snapshot, staged and committed patches matched. Pushed f9b95c0e84ee990b5daee7bc80dbd83acd85a5bb and verified [Ready !13](https://gitlab.youdo.sg/youdo/microservices/youdo-call-service/-/merge_requests/13) to master, title/body and merge defaults. [Pipeline 143948](https://gitlab.youdo.sg/youdo/microservices/youdo-call-service/-/pipelines/143948) was running, set-variables passed, prepare-nuget running, and the actual job list has web, worker, migration, unit tests and three optional deploy jobs. No production, release or monitoring job in this MR. Deployment was not started. Checkout clean, no local background operations.

### Call service dev rollout verified (2026-11-23)

User provided [deploy dev job 3316966](https://gitlab.youdo.sg/youdo/microservices/youdo-call-service/-/jobs/3316966) from pipeline 143948 at f9b95c0. It succeeded in 92.5 seconds at 21:57:43 MSK. Helm installed youdo-call-service revision 1 in dev-single. Kubernetes reports web, worker and the separate PostgreSQL 16 instance 1/1 Ready with no restarts. Its csi-ceph-ssd-ms1 PVC is Bound. Both pre/post Job objects completed and use the same pipeline-tagged migrations image as the web and worker images. Web ingress /_/heartbeat returned HTTP 200. Worker logs record a bus start against rabbitmq and the broker's read-only queue listing confirms one consumer on youdo.call.send.flashcall.queue. Fresh deployment listing shows 12 Ready releases excluding RabbitMQ infrastructure. No phone call, repeat deploy, cluster mutation or tracker write performed. No background operations.

### Mailer reuse Nomad test SMTP (2026-11-23)

User chose the same SMTP used by existing Nomad test mailer for dev-single. At mailer master e1062c2, the scheduler's test HCL environment supplies Host=mail.youdo.sg and Port=25. This matches the earlier verified VK Nomad runtime. The application reads smtpsettings.json followed by environment variables, and its baked defaults are localhost:1025. Set the scheduler's existing Nomad SMTP overrides (Host, Port and sender as configured) in its dev Helm values. Keep the existing delivery endpoint and behavior; do not substitute a new SMTP service or implicitly change relay configuration. Verify delivery from Kubernetes only during a separately authorized controlled test, because the egress path can differ. No repo or external modifications or background operations.

### Audit of environment and secrets for five dev rollouts (2026-11-23)

User asked whether all Nomad variables and secrets were transferred for today's five deployed services. Compared exact baseline Nomad specs, MR values and live Kubernetes Deployment/ConfigMap/Job keys without exposing values. TaskQualityControl, HoustonV2Mock and recommendations mock had only TZ and RELEASE in their Nomad task env and no service-secret mapping. TZ is present in dev; RELEASE is absent and no tracked application source references it. Added platform-specific ports and Houston's dev-only host regex.

Textvalidation uses chart-generated ConnectionStrings__Pg, CON_STR and M_TAG for its own PostgreSQL. Nomad's Exceptional LogReader MSSQL integration (LOGREADER_CONN_STRING) is absent from Kubernetes overrides. Nomad tracing Host/Rate are omitted and Tracing__Enabled is explicitly false. Baked Exceptional config exists as a scalar, and parity of external logging was not verified. API/PostgreSQL readiness and migration were verified separately.

Call-service uses its own PostgreSQL, generated migration env and live rabbitmq-auth app key refs. It has ASPNETCORE_ENVIRONMENT Staging, YouDo__Core__Port 8080, TZ and UseMockProvider true. The separate Nomad Environment=Staging field, Sentry__Dsn/Environment/Release and Jaeger settings are omitted. No direct use of the separate Environment key was found in tracked C# source; shared package behavior was not verified. Mock mode avoids the live iDigital provider, and its Nomad Token and CallbackUrl are omitted. Baked Token and CallbackUrl are empty. Worker RabbitMQ bus and consumer were verified in VK.

Separately confirmed sysadmins now supplies NEXUS_PUBLIC_HOST. TaskQualityControl's optional Nomad Yandex public test still lacks NOMAD_YANDEX_PUBLIC_TEST_ADDR at project/group scope. The youdo group supplies it for its services. This is independent of the working dev-single rollouts. No repository, CI, Vault or cluster mutation; no background operations.

### Textvalidation and call service dev configuration follow-up plan (2026-11-23)

The user requested a plan to add Exceptional to textvalidation as in the previously deployed services and to add Environment=Staging, Sentry and iDigital to youdo-call-service. Textvalidation MR !38 is open at 5ac334c on DevOps-884-textvalidation-dev-single, target master 1fa4239. Plan to edit only its devops/dev.yml. Reference dev/logreader and map LogreaderConnectionString to the local env name Exceptional. This application expects that raw environment value: both Nomad specs substitute a scalar directly for Exceptional. Geocoder uses the same Vault source with its own env name ConnectionStrings__Exceptional. Verify the current shared LogReader endpoint because it was previously reported incorrect; Vault source repair, if necessary, is a separate proposed operation. Helm should render a VaultStaticSecret and envFrom, and a controlled dev error should reach LogReader after rollout.

Call service MR !13 is merged; GitLab master is 074ce6c4cc4cecbf6708f25536e4be6c0ff3c4a1. Candidate new branch DevOps-884-call-service-dev-config is available. Plan one devops/dev.yml change with Environment and Sentry__Environment Staging, Sentry__Release from the image tag and VSO references for Sentry__Dsn, IDigitalProviderSettings__Token and IDigitalProviderSettings__CallbackUrl. The planned dev path is dev/projects/youdo-call-service with SENTRY_DSN, IDIGITAL_TOKEN and IDIGITAL_CALLBACK_URL. Verify the actual staging source first. Nomad test and production HCL reference the same logical secret/dotnet/youdo-call-service keys; that does not establish that both use the same Vault or that those values are approved for Kubernetes dev. Confirm the test token and callback before provisioning. Keep the mock provider active for rollout checks and use separate explicit authorization for any external provider test or Vault write. Validate rendered env/secret refs, VSO sync and web/worker readiness plus Sentry staging/release metadata after authorized deployment. Plan only; no repository, Vault or GitLab changes or background operations.

### Textvalidation Exceptional prepared, LogReader DNS blocked (2026-11-23)

User selected only item 1 of the two-service proposal with `1 - сделай`. Existing textvalidation !38 is open at 5ac334c and local and remote refs match. Changed only devops/dev.yml on the current branch, adding dev/logreader with LogreaderConnectionString mapped to Exceptional. Helm lint/render verified the VaultStaticSecret, generated Secret name and API envFrom, with no Exceptional value in ConfigMap. Existing PostgreSQL and pre-migration are unchanged.

The same dev/logreader VaultStaticSecret used by geocoder is Synced/Healthy. Read only the SQL endpoint from that rendered Secret without persisting any secret values: sql.dev.youdo.local:14308. Both textvalidation and geocoder pods fail to resolve that hostname while the textvalidation-postgres service resolves. Workstation DNS returned NXDOMAIN too. Logs cannot be tested end to end until a reachable LogReader endpoint is available. No Vault, DNS or deployment updates. Diff, body, checks and snapshot are in ~/ai-data/gitlab-workflow/DevOps-884/textvalidation/exceptional/. Publication pending. No call-service work or local background operations.

### Textvalidation Exceptional change pushed (2026-11-23)

User deferred MSSQL setup and authorized publication with `mssql поднимем позже, опубликуй изменения`. The bound snapshot and both remote refs matched. Only devops/dev.yml was staged, and staged and committed patches exactly matched the five-line Exceptional diff. Pushed fec296b37a67cc8d0849ceefd6b17a51ddc2f416 and verified [Ready MR !38](https://gitlab.youdo.sg/youdo/microservices/textvalidation/-/merge_requests/38) at that SHA. [Pipeline 143958](https://gitlab.youdo.sg/youdo/microservices/textvalidation/-/pipelines/143958) was running on readback. Live logging verification is deferred until MSSQL is available. No deploy, Vault/DNS change, MR description write or call-service change. Checkout clean; no local background operations.

### Call service staging integrations published (2026-11-23)

User explicitly specified the VK test Vault source, waived web/worker/Sentry runtime checks, and authorized publishing the new MR. Fetched confirmed master 074ce6c and used DevOps-884-call-service-dev-config. The one-file diff adds Environment=Staging, Sentry__Environment=Staging, Sentry__Release from image.tag, and three mappings from dev/projects/youdo-call-service. UseMockProvider remains true.

Authenticated VK test Vault read of secret/dotnet/youdo-call-service confirmed SENTRY_DSN, IDIGITAL_TOKEN and IDIGITAL_CALLBACK_URL. Initial and immediate pre-write reads both found secret/dev/projects/youdo-call-service absent. Created it with only these three fields; readback matched in memory. No credential values were printed or persisted, and no source record was changed.

Staged and committed patches matched the reviewed diff. Pushed ec15233c13a1ec9155e1122c45838933da70e7b1 and verified [Ready MR !14](https://gitlab.youdo.sg/youdo/microservices/youdo-call-service/-/merge_requests/14) to master. [Pipeline 143959](https://gitlab.youdo.sg/youdo/microservices/youdo-call-service/-/pipelines/143959) was running on readback. No runtime checks, calls, deployment or merge were initiated. Checkout clean; no local background operations.

Follow-up MR readback: textvalidation !38 and call-service configuration !14 are both merged and their last pipelines succeeded. The next not-yet-deployed application candidate is mailer using service-local PostgreSQL, shared RabbitMQ, Pechkin and the existing Nomad test SMTP. No operation was started.

### Mailer variables and secret inventory (2026-11-23)

User asked what must be prepared for mailer. Audited the current Nomad test templates, application configuration binders, packaged scheduler settings, existing VK dev Vault key names and inherited GitLab variables without exposing values. API, scheduler and dispatcher use Database for the connection string; use the stock chart pgService for the per-release PostgreSQL and generated CON_STR/M_TAG=Pre for the migration. Preserve staging Environment and ASPNETCORE_ENVIRONMENT where applicable, TZ and appropriate dev listener settings. Scheduler uses Host, Port, MailFrom, Pechkin__BaseUrl and MassMailing__BaseUrl. Use the selected existing SMTP mail.youdo.sg:25 and the same sender. No SMTP AUTH used by that client. Dispatcher reads rabbit__url; reuse rabbitmq-auth app refs as with call-service. Map Exceptional from dev/logreader/LogreaderConnectionString for all three as in Nomad/textvalidation; live delivery remains deferred with MSSQL. Tracing host/rate/enabled are nonsecret Nomad overrides and need the dev tracing route decision if parity is required.

There is no dev/projects/mailer entry. No new service-specific Vault record is required solely to match the current Nomad behavior. Scheduler packages emlsettings.json into its image with two distinct, nonempty AuthTicket and AuthTicketProd settings. Staging uses AuthTicket as an ASPXAUTH cookie against the mass-mailing service; production selects AuthTicketProd. Moving the staging ticket out of the image would require the dev-scoped MassMailing__AuthTicket override and a separately reviewed packaging change to eliminate baked values. No token external use, writes or deployment started. GitLab Nexus, kubeconfig and VK/Yandex Nomad variables inherit from youdo with scope *, and no relevant project/mail subgroup overrides. No local background operations.

### Mailer dev-single MR edit proposal (2026-11-23)

User requested preparation of mailer MR. Repo youdo/mail/mailer (project 93), registered checkout clean at its older local master. Local origin/master matches GitLab e1062c2212bda8c0d5e3f08cbe58c40e0c1b76fd. Proposed new branch DevOps-884-mailer-dev-single is absent locally and remotely and has no open MR. Target master. Propose changing only the standard Helm include in .gitlab-ci.yml and adding devops/dev.yml.

Reuse the four existing pipeline images. Retain the current Nomad 1 API, 10 scheduler and 10 dispatcher replica sizing and 256 MiB application memory request. API listens 8080 with /hc; background scheduler/dispatcher do not start an HTTP host, so no new network probes. Deploy separate mailer-postgres and csi-ceph-ssd-ms1 PVC, with pre migration. Component env: common Environment/ASPNETCORE_ENVIRONMENT=Staging, Database via pgService, TZ, Exceptional from dev/logreader with actual delivery deferred. SMTP host, port and sender match Nomad. Scheduler uses the existing MassMailing URL and packaged staging auth ticket, and Pechkin through the confirmed dev-single pechkin-web:80 service. Dispatcher reuses rabbitmq-auth non-admin fields for rabbit__url on the existing broker. Nomad Tracing__Host depends on an allocation env variable, and the VK cluster has no Jaeger Service; propose Tracing__Enabled=false for this dev release. No new Vault record proposed.

A disposable helm template verified the intended 1/10/10 deployments, 8080 API health, worker env/refs, pre-migration image and per-service PostgreSQL PVC. Live delivery and real cluster effects are outside this MR approval. First repo-edit approval pending. No repo, Vault, cluster or GitLab changes, and no background operation.

### Mailer dev-single MR publication proposal (2026-11-23)

User confirmed branch/scope and 1/10/10 sizing with `Да`. Created DevOps-884-mailer-dev-single from e1062c2. The diff adds only the standard Helm include and devops/dev.yml. Values preserve scheduler SMTP, sender and MassMailing settings from Nomad, use the verified in-namespace Pechkin service and put shared broker credentials in dispatcher Secret refs. Common variables configure Staging, own PostgreSQL, pre migration and Exceptional from dev/logreader. Tracing is disabled for dev as approved. There are no new literal credentials or Vault writes.

Helm lint/render verified exact 1/10/10 deployments and memory requests, port and /hc of the API, secret refs, csi-ceph-ssd-ms1 PVC, SMTP settings and pre-migration. GitLab lint at tag 8.1.10 preserved all 18 baseline jobs and modes and added only the manual dev deploy. Local integration ran one of each published 8.1.10 app image (source unchanged since tag) in an internal Docker network. PostgreSQL 16 and migration passed, API /hc returned HTTP 200, dispatcher connected and registered a RabbitMQ consumer, and scheduler stayed running. No message was queued and no SMTP, Pechkin or MassMailing request was sent. LogReader and cluster replica scheduling are not verified. Containers/network removed.

Propose Ready MR DevOps-884 deploy mailer to dev-single to master, commit deploy mailer to dev-single. The exact patch, body, checks and bound snapshot are in ~/ai-data/gitlab-workflow/DevOps-884/mailer/. Creating the MR triggers existing builds/tests and four pipeline-tagged Nexus images. Deployment remains manual. Publication approval pending. No commit, push, MR, live deployment, mail or background operations.

### Mailer dev-single MR published (2026-11-23)

User approved the exact publication with `Да`. The bound snapshot, remote master and absent source branch matched. The index held only the two intended file changes and both the staged and committed patches matched the reviewed diff byte-for-byte. Pushed 0f0d6d7322af2540b2dffdbe088bfbf88a03663f and created and verified [Ready MR !56](https://gitlab.youdo.sg/youdo/mail/mailer/-/merge_requests/56) to master, exact body/title and merge metadata. [Pipeline 143963](https://gitlab.youdo.sg/youdo/mail/mailer/-/pipelines/143963) was running on readback. The actual job list contains the four build jobs, unit tests and optional manual dev/VK/Yandex jobs, without prod/release jobs. No rollout, mail delivery, Vault or tracker write initiated. Checkout clean and no local background operations.

### Mailer dev rollout verified (2026-11-23)

User provided [deploy dev job 3317120](https://gitlab.youdo.sg/youdo/mail/mailer/-/jobs/3317120) from pipeline 143963 at 0f0d6d7. It succeeded in 96.8 seconds at 23:24:53 MSK. Helm installed mailer revision 1 in dev-single. All 1 API, 10 scheduler, 10 dispatcher pods and the dedicated PostgreSQL pod are Ready with zero restarts. The csi-ceph-ssd-ms1 claim is Bound and mailer-mpre succeeded. All application components use the expected pipeline image tag. Internal /hc answered HTTP 200 Healthy. Shared RabbitMQ queue youdo.notify.email.sender has ten consumers, matching dispatcher replicas. Cluster readback confirms 13 of 17 Ready application releases. No SMTP send, LogReader delivery check, pipeline mutation or tracker update made. No background work.

### DebuggingEvents parallel Nomad and dev-single placement (2026-11-23)

User asked whether both installs can run concurrently. Verified master 642d8dfa matches GitLab. Nomad API addresses its allocation-local Elasticsearch, the job config uses discovery.type single-node, and the API writes analyticsevents-{0} daily indices. API GET/write/delete and the Quartz expired-index cleanup operate on the configured Elasticsearch endpoint. Cleanup lists indices and uses the configured index-name template in an unanchored regexp. A common Elasticsearch with matching index names can mix events and delete shared data, and a prefixed name that still contains the Nomad pattern can match the cleanup expression.

Parallel operation is expected to be isolated when dev-single gets its own single-node Elasticsearch and PVC, a separate internal API host, and app Elasticsearch__Host set to the Kubernetes Service. Consumers stay on their configured endpoint until an explicitly coordinated switch; histories remain separate. This is a source-based assessment, not a live parallel-deploy test. No edits or background operations.

### Elasticsearch database type in microservice plan (2026-11-23)

User requested database.type=es analogous to database.type=pg. Plan a separate chart MR from helm-charts master 3254a7f, then a DebuggingEvents MR. Preserve the currently unstaged command/args and config-file draft in the existing checkout. Use exactly-gated new templates for one single-node Elasticsearch StatefulSet, a governing internal Service on 9200 and an RWO claim template with database.storageClassName and database.size. These are ordinary release-managed resources rather than pre-upgrade hooks; keep stable names and reuse the data claim on app upgrades. Configure csi-ceph-ssd-ms1 explicitly in VK. Normal StatefulSet upgrades do not support changes to claim template size/class; document how to handle storage changes separately if needed.

Use the existing microservice.projectName naming contract with a helper for the ES URL called via the chart's existing env tpl path. Jenkins can set a suffixed project name. DebuggingEvents uses a separate dev ingress and its own ES; source confirms /hc already verifies ES, so no new generic app init dependency or CI logic is needed. ES readiness should reflect yellow/green for a single node. Keep ES available through a cluster-only Service and restrict traffic to app pods of the same release if using the existing Nomad unauthenticated ES mode. Calico is present; verify allowed/denied connection behavior during the authorized pilot. Omit Nomad wildcard CORS and memory-lock requirements; choose node.store.allow_mmap=false for dev to avoid node-level sysctl work. Verify user/group permissions of the actual ES image on the Cinder volume and preserve memory headroom. Upstream docker.elastic.co/elasticsearch/elasticsearch:7.17.14 manifest was verified; the checked base-images path currently has no such manifest. No image mirroring authorized in this plan.

Independent read-only reviewer confirmed design ordering, /hc behavior, selectors and PVC lifecycle implications. Compare rendered pre/post chart for existing GitLab apps with and without PG and Jenkins B2B overrides. Validate the actual manual deploy job, Bound PVC, ES health, API /hc, unique test event write/read and data retention on ES pod replacement and repeated app deploy. Confirm Nomad indexes stay isolated. Chart master must support es before the app manual deploy because CI clones chart master. No repo edits, deployment or long-running work.

### Elasticsearch chart MR preflight prepared (2026-11-23)

The user asked to prepare the chart MR. The registered helm-charts checkout remains on DevOps-884-microservice-command-args with its three unrelated local files. Its original bound snapshot still matches. GitLab master and local origin/master are 3254a7f, and DevOps-884-microservice-elasticsearch is available. Prepared the exact planned ES diff in a disposable archive rooted at master; no task branch or worktree was created. Keep the ES MR separate from the existing draft. To materialize the branch while preserving the active draft, an explicit separate-worktree decision is needed.

The preflight adds one gated Elasticsearch template (StatefulSet, headless Service, NetworkPolicy), chart defaults and naming/URL helpers, and documents the service values contract. ES 7.17.14 uses a release-specific RWO PVC, 3Gi memory and 1g heap, UID 1000, bootstrap memory lock and mmap disabled, app-release access on 9200 and readiness yellow or green. No PG templates or shared deployment scripts changed.

Verified Helm lint for both charts and explicit ES settings. Existing PostgreSQL StorageClass and migration naming regressions passed. Default, recommendations mock, textvalidation and Billing with representative Jenkins overrides render byte-identically against base. ES checks verified suffix naming and URL in both env paths, policy selector, storage class explicit/empty/omitted semantics and identical ES resources across an API-only image tag change. Local Docker exercised the exact rendered ES env and UID: ready green/yellow, HTTP 408 on deliberately red cluster, and a synthetic document survived container replacement with its own named volume. No VK CSI or Calico enforcement test yet. Scratch archive, container and volume removed. Retained only the apply-checked patch, candidate body and preflight checks under ~/ai-data/gitlab-workflow/DevOps-884/helm-charts-elasticsearch/. No external mutation or background operation.

### Elasticsearch chart MR worktree prepared (2026-11-23)

User explicitly approved the separate worktree and branch with `Да`. Verified remote master 3254a7f and absent source branch/MR, and created ~/git/helm-charts-elasticsearch at DevOps-884-microservice-elasticsearch from origin/master. Applied the preflight patch and compared the actual worktree patch byte-for-byte per file. The original command/args and config-file worktree still matches its original snapshot.

Ran all validate:helm script commands plus explicit ES lint with the pinned CI Helm 3.12.0. Both charts linted and migration name and PostgreSQL StorageClass checks passed; fixture renders succeeded. Previous preflight established byte-identical current PG and no-DB manifests and local ES health/data behavior. The exact diff, Ready title/body, commit subject and bound snapshot are in ~/ai-data/gitlab-workflow/DevOps-884/helm-charts-elasticsearch/. GitLab MR creation triggers only validate:helm. No deploy is triggered, and the DebuggingEvents app MR follows the separately authorized chart merge. No commit, push, remote MR or background operation; publication confirmation pending.

### Elasticsearch chart MR published (2026-11-24)

User approved publication with `Да`. The worktree snapshot, remote master 3254a7f and absent remote task branch matched. Staged exactly five approved paths and verified its patch matched the reviewed one per file; the committed patch matched the staged bytes. Pushed 95edd39e0f9a927779f97683c0c37f1191422df7 and created and verified [Ready MR !6](https://gitlab.youdo.sg/sysadmins/helm-charts/-/merge_requests/6) to master with the exact approved title and description. The actual [pipeline 143964](https://gitlab.youdo.sg/sysadmins/helm-charts/-/pipelines/143964) and [validate:helm 3317123](https://gitlab.youdo.sg/sysadmins/helm-charts/-/jobs/3317123) succeeded. No merge or deployment. The ES checkout is clean; the original command/args checkout retains its own draft and snapshot. Live CSI, NetworkPolicy and DebuggingEvents rollout are pending after separately authorized chart merge. All local commands and the read-only reviewer finished.

### DebuggingEvents dev-single MR preflight prepared (2026-11-24)

User reported merging chart !6 and requested the application MR. GitLab confirmed merge and helm-charts master 3949209. Fetched the exact merge object, leaving the original chart draft's origin/master ref and bound snapshot intact. DebuggingEvents repository project 407 has a clean registered checkout; master and GitLab match 642d8dfa, new DevOps-884-debuggingevents-dev-single available, no existing matching MR.

Prepared a two-file preview in a temporary archive without editing the repo. Standard Helm include plus devops/dev.yml uses database.type es, csi-ceph-ssd-ms1, private ingress and /hc on 8080. Retains Nomad Staging env/timezone, same analyticsevents-{0} index template and seven-day Quartz retention at 01:00 (the dev ES has isolated data). Map Exceptional from shared dev/logreader in the same format as textvalidation; prior MSSQL decision defers end-to-end logging. No new secret entries.

GitLab CI Lint on 1.0.85 preserved seven original jobs and job modes, adding only manual deploy dev. Helm lint/render against merged chart verified the independent Elasticsearch, PVC, exact service name and network selector, image, health and Exceptional ref. A local isolated Docker smoke used 1.0.85 API and exact rendered ES env: /hc HTTP 200 and a synthetic event could be written and read through the API. Removed containers, network and scratch. VK CSI and NetworkPolicy still need approved live rollout. Apply-checked patch and candidate body retained under ~/ai-data/gitlab-workflow/DevOps-884/debuggingevents/preflight/. First repo approval pending; no branch, push, MR or deployment started. No background operations.

### DebuggingEvents dev-single MR publication proposal (2026-11-24)

User approved the exact branch and preview scope with `Да`. Confirmed DebuggingEvents master 642d8dfa and chart master 3949209. Created DevOps-884-debuggingevents-dev-single in the clean registered checkout and applied the preflight patch. Per-file working diff exactly matches the verified preview bytes; the index is empty. Repeated lint and render against the actual merged chart. The preflight CI comparison and local /hc/event write/read evidence apply to these exact files.

Propose Ready MR DevOps-884 deploy DebuggingEvents to dev-single, source DevOps-884-debuggingevents-dev-single to master, commit deploy debuggingevents to dev-single. Diff, exact body, checks and bound snapshot are retained in ~/ai-data/gitlab-workflow/DevOps-884/debuggingevents/preflight/. Opening the MR starts the standard API build, unit and integration jobs, and pipeline-specific Nexus image publication. The new dev deploy is manual. Confirm live ES PVC binding and retention, Calico isolation and event path after separately authorized rollout. LogReader verification remains deferred with MSSQL. Publication approval pending; no stage, commit, push, MR or background operation.

### DebuggingEvents dev-single MR published (2026-11-24)

User approved publication with `Да`. The bound snapshot and remote master at 642d8dfa matched. Staged only the Helm include and devops/dev.yml and verified the patch matched the preflight per file; the commit diff matched the staged bytes. Pushed 65a1300898b3ad75cc84c449ece63e15f25a668c and verified [Ready MR !9](https://gitlab.youdo.sg/youdo/microservices/DebuggingEvents/-/merge_requests/9) to master with exact title/body and expected metadata. [Pipeline 143966](https://gitlab.youdo.sg/youdo/microservices/DebuggingEvents/-/pipelines/143966) was running. Actual jobs include build-api, unit/integration tests and optional manual dev/VK/Yandex deploys. No rollout or tracker mutation. Live PVC, NetworkPolicy, ES health and event verification remain pending. Checkout clean and no local background operations.

### DebuggingEvents dev and Elasticsearch rollout verified (2026-11-24)

User provided [deploy dev job 3317130](https://gitlab.youdo.sg/youdo/microservices/DebuggingEvents/-/jobs/3317130) from pipeline 143966 at 65a1300. It succeeded in 91.7 seconds at 00:40:17 MSK. Helm installed debuggingevents revision 1 in dev-single. API and Elasticsearch 7.17.14 StatefulSet are both 1/1 Ready without restarts. The CSI claim elasticsearch-data-debuggingevents-elasticsearch-0 is Bound with csi-ceph-ssd-ms1. The API is on the expected Nexus pipeline image. Internal GET /hc returned HTTP 200 with Elasticsearch Healthy; a read-only request from the API pod to the ES Service reported green and one node. An unrelated geocoder pod resolved the ES Service but TCP access timed out, consistent with the release-scoped NetworkPolicy. No live event was written, no pod or release was restarted, and no tracker change was made. The event write/read was previously verified in the isolated local test. Fresh Kubernetes readback has 14 Ready application releases. No background work.

### YouTrack follow-up service comments drafted (2026-11-24)

User requested comments as in the previous round. Interpreted the current session across midnight as the seven deployments on November 23–24 since the already published service comments. Verified the DevOps-884 issue and its eight comments with no matches for the seven new repos. Reused the approved repository heading and linked MR bullet format. Prepared seven separate concise Russian drafts, eight MR links in total because call-service has two MRs. GitLab readback confirmed all eight target links and successful head pipelines; DebuggingEvents !9 is still open and the others are merged. Drafts describe code/config changes and avoid asserting waived or deferred runtime checks. The exact text is retained at ~/ai-data/devops-884/service-mr-comments-2026-11-24.json. No YouTrack writes, deployment or background operations. Exact draft approval is pending for any publication.

### YouTrack follow-up service comments and progress published (2026-11-24)

User approved the previously shown exact drafts and instructed striking their services in the description with `Опубликуй и зачеркни их в списке в описании задачи.` Verified DevOps-884/id71-138332, each of the seven exact numbered entries and no comment duplicates. Posted the seven separate approved comments with IDs 74-125754 through 74-125760 and eight MR links. Readback verified all seven IDs and exact bodies. Then updated only the seven requested list labels in the issue description and verified the resulting description byte-for-byte. The title and dedicated Merge Request field match the pre-write readback. The task now has fourteen struck service entries. The receipt is ~/ai-data/devops-884/service-mr-comments-2026-11-24-receipt.json. No other tracker changes or background operations.

### YouTrack Merge Request field completed (2026-11-24)

User explicitly requested adding all MRs to the shown Merge Request field. Global GitLab search returned 21 MRs titled for DevOps-884 and matched the task evidence. Added the ten absent URLs after the eleven existing lines: eight app MRs, GitLab CI templates !97 and helm-charts !6. Updated only field 222-47 in issue DevOps-884. Independent readback confirmed exact text and 21 unique links in order, plus matching description, title and comment texts. Sanitized receipt is ~/ai-data/devops-884/merge-request-field-2026-11-24-receipt.json. No background work.

### YouTrack CI and Helm comment follow-up drafted (2026-11-24)

User requested updating the current CI template comment and adding a Helm chart comment. Read DevOps-884 and its 15 comments. Existing CI template comment 74-125683 contains !93–!96 and there is no matching Helm chart comment or !97/!6 link in comments. GitLab confirmed template !97 and chart !6 merged. Exact draft retains the four old lines and appends !97. The second comment contains only the helm-charts !6 change. Introductory headers and clickable MR link format match earlier approved comments. Exact before/after and new drafts are saved at ~/ai-data/devops-884/infra-comments-2026-11-24.json. Waiting for exact text approval before writing; no YouTrack changes or background operations.

### YouTrack CI and Helm comment follow-up published (2026-11-24)

User approved writing the shown exact drafts with `Сделай`. Confirmed DevOps-884/id71-138332 and unchanged original CI comment. Updated only existing comment 74-125683 by appending template MR !97, preserving its !93–!96 bullets. Created separate helm-charts !6 comment 74-125761. Independent direct reads matched both approved texts exactly. The issue description, dedicated Merge Request field and all other comments match the pre-write reads. Sanitized receipt at ~/ai-data/devops-884/infra-comments-2026-11-24-receipt.json. No background operations.

### Daily-compilations next service and change scope (2026-11-24)

User asked for the next remaining service and scope. daily-compilations is the smallest Data candidate. Confirmed app master b1901e5 and chart master 3949209. Its Docker image defaults to python -m daily_compilations, but the Nomad app runs gunicorn --bind 0.0.0.0:5000 --threads 4 --access-logfile - daily_compilations.app:app and supplies a config.yaml. The app loads YAML via basis/vyper, constructs its PostgreSQL connection from postgres.* settings, exposes /health and creates its schema on startup. Plan an isolated chart PostgreSQL/PVC as for the other services, a secret-backed YAML file with the dev DB settings and a synthetic subscription check. Start with an empty dev database unless migration of old test subscriptions is requested.

First bring the existing command/args and file-mount chart draft onto the current master after ES and publish it separately. Then add app dev values and optional Helm deploy with the same pipeline-built image. The Data CI currently publishes one bare image at CI_REGISTRY_IMAGE with ref/release tag conventions, so bridge the exact dev image rather than assuming /api or Nexus naming. VK dev-single registry secret supports both registry.youdo.sg and nexus.youdo.com (presence checked without reading out credentials). Keep existing release/Nomad paths intact. Test /health, read/write a synthetic subscription and retain it after a redeploy in the separately authorized pilot. No changes or background operations.

### Daily-compilations VK test Consul and Vault audit (2026-11-24)

User asked to check the other parameters/secrets in VK test. Authenticated GET confirms the live Nomad job daily-compilations is running with one API and one PostgreSQL allocation, and both Consul health registrations pass. The live API task has one YAML template and no explicit env vars; the DB task only has POSTGRES_HOST_AUTH_METHOD in its Env. Neither has a Vault block or template Vault references.

The live template reads Consul catalog service daily-compilations-postgres for PostgreSQL host and port. Its only two Consul KV reads are ds/daily-compilations/debug and ds/daily-compilations/sentry/sample_rate; both return HTTP 404. Repository keyOrDefault fallbacks are false and 0. Staging YAML contains literal PostgreSQL user/password/database and a populated Sentry DSN; values were not copied, displayed or persisted. The other settings include environment staging, disable_json_logs true, version from NOMAD_META_version and Jaeger reporting_host from NOMAD_IP_http. VK test Vault direct reads of candidate secret/dev/projects/daily-compilations and secret/ds/daily-compilations returned 404.

For dev-single derive PostgreSQL config from the new release-local Postgres and keep credential-bearing YAML in a scoped mounted Secret. Preserve safe flags/defaults and derive version from the deployed image rather than Nomad metadata. The current Sentry DSN has a source in the VK Nomad configuration, and the required dev Vault layout and Jaeger endpoint should be decided with the app values. No data or infrastructure changes, no background operations.

### Daily-compilations Vault and deploy:dev preflight (2026-11-24)

User authorized the dev Vault write and requested an MR with deploy:dev triggered like the current deployment jobs. Verified master b1901e5 and free new branch DevOps-884-daily-compilations-dev-single. Both existing Nomad deploy jobs run automatically on tags. In the tested preview, deploy:dev inherits the standard Helm job, runs automatically only on a tag, uses needs release with no artifacts and passes CI_REGISTRY_IMAGE:CI_COMMIT_TAG. It is declared in a final dev stage so the prior Nomad stage ordering is not gated by it. CI Lint before/after on 0.5.15 adds only deploy:dev and preserves modes; master is identical. The stock space-named deploy dev job is disabled in this project.

Checked Basis/Vyper in the actual VK release image 0.5.15: loads /local/config.yaml and environment overrides for postgres user/password/host/database, Sentry DSN and version. Created the authorized secret/dev/projects/daily-compilations in VK test (absent on pre-write read) with POSTGRES_USER and POSTGRES_PASSWORD from merged chart's PG defaults, and SENTRY_DSN proven to match the live Nomad template and staging source. Verified all three in memory after write; no values printed or persisted. No unrelated Vault key changed.

The prepared dev.yml mounts a ConfigMap YAML with ordinary staging/logging/sampling settings, injects vault-backed credentials/DSN through env, derives version from release tag, and uses its own PostgreSQL and csi-ceph-ssd-ms1 PVC. Gunicorn matches Nomad on port 5000; Jaeger sampler is zero pending a dev agent route. Helm lint and semantic render used merged chart 3949209 plus the existing local command/args and file-mount templates. An isolated smoke with real 0.5.15 image and PostgreSQL 16 returned HTTP 200 and saved/read a synthetic subscription. No cluster writes or external test traffic. Removed containers/network/scratch. Exact two-file preview and checks at ~/ai-data/gitlab-workflow/DevOps-884/daily-compilations/preflight/. Registered checkout remains clean; apply/publish gates pending. Merge chart runtime support before deploying any tag with this app MR. No background operations.

### Runtime config chart MR refreshed for current master (2026-11-24)

User requested preparing the chart MR before the daily-compilations tag. Original bound snapshot matched the existing DevOps-884-microservice-command-args checkout. It remains on the originally approved base 3254a7f with only its three intended edits; no source branch on GitLab. Used a disposable archive of remote master 3949209, which has ES support. The two reviewed patches apply cleanly to the current target and reproduce the exact local worktree on the original source base. Three-way README merge equals the projected merge result.

Reused the original render comparison on the refreshed target. ai-qa GitLab and four Jenkins Billing/youdo.business routing cases were byte-identical before/after each commit. DebuggingEvents ES renders were also byte-identical after each step. Existing fixture verified command/args, ConfigMap generation, existing ConfigMap and Secret volume references, checksum isolation and PostgreSQL wait. Rendered the actual daily-compilations values to confirm the exact registry image, Gunicorn argv, /local/config.yaml mount, Vault env refs and per-service PG/PVC. Ran full validate:helm equivalent with pinned Helm 3.12.0 successfully.

Ready MR proposal is refreshed in publication-2026-11-24.json and snapshot-2026-11-24.json under the existing helm-charts artifact directory. Original approved source branch/subjects and body retained. Two commits in order: support microservice container command and args; support microservice config file mounts. Opening an MR triggers only validate:helm. No rebase or changes to the existing checkout, no staging/commit/push/MR/deployment, and no background operations. Publication approval pending. Chart merge precedes any tag with the Daily service CI change.

### Runtime config chart MR published (2026-11-24)

User approved the refreshed publication with `Да`. The bound worktree snapshot, empty index, remote master 3949209 and absent source branch matched. Staged the first reviewed patch alone and committed 1fe12b931f6131f1608936568ccb6ff2c06f0a4c. The second reviewed patch was a plain unified diff, so verified all three staged result files byte-for-byte against an independent application of that patch to an archive of the first commit. Committed 67bb211ad43d93d5770e77b04e31487d55287ffd. Each committed patch matched its staged bytes.

Pushed the existing DevOps-884-microservice-command-args branch and verified [Ready MR !7](https://gitlab.youdo.sg/sysadmins/helm-charts/-/merge_requests/7) to master with the exact title/body and both approved commits, no conflicts. [Pipeline 143970](https://gitlab.youdo.sg/sysadmins/helm-charts/-/pipelines/143970) and [validate:helm job 3317162](https://gitlab.youdo.sg/sysadmins/helm-charts/-/jobs/3317162) passed. No merge, deployment or tracker change. Checkout clean and no background operations. Chart merge is still required before release tags use the Daily values.

### Daily-compilations MR publication proposal (2026-11-24)

User reported merging the chart and instructed preparing the previously reviewed app MR. GitLab confirmed chart !7 merged at current master f5a24ad and app master b1901e5 with empty source branch/MR. Created the agreed DevOps-884-daily-compilations-dev-single and applied the exact two-file preflight patch. Working diff matches approved preview byte-for-byte by file. Helm lint/render against the actual merged chart confirms Gunicorn, /local config, Vault env refs and private PostgreSQL. CI Lint on master, existing branch develop and 0.5.15 confirms normal branch build/lint without deploy, and only automatic deploy:dev added after release on tags. Tested local DB/app smoke from the exact preflight remains applicable.

Propose Ready MR DevOps-884 deploy daily-compilations to dev-single to master, commit deploy daily compilations to dev-single. Actual checkout snapshot, exact diff and body retained at ~/ai-data/gitlab-workflow/DevOps-884/daily-compilations/preflight/. Publication push triggers the existing branch build, which publishes a branch image and updates registry.youdo.sg/data/daily-compilations:latest. No release or deploy jobs run on the branch. A separately authorized tag runs existing release and Nomad deployment jobs plus deploy:dev. No staged files, commit, push, MR or background operations. Publication approval pending.

### Daily-compilations dev-single MR published (2026-11-24)

User approved the exact publication and legacy build side effect on :latest with `Да`. Snapshot, empty index, app master b1901e5 and absent remote source branch matched. The two staged file patches match the approved preflight by file; the committed patch matches the staged bytes. Pushed b172617211e3ef2fb1275df419e0b8dda609a4ec and created and verified [Ready MR !10](https://gitlab.youdo.sg/data/daily-compilations/-/merge_requests/10) to master, exact title/body and merge metadata. Actual [pipeline 143972](https://gitlab.youdo.sg/data/daily-compilations/-/pipelines/143972) is a normal push pipeline and was running build with lint:nomad queued. No release or deploy jobs were created. Image publication and latest update are pending build completion. No merge, tag, Nomad or Kubernetes start. Checkout clean; no local background operations.

### Daily-compilations first tag deploy blocked by kubeconfig (2026-11-24)

User provided [deploy:dev job 3317172](https://gitlab.youdo.sg/data/daily-compilations/-/jobs/3317172) from tag 0.5.16, pipeline 143974 at eb41211. It failed after 6.5 seconds with Kubernetes cluster unreachable, localhost:8080. The shared job populates ~/.kube/config from KUBECONFIG_DEV. Related GitLab variable metadata reads found neither KUBECONFIG_DEV nor KUBECONFIG at the project or owning data group; youdo defines KUBECONFIG_DEV, which does not inherit into data. No daily-compilations resource exists in dev-single. Release and Nomad staging jobs succeeded; production was running at the separate readback. Tag is protected. Add a valid VK test kubeconfig env_var to the project for environment dev, then retry only deploy:dev against the existing release image, subject to an explicit configuration and retry authorization. No variables, jobs or cluster resources changed. No local background operations.

### Daily-compilations first Data rollout verified (2026-11-24)

User provided [deploy:dev job 3317173](https://gitlab.youdo.sg/data/daily-compilations/-/jobs/3317173) from tag 0.5.16 pipeline 143974 at eb41211. The retry succeeded in 87.5 seconds at 01:50:11 MSK and installed Helm revision 1. GitLab metadata now confirms the data group has nonempty KUBECONFIG_DEV as env_var at scope *; no project-level override. Read-only Kubernetes verification shows API 0.5.16 and own PostgreSQL 16 Ready without restarts, PVC Bound via csi-ceph-ssd-ms1 and the VaultStaticSecret SecretSynced/Healthy/Ready. Internal GET /health HTTP 200. A read-only transaction confirmed the expected public user table exists; no test subscription was written. Fresh dev-single count is 15 Ready application releases. Production is a separate job from the user's tag pipeline; no retries or deployment actions started by the agent. No local background work.

### Subcategory predictor dev-single rollout plan (2026-11-24)

User chose subcategory-predictor and asked for a plan. Master 11909b4 matches GitLab and release 1.0.8. The live VK Nomad job has one running API allocation with two native Nomad artifacts, no explicit task lifecycle hook, and 5000 MB configured RAM. It uses local models from object storage: dated 2018-12-28 models.tar.gz and JamSpell ru_small.bin. HEAD showed 3,280,219,475 and 81,159,179 bytes without auth, respectively. Read-only Nomad allocation file metadata for /local and the three model subdirectories sums to 3,722,463,072 bytes. Historical artifact-to-task-start span was 113 seconds; measure full K8s cold-start time before selecting timeout. Reserve about 10Gi disk for archive + unpacked tree and scratch, with disk emptyDir and an init-container ephemeral-storage request. Verify pinned artifact SHA-256, expected model layout/ru_small.bin, clear partial files on retry and remove the archive after expansion. Mount model volume read-only into API.

Chart MR first: existing mount and command support at f5a24ad, add only optional component initContainers, preserve the generated wait-for-postgres first and a single list key. Render regression cases for none/empty, PG-only, custom-only and mixed order plus existing GitLab/Jenkins callers. App MR next: pin existing image 1.0.8-compatible Data build output without /api suffix, explicit subcategory_predictor command and --config_path /local/config.yml, mount the ConfigMap's individual file so it does not cover /local model files, set /health on 5000, one replica and RAM comparable to the Nomad 5000 MB. Use readiness, with timeout measured for download, extraction and model load. CI proposal uses named deploy:dev on tags after release, as in Daily, leaving Nomad stages and test jobs intact. Current tags already trigger existing production stage on success, so they require separately authorized release rather than serving as dev-only tests.

Live Nomad templates use Consul fallback config (VK prefix ds/subcategory-predictor/ returns 404), no Vault block. Preserve staging, debug=false, disable_json_logs=true, sample_rate=0, local model paths and Eventum defaults in app YAML/ENV. VK Kafka REST kafka-rest.service.consul:8082 has one passing registration; DNS/TCP and GET /topics HTTP 200 from dev-single verified, with events.task.subcategory.prediction advertised. Avoid conflating HTTP health with event delivery. Candidate dev Vault entry does not exist; move the existing staging Sentry DSN into it only after confirming environment override behavior in the exact youdo-basis-aiohttp 2.1.1 image and obtaining write authorization. Artifact init needs no DSN or Vault auth. Check VSO app Secret sync on rollout. Model smoke uses /prediction without task_guid, so it does not emit an event; end-to-end event test uses an agreed synthetic task_guid/topic with separate authorization.

An independent read-only reviewer checked chart list composition, stage effects, file/volume layout, Vault ordering, health and disk constraints. No artifact GET, Docker build, repository edit, pipeline/deploy/secret write or event send. No background operations.

Subcategory parallel Kafka check: the API uses Eventum Producer only and invokes send on eventum.topic when task_guid is present, using that GUID as the key. Shared broker connections are compatible. A common topic mixes outputs and the same request delivered to both instances can enqueue two events for the same key. Keep separate API routes; propose a distinct dev topic for event testing if parity with the existing stream is not required. Requests without task_guid exercise the model without Kafka writes. Topic choice remains a proposal. No events emitted and no changes.

### Subcategory predictor downloader MR preflight (2026-11-24)

User requested preparing the service MR with the download script after discussing command/args and shared Kafka. Proposed only the service repository. The current chart master f5a24ad supports the ConfigMap, command/args and emptyDir mounts directly. GitLab master and tag 1.0.8 both resolve to 11909b42271cf0e6f6724b5da1ad09d34e4d041c. Proposed source DevOps-884-subcategory-predictor-dev-single was absent on origin. Existing DevOps-898 checkout stays clean until the user confirms this branch and base.

The apply-checked preview is ~/ai-data/gitlab-workflow/DevOps-884/subcategory-predictor/preflight/change.patch. It adds the dev-single values and a tag-only deploy:dev inheriting the common Helm job, after release. GitLab CI Lint compared branch and 1.0.8 simulations against baseline: branch jobs are identical and the tag adds only deploy:dev. Publishing a branch still invokes the existing build that publishes the branch image and latest. Future tags still run legacy Nomad and production jobs. No push, MR, release or deployment pending in the background.

The ConfigMap start.sh downloads the two existing Selectel objects, verifies their streamed full SHA-256 pins and expected model paths, removes partial data on a failed run, and execs the API. The 10Gi emptyDir footprint allows archive and extraction, caches prepared files within a Pod, and is not a scheduler disk request. Helm timeout 15m gives first download and model loading headroom. Actual release 1.0.8 has required commands. Helm lint/template and containerized fixtures checked startup, reuse without a second download, failure on a malformed checksum, cleanup and recovery. Basis/Vyper in the exact image loaded VERSION and a synthetic SENTRY_DSN from env. Full API load in Kubernetes is unverified. Adopts the existing VK Nomad Eventum defaults and topic; smoke requests without task_guid avoid publishing. The missing VK test Vault entry dev/projects/subcategory-predictor still needs the staging SENTRY_DSN under explicit external-change authorization. Existing DevOps-884 TODO covers the rollout. No files in the app checkout, Vault entries, cluster state or Kafka were changed; all local checks finished.

### Subcategory predictor downloader prepared for publication (2026-11-24)

User approved the exact branch and base with `Да`. Rechecked master 11909b4 and absent source on GitLab. Created local DevOps-884-subcategory-predictor-dev-single in the clean existing checkout and applied the two-file patch. Actual tracked and untracked diff equals the preflight byte for byte. Index remains empty. Helm lint/template of the actual file passed and matched the previous manifest at current chart master f5a24ad; CI and runtime fixture evidence carries over from byte-identical files. Project 179 has no matching open MR; proposed Ready, target master, assigned to a.solonenko, normal project metadata. Exact proposed commit, title and one-paragraph body are in proposal.json and body.txt under the preflight directory; actual.patch and snapshot.json bind the current checkout. Pending publication approval including the branch build's latest update. Test Vault entry still pending separate authorization; no staging, commit, push, MR, release, deploy or background operations.

### Subcategory predictor downloader MR published (2026-11-24)

User approved the exact publication and existing build's latest side effect with `Да`. Snapshot passed and remote master still pointed to 11909b4. The whole staged diff matched actual.patch byte for byte, and the committed diff matched the staged diff. Pushed 18bc17c5f8389cbfec6e0da50b2118f783e01212 and independently verified [Ready MR !23](https://gitlab.youdo.sg/data/subcategory-predictor/-/merge_requests/23) to master, exact title/body, assignee and SHA. Readback of [pipeline 143976](https://gitlab.youdo.sg/data/subcategory-predictor/-/pipelines/143976) showed a push pipeline with build running and test, lint:nomad, lint:apib created. No release or deployment jobs. Image publication and latest update remain pending at readback. Test Vault record still requires separate authorization. Checkout clean; no tag, merge, Vault write or local background operation. Receipts in the existing preflight directory.

### Subcategory predictor tag 1.0.9 dev deploy blocked on Vault (2026-11-24)

User supplied deploy:dev job 3317192, build from merged tag 1.0.9/pipeline 143978 at f76d62e. GitLab readback at about six minutes showed running in Helm install/wait. In VK dev-single the deployment was 0/1. Pod initially had insufficient requested memory, triggered node scale-up and was assigned; the 1.0.9 image pulled successfully. Current Pod state CreateContainerConfigError says secret subcategory-predictor-secrets-0 not found. The VaultStaticSecret reports SecretSynced, Healthy and Ready false, with a VaultClientError empty response from secret/dev/projects/subcategory-predictor. The container and downloader have not started. Pending existing authorization for provisioning the test-stage SENTRY_DSN at that path, then observe the current job or retry only deploy:dev under separate authorization if timed out. No external mutation or local background operations. GitLab job remained running at readback.

### Subcategory predictor VK test Vault and successful tag 1.0.9 rollout (2026-11-24)

User explicitly approved the single VK test Vault write with `Да`. Read the staging YAML from running VK Nomad allocation df02a4cb (job version 1), created the absent kv-v1 secret/dev/projects/subcategory-predictor with only SENTRY_DSN, and independently compared the stored value against the running staging source in memory. No payload logged or stored outside Vault. Vault Secrets Operator automatically synced and all three conditions became true. The existing Pod started, logs confirmed both SHA-256 checks, and startup continued into model loading. Deployment 1/1 Ready and internal service /health returned success. Original GitLab deploy:dev job 3317192 succeeded at 02:38:47 MSK, duration 611.58 seconds. No retry or deployment writes. Read-only deployment inventory confirmed 16 distinct Ready application releases in dev-single. Moderation-bert remains in the existing DevOps-884 TODO. No background commands.

### Subcategory predictor tag 1.0.9 failed Nomad staging tests (2026-11-24)

User asked to inspect the failed jobs in GitLab pipeline 143978. Both legacy staging test jobs target the VK Nomad ingress v1.subcategory-predictor.vk-test.youdo.local. test:load 3317190 on gitlab-runner-docker-1 pulled the wrk2 image successfully, then exited with Name does not resolve in the load container. test:contract 3317189 on gitlab-runner-docker-2 had a connection error on the expected-200 request and one passing expected-400 case. The initial job ran 02:31:11–02:31:48 MSK, while Nomad app logs show model initialization 02:31:09–02:32:10 and Eventum start at 02:32:10; Levant marked staging successful at 02:31:09 on allocation running. The contract retry 3317194 at 02:39:32 failed both scenarios with a generic connection error after model load; the trace does not establish DNS versus another connectivity problem. From the workstation the exact hostname resolves to three IPs and GET /health returned HTTP 200, which does not establish runner-container reachability. Kubernetes deploy:dev 3317192 succeeded independently; production deploy:service 3317191 skipped. Legacy production can run automatically after the tests pass. No retry, mutation or local background task.

### YouTrack Data and Helm follow-up proposal (2026-11-27)

Fresh YouTrack GET confirmed issue DevOps-884, the description has zero MR links, and the existing Merge Request field 222-47 has 21 links ending in helm-charts !6. GitLab confirms the three missing MRs are merged. Proposed appending the lines below to the dedicated field, appending the !7 bullet to existing comment 74-125761, and creating two separate service comments. Exact drafts shown for approval. No external changes. The existing DevOps-884 TODO remains open.

```markdown
- https://gitlab.youdo.sg/sysadmins/helm-charts/-/merge_requests/7
- https://gitlab.youdo.sg/data/daily-compilations/-/merge_requests/10
- https://gitlab.youdo.sg/data/subcategory-predictor/-/merge_requests/23
```

```markdown
- [!7](https://gitlab.youdo.sg/sysadmins/helm-charts/-/merge_requests/7) - В чарт `microservice` добавлены настройки команды запуска и аргументов контейнера, а также монтирование файлов из ConfigMap и существующих Secret на уровне компонента.
```

```markdown
**data/daily-compilations**

- [!10](https://gitlab.youdo.sg/data/daily-compilations/-/merge_requests/10) - Добавлен автоматический `deploy:dev` на тегах после публикации образа. В `dev-single` сервис запускается через Gunicorn с отдельным PostgreSQL, конфигурацией из ConfigMap и параметрами подключения к PostgreSQL и Sentry из Vault.
```

```markdown
**data/subcategory-predictor**

- [!23](https://gitlab.youdo.sg/data/subcategory-predictor/-/merge_requests/23) - Добавлен `deploy:dev` в `dev-single` на тегах после публикации образа. Скрипт из ConfigMap скачивает модели из Selectel, проверяет SHA-256 и распаковывает их в `emptyDir` перед запуском API.
```

### YouTrack Data and Helm follow-up published (2026-11-27)

User confirmed the exact drafts and destination with `Да`. Appended the three approved links to Merge Request field 222-47, appended the approved !7 bullet to comment 74-125761, and created comments 74-125798 (daily-compilations) and 74-125799 (subcategory-predictor), all with the wording above. Independent GETs confirmed exact saved text, unchanged issue summary and description and unchanged other comments. The 18 comments and the field now cover the same 24 unique MR URLs across 18 repositories. The existing rollout TODO remains open. No background operations.


## Doc generator shared cutover plan (2026-11-26)

The user requested one shared dev-single instance and removal from ephemeral B2B deployment. This supersedes the 2026-11-23 exclusion. The YouTrack issue still lists the generator as pending. Eighteen applications are now in planned scope. This turn covers investigation and planning.

- The only direct application consumer found among the active Jenkins B2B catalog projects is `youdo.business`. Its `devops/dev.yml` already sets global `env.DocGenerator__Endpoint` to `http://doc-generator.dev.youdo.corp`. Jenkins overrides it through `routing.env.DocGenerator__Endpoint` with `http://doc-generator-{buildId}.dev.youdo.corp` when the generator is selected. Remove the routing entry and retain the global value for the workloads. Old Business refs use the routing rule's default, which is the same stable address, when Jenkins excludes the generator.
- Switch the generator from the Jenkins include to `v3/.deploy-helm.yml` and set `global.namespace: dev-single`, `global.projectName: youdo-business-doc-generator` and one API replica. Use `Recreate` for strict singleton updates. Reuse the LibreOffice build, API port 8080, `/_/healthcheck`, private ingress, Vault paths `dev/projects/youdo-business-doc-generator` and `dev/s3`, and the test bucket `youdo-business-test`. Initial sizing is 512Mi request and 1Gi limit. Confirm the effective project KUBECONFIG_DEV targets VK and the image is pullable by dev-single. The shared Helm job is manual in MR and master pipelines with the existing auto mode. CI Lint must confirm existing test and production behavior, including the automatic production trigger on master.
- The stable hostname and the working Gotenberg comparator both resolved from the workstation to VK Traefik at `10.18.26.60`. The generator health endpoint returned 404 before rollout and Gotenberg returned 200. Route the stable hostname to the shared release and prove reachability from a B2B pod, using the live Jenkins cluster. The previous Yandex information was superseded on 2026-11-26 by the VK stand check below. Check runner reachability only if a test suite is configured to call the shared generator directly. Confirm ingress host ownership before deployment.
- Once the shared release is Ready and a document generates successfully, cut over Business and remove project 527 from the active Jenkins Groovy catalog, the mirrored YAML catalog and the Groovy catalog test. Existing namespaces can retain the old release and endpoint until refreshed or expired. Redeploy active stands, check effective ConfigMaps and remove remaining old generator releases after verifying those stands use the shared route.
- For direct generator tests, `youdo-business-tests` builds `BUSINESS_DOC_API_URL` from `TARGET_PROXY`; the current plugin master default is the VK Nomad suffix. If this suite targets ephemeral Kubernetes, verify its actual test image and point only its generator endpoint at the stable dev host. The ai-qa files reference per-stand generator labels only for log selection; update both selectors if shared generator logs are needed.
- Smoke DOCX/PDF with a template fetched from S3, then run parallel requests from two B2B stands and check latency, errors, memory and restarts. The generator caches templates under a filename derived from TemplateId and serializes LibreOffice conversions within the process. Include concurrent cold reads and verify the output matches each input. The generator reads S3 and returns document streams. No database or persistent volume appears in the current chart values.

Live GitLab master refs checked for Jenkins `9e60d3e`, Business `01725144a`, generator `85f91d6`, CI templates `a7f0b44`, chart `f5a24ad`, tests `0da0936`, tests plugin `1715604` and ai-qa `d559872`. DNS and HTTP observations are from the workstation. Pod and runner reachability, Vault sync, Helm rollout and document generation are acceptance checks for implementation. No application repository edits or infrastructure changes were made.

## ai-qa Nexus migration plan (2026-11-26)

Scope is one CI-only MR in `youdo/ai/ai-qa`. The GitLab default branch was checked at `master` `d559872`; the proposed `DevOps-884-ai-qa-nexus` branch was absent locally and on GitLab. Shared CI template master `a7f0b44` already passes `APP_IMAGE_PUBLIC_NAME` and `APP_IMAGE_TAG@APP_IMAGE_DIGEST` to Helm. The source at `d559872` uses the same Helm image reference for the controller and `QA_AGENT_IMAGE`. The scheduler copies `youdo-registry-secret` from `dev-ai-qa` to a worker namespace as `ai-qa-registry`. The namespace chart includes `nexus.youdo.com` in its registry configuration.

1. Remove the two `CI_REGISTRY_IMAGE` overrides in `.gitlab-ci.yml` and use `!reference [.docker-login-nexus, script]` in the existing build. Shared defaults generate the Nexus push and public pull names. Preserve the runner, amd64 build, image smoke check, CI rules, tags and `image.env` digest export. Keep the release, values and state in `dev-ai-qa`.
2. Before publication, check the effective variables and runner access, real-include CI Lint for MR/master, and Helm renders against the previous image. Review the diff and CI effects. Published MR CI should run the existing build and tests. Check that the exact pipeline tag resolves through `nexus.youdo.com/youdo/ai/ai-qa` to the digest in the dotenv artifact. Validate that the live pull secret covers that host without exposing credentials.
3. With rollout approval, use the manual `deploy dev` job for the verified pipeline during a pause in active runs. Capture the previous Helm app revision and GitLab Registry image first. Verify Ready controller, HTTPS health, and a new worker with the same Nexus reference and a successful callback. If acceptance fails, restore the previous app revision and confirm health and worker launch with the previous image. Keep the previous GitLab image available until acceptance.

YouTrack DevOps-884 identity and live GitLab refs were verified. Branch creation, CI edits, publication and rollout remain pending and are covered by the existing central backlog item. Planning complete. No background operations.

## Task metrics: DevOps-884-ai-qa-nexus-plan

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "DevOps-884-ai-qa-nexus-plan",
  "created": "2026-11-26T19:21:53.208851+03:00",
  "first_result": "unknown",
  "final_result": "unknown",
  "state": "closed",
  "kind": "planning",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Source-checked ai-qa Nexus migration plan; execution remains in the DevOps-884 backlog.",
  "updated": "2026-11-26T19:21:53.208902+03:00"
}
```

## Task metrics: DevOps-884-ai-qa-nexus

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "DevOps-884-ai-qa-nexus",
  "created": "2026-11-26T19:23:25.374805+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "code",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": 0,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Approved first exact proposal; staged and committed patch, branch SHA, MR text and settings verified. Pipeline observed running.",
  "updated": "2026-11-26T19:25:07.583026+03:00"
}
```

### ai-qa Nexus MR prepared locally (2026-11-26)

The user replied `Подготовь МР` to the repo, branch and base proposal. Created `DevOps-884-ai-qa-nexus` from GitLab master `d559872` in the existing clean checkout. The branch had no remote collision or open MR. The only diff, in `.gitlab-ci.yml`, removes the two GitLab image overrides and uses `!reference [.docker-login-nexus, script]`. Existing rules, image smoke, digest export and Helm settings are unchanged.

GitLab CI Lint with real includes and master simulation produced identical baseline and new job lists with no errors or warnings. Source rules also confirm MR build/test and manual dev deploy. The MR pipeline will push its image tag to Nexus. Real registry push and pull remain pending. Whitespace check and full empty-index review passed. The exact patch, proposal and verified snapshot are at `/home/slnnk/ai-data/gitlab-workflow/DevOps-884/ai-qa-nexus/`.

First proposal: commit `publish ai-qa image to nexus`; Ready MR `DevOps-884 publish ai-qa image to Nexus`, source `DevOps-884-ai-qa-nexus` to `master`, assignee `a.solonenko`, squash off and delete branch after merge per project defaults. The Russian body is saved in `body.txt` in the proposal directory. Waiting for the user's publication approval. No staging, commit, push, MR creation or background operations.

## Doc generator service MR branch proposal (2026-11-26)

The user requested preparing the MR in the generator repository. Proposed a new `DevOps-884-doc-generator-dev-single` branch in `youdo/microservices/youdo-business-doc-generator`, based on `origin/master` at `85f91d610597690076e8b9e4739d79926cc54894`, targeting `master`. The existing checkout of `DevOps-832-increase-mem` is clean. The proposed branch is absent locally and on GitLab, and project 527 has no matching open MR. Scope is `.gitlab-ci.yml` and `devops/dev.yml`. Retain the current auto mode and test/production rules, use the shared manual Helm job, and configure one API replica in dev-single. Pending the first approval for branch creation and repository edits. No service repository changes or background operations.

### ai-qa Nexus MR published (2026-11-26)

The user approved the exact publication proposal with `Да`. The saved snapshot matched, GitLab master still pointed to `d559872`, and no source branch or open matching MR existed. The full staged diff passed whitespace checks and matched the prepared patch byte-for-byte. The committed diff independently matched the same patch. Pushed only `DevOps-884-ai-qa-nexus` at `9bf80ca17013b075e02d3540b8a09317219f5791` and opened [MR !4](https://gitlab.youdo.sg/youdo/ai/ai-qa/-/merge_requests/4).

GitLab readback matched the approved title, body, source, target and SHA. The MR is Ready with assignee `a.solonenko`, squash off and source deletion after merge on. [Pipeline 144290](https://gitlab.youdo.sg/youdo/ai/ai-qa/-/pipelines/144290) was running at verification. The requested publication is complete. Nexus build/digest and the separately controlled rollout remain under the existing DevOps-884 backlog item. No merge or deploy occurred. No agent-owned background operations remain.

### Service MR publication proposal

The user confirmed the exact proposed branch and base with `Да`. After rechecking the clean checkout, matching remote master, and the absent source branch, created the approved branch and edited only `.gitlab-ci.yml` and `devops/dev.yml`. The Jenkins include is replaced by the shared Helm include. The values designate `dev-single` and specify one API replica with Recreate. With the current Jenkins CLI overrides the chart still renders the expected ephemeral namespace and host suffix during the transition. The API build, health checks, sizing and S3 and Vault settings carry forward.

Helm lint and template passed using chart `f5a24ad`. CI Lint with current includes `a7f0b44` found no warnings in either baseline or changed configuration. The merged MR rules replace Jenkins jobs with the manual Helm job. Master simulation matches all nine baseline jobs and modes and adds only the manual Helm job. Checked project and parent group variable metadata. The unprotected top-level YouDo group kubeconfig points at VK and the required Nexus variables are present. Runtime deployment remains unverified.

Exact branch, Ready title, commit, body, CI effects and check results are in `~/ai-data/gitlab-workflow/DevOps-884/youdo-business-doc-generator/proposal.json` and `body.txt`. The reviewed patch and bound snapshot are `actual.patch` and `snapshot.json` in the same directory. Project 527 assigns a.solonenko, disables squash by default and removes the source branch after merge. The branch push has no build; creating the MR builds and pushes the MR-tagged API image to Nexus. The Helm job is manual. A later merge into master triggers the existing automatic production release path. Awaiting approval for publication including the MR image push. Index empty, with no commit, push, MR, deployment or background operations.

### Doc generator MR published

The user approved the exact publication proposal and MR image publication with `Да`. Snapshot check matched. The staged and committed patch matched the approved patch byte for byte. Pushed commit `468845be44a6dbd753341af0e74e29165f6a5679` and opened [MR !36](https://gitlab.youdo.sg/youdo/microservices/youdo-business-doc-generator/-/merge_requests/36) from `DevOps-884-doc-generator-dev-single` to `master`. GitLab readback verified the title, body, commit, Ready status, a.solonenko assignment, squash off and source deletion on merge. [Pipeline 144292](https://gitlab.youdo.sg/youdo/microservices/youdo-business-doc-generator/-/pipelines/144292) was running at readback. Publication is complete. MR build success, dev deployment and B2B cutover remain unverified. No local background operations.

## Task metrics: DevOps-884-doc-generator-dev-single

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "DevOps-884-doc-generator-dev-single",
  "created": "2026-11-26T19:28:23.114609+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "code",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": 0,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Service MR publication proposal and Doc generator MR published sections. The verified MR patch and metadata match the first proposal.",
  "updated": "2026-11-26T19:28:23.114659+03:00"
}
```

### Doc generator dev-single rollout verified (2026-11-26)

User supplied [deploy dev job 3330751](https://gitlab.youdo.sg/youdo/microservices/youdo-business-doc-generator/-/jobs/3330751). GitLab reports success at 19:31:16 Moscow time after 32.76 seconds. The Helm trace shows the first installation of youdo-business-doc-generator, deployed revision 1. Pipeline 144292 and build-api are successful at 468845be. MR !36 is open and mergeable.

Independent VK Kubernetes readback shows one desired and one Ready API replica in dev-single, a Ready EndpointSlice, zero pod restarts and both VaultStaticSecrets synced and healthy. The pod uses the Nexus image tagged devops-884-doc-generator-dev-single-144292. An HTTP GET of /_/healthcheck from the workstation returned 200 via Traefik 10.18.26.60. B2B pod connectivity and actual DOCX/PDF generation with S3 remain acceptance checks before the cutover. Runner connectivity applies only to suites that call this specific dev endpoint directly. No external mutations or background operations from this verification.


### Doc generator reachability from B2B (2026-11-26)

The user clarified that the historical 10.16 subnet is obsolete. From the existing business-api container in Jenkins-created VK namespace `dev-site-26070`, DNS resolved `doc-generator.dev.youdo.corp` to `10.18.26.60` and an unproxied GET to `/_/healthcheck` returned HTTP 200 in 51 ms. The live Business container still has `DocGenerator__Endpoint=http://doc-generator-site-26070.dev.youdo.corp`. The check therefore verifies network reachability to the shared instance before cutover. Actual generation and the config/catalog cutover remain pending in DevOps-884. No configuration or workloads changed. No background operations remain.

### Doc generator master deployment observed (2026-11-26)

The user merged MR !36. GitLab confirmed master `3259ed9538a099c5f5fb2aa494d5be8dd07053f7`. The master pipeline 144295 build and dev deploy 3330895 succeeded. VK dev-single readback shows API 1/1 on Nexus master-145. The health endpoint returned HTTP 200 again from the existing Business API pod in dev-site-26070. The existing production child pipeline 144296 was running at readback. Before removing project 527 from the Jenkins B2B catalog, smoke DOCX/PDF with a test S3 template and verify Business against the shared endpoint. Cutover stays open in the existing DevOps-884 backlog item. No operations started by the agent remain.

### B2B cutover MR branch proposals

The user requested preparing the Jenkins catalog removal and Business routing cleanup MRs. The user waived the DOCX/PDF smoke and fresh B2B stand verification for this cutover. The current dependency rule already selects the stable address when project 527 is omitted, so merge the Jenkins change first and remove the redundant routing entry second.

Proposed new branches `DevOps-884-remove-doc-generator-from-b2b` in `sysadmins/devops-tools/jenkins-pipelines` from `origin/master` at `9e60d3e`, and `DevOps-884-use-shared-doc-generator` in `youdo/microservices/youdo.business` from `origin/master` at `3cc4c53b`, both targeting master. Both checkouts are clean, with the proposed branches absent locally and on GitLab and no matching MRs. Jenkins scope is active Groovy catalog, mirrored YAML and catalog test. Business scope is the dynamic routing entry in devops/dev.yml. Pending the first approval for branch creation and repository edits. No background operations remain.

### B2B cutover MR publication proposals

The user approved both branch/base proposals with `Да`. Created both branches from the verified bases. The Jenkins diff removes project 527 from the active Groovy catalog, YAML copy and existing test expectation. The Business diff removes only the `routing.env.DocGenerator__Endpoint` mapping. Structured YAML comparison verified that the retained endpoint equals the previous absent-dependency fallback.

The existing Groovy deployment-set test passed using cached Groovy core and JSON jars. Both staged indexes are empty and both diff checks passed. For Business, actual-include GitLab CI Lint on master was valid without warnings. GitLab project 590 has builds disabled and no CI config path. Business uses its existing MR builds/tests and pushes nine component images with pipeline and ref tags. Master retains automatic production including migrations and the release pipeline. The functional smoke and fresh stand checks were waived.

Both Ready proposals, exact bodies, actual patches and bound snapshots are saved under `~/ai-data/gitlab-workflow/DevOps-884/` in the respective repo directories. Assign a.solonenko. Project 590 defaults to squash off and project 423 to squash on. Both default to delete source on merge. Pending publication approval for both MRs including the Business image pushes. No commits, pushes, MRs, deployments or background work have been started in this preparation stage.

### B2B cutover MRs published

The user approved both publication proposals and Business MR image publication with `Да`. Both snapshot checks matched. Both full staged and committed patches matched the reviewed patches byte for byte. Pushed only the approved source branches. GitLab verified the agreed bodies, titles, source and target, exact commits, Ready status, a.solonenko assignment and source deletion on merge.

- [Jenkins MR !4](https://gitlab.youdo.sg/sysadmins/devops-tools/jenkins-pipelines/-/merge_requests/4) commit `3a6b4e57c7c716c6ab2b856cc1693d4f33f127d1`, squash off. GitLab CI is disabled for this project and pipeline listing returns HTTP 403. The local catalog test passed.
- [Business MR !3965](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/merge_requests/3965) commit `1037121cd5ce3695888a1178524d1bfe60030949`, squash on. The [MR pipeline 144297](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/pipelines/144297) was created for that SHA.

Both checkouts are clean. Merge Jenkins first and then Business. The existing DevOps-884 backlog entry remains open. The user waived functional smoke and fresh stand verification. Publication is complete with no local background operations.

## Task metrics: DevOps-884-doc-generator-b2b-cutover

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "DevOps-884-doc-generator-b2b-cutover",
  "created": "2026-11-26T19:55:46.957883+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "code",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": 0,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Both Ready MRs match the prepared diff, title, body, branches and CI effects in B2B cutover MR publication proposals and B2B cutover MRs published.",
  "updated": "2026-11-26T19:55:46.957931+03:00"
}
```

### ai-qa Nexus rollout verified (2026-11-26)

User supplied [deploy dev job 3330746](https://gitlab.youdo.sg/youdo/ai/ai-qa/-/jobs/3330746). GitLab reported success for all five jobs in [pipeline 144290](https://gitlab.youdo.sg/youdo/ai/ai-qa/-/pipelines/144290) at `9bf80ca`. Deploy trace shows both namespace and app Helm releases deployed at revision 2. [Build job 3330743](https://gitlab.youdo.sg/youdo/ai/ai-qa/-/jobs/3330743) pushed the `devops-884-ai-qa-nexus-144290` tag. Authenticated HEAD on the public Nexus manifest returned HTTP 200 and digest `sha256:1710a2381ab284c3df54cf84bfe5422f4963396589d277a753a00556fb08cdc0`, matching the build and the running VK controller imageID.

Live `dev-ai-qa` controller and PostgreSQL were each Ready 1/1. Canonical HTTPS health returned HTTP 200 and `ready: true`. Controller ConfigMap `QA_AGENT_IMAGE` uses the same Nexus tag and digest, with `youdo-registry-secret` as its pull secret source. No matching worker job was observed in the checked cluster, so fresh worker pull and callback remain unverified. Runtime evidence covers the MR pipeline. The existing DevOps-884 backlog entry covers remaining work. No changes or background operations by the agent.

### Business MR dev deployment observed

The user supplied [Business dev job 3330916](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3330916). GitLab job and [Jenkins build 214](https://build.youdo.sg/job/test/214/) succeeded. Project 590 MR !4 is merged at `1c9c9f31`. Business MR !3965 is open and mergeable, with pipeline 144297 successful. Read-only VK inspection confirmed that Jenkins owns namespace `dev-devops-884`, Business API is 1/1 Ready, the effective ConfigMap sets `DocGenerator__Endpoint=http://doc-generator.dev.youdo.corp`, and the namespace contains no doc-generator Deployment, Pod or Service. Document generation remains waived. No external mutations or local background work.

### ai-qa Nexus migration complete on master (2026-11-26)

User reported merging MR !4 and explicitly waived the representative QA run for this migration. GitLab confirmed MR !4 merged to master at `34f8fd4`. All five jobs in [master pipeline 144299](https://gitlab.youdo.sg/youdo/ai/ai-qa/-/pipelines/144299) succeeded, including build 3331042 and [deploy dev 3331045](https://gitlab.youdo.sg/youdo/ai/ai-qa/-/jobs/3331045). Public Nexus manifest HEAD for `master-41` returned HTTP 200 and the same digest as the build and running controller. VK `dev-ai-qa` runs `nexus.youdo.com/youdo/ai/ai-qa:master-41`; the controller and PostgreSQL pods are Ready and canonical HTTPS health returned 200 with `ready: true`. The application and namespace Helm releases are at revision 3. Worker pull and callback were waived as acceptance requirements and remain unverified. The ai-qa migration is complete; the shared-service work remains in the existing DevOps-884 backlog. No agent-initiated deployment or background work.

### ai-qa YouTrack comment and MR field proposal (2026-11-26)

Fresh GET confirmed DevOps-884, issue ID 71-138332. The dedicated Merge Request field 222-47 contains 24 links and lacks ai-qa !4. The issue description has zero MR links and still contains the separate service item `19. ai-qa`. None of the 18 comments covers the ai-qa MR. The two latest Data service comments confirm the repository heading and linked-MR bullet format. Proposed adding one comment and appending one URL to the established Merge Request field. The description's service checklist is outside the requested MR list update.

```markdown
**youdo/ai/ai-qa**

- [!4](https://gitlab.youdo.sg/youdo/ai/ai-qa/-/merge_requests/4) - Публикация образа ai-qa переведена на Nexus через общие CI-шаблоны. Образ `master-41` развёрнут в `dev-ai-qa`, контроллер готов, `/healthz` возвращает HTTP 200.
```

```markdown
- https://gitlab.youdo.sg/youdo/ai/ai-qa/-/merge_requests/4
```

The exact proposal and pre-write field/description fingerprints are recorded in `~/ai-data/devops-884/ai-qa-youtrack-proposal.json`. Waiting for approval of both YouTrack changes. No external writes or background operations.

### YouTrack doc generator cutover proposal

GitLab readback confirmed all three cutover MRs merged, including Business !3965 at `217705e0b`. Fresh YouTrack readback found 24 links in the dedicated Merge Request field, no links in the description, and no existing comment for the three cutover MRs. Prepared one comment with three repository headings, linked MR numbers and concise change summaries, following the existing format and the user's singular request. Propose appending the three links to the existing dedicated field and striking only the completed generator entry in the description. The exact comment and guarded update proposal are in `~/ai-data/devops-884/doc-generator-youtrack/`. Awaiting explicit approval for the comment and issue edit. No external mutations or background operations.

### YouTrack doc generator cutover published

The user confirmed the exact comment and card changes with `Да`. Posted [comment 74-125800](https://youtrack.youdo.com/youtrack/issue/DevOps-884#focus=Comments-74-125800.0-0) and updated the description and dedicated Merge Request field. Independent GET verified the exact approved comment, only the generator line struck in the description, 27 ordered links in the field, unchanged summary, and unchanged other custom fields. The three appended links are generator !36, Jenkins !4 and Business !3965. The generator cutover is complete. The parent rollout remains open. Receipt retained in `~/ai-data/devops-884/doc-generator-youtrack/receipt.json`. No background operations.

### YouTrack doc generator separate comments correction

The user corrected the grouping after publication. Each repository must have its own comment, following the existing DevOps-884 format. Confirmed comment 74-125800 still contains the exact three published blocks. Proposed retaining the generator block in that comment and creating two separate comments for Jenkins and Business using the identical wording. The exact guarded split proposal is in `~/ai-data/devops-884/doc-generator-youtrack/split-proposal.json`. The Merge Request field and description were already verified. Awaiting approval for the exact comment edit and two creations. No external writes or background operations.

### YouTrack doc generator separate comments verified

The initial combined comment did not match the user's expected one-comment-per-repository format. After the user approved the exact split with `Да`, created Jenkins comment 74-125801 and Business comment 74-125802, then reduced comment 74-125800 to the generator block. Independent GET verified the exact text of all three distinct comments, no duplicate blocks, and unchanged issue description and custom fields. The correction applies to DevOps-884. The first-delivery mismatch is retained as evidence; the split is verified. Receipt at `~/ai-data/devops-884/doc-generator-youtrack/split-receipt.json`. No background operations.

### ai-qa YouTrack comment and MR field published (2026-11-26)

The user approved both exact changes with `Да`. The first pre-write check found a concurrent description update and stopped before either write. Fresh inspection found three doc-generator-related comments and three appended MR URLs, with the original 24-link prefix intact. Applied the approved ai-qa comment and single-link append to the current issue, preserving those concurrent updates. Independent GETs confirmed exact comment `74-125803`, field `222-47` with 28 unique links, ai-qa !4 as its final link and byte-identical description compared with the refreshed baseline. Receipt is `~/ai-data/devops-884/ai-qa-youtrack-receipt.json`. Both approved edits are complete. No background operations.

### Moderation BERT MR target (2026-12-03)

The user selected `UV2-6841-offline-training-parity` as the current branch and MR target. Verified remote tip `9bc8a3b7` and the existing Data CI include and Nomad staging/production jobs there. Proposed creating `DevOps-884-deploy-dev-single` from that target in `data/moderation-bert`; first-stage approval pending.

### Moderation BERT dev-single MR prepared (2026-12-03)

The user approved the proposed source, base and target with `Да`. Created local `DevOps-884-deploy-dev-single` at verified remote target `9bc8a3b7`. Two-file change adds a tag-only Helm job after release and one API replica using the service fetch CLI, staging default model with no shadow, ClickHouse refresh cache, and /ready. Project Vault path dev/projects/moderation-bert must supply AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY and CONF_REFRESH_CLICKHOUSE for rollout. Live secret presence, S3/ClickHouse connectivity and scoring were not tested.

Helm lint and manifest checks passed with the current chart. Fixture startup covered fetch failure and successful handoff without AWS keys in the API environment; three existing CI checks passed. GitLab CI Lint before/after for the base and tag 0.1.6 had no warnings; only the tag gained deploy:dev. Push builds a branch image and updates latest; tag also runs Nomad staging and exposes manual production. Commit, Ready MR draft, actual patch and snapshot retained at ~/ai-data/gitlab-workflow/DevOps-884/moderation-bert/ for supervised publication. User publication approval pending. No commit, push or live rollout.

### Moderation BERT MR published (2026-12-03)

User approved publication including the branch build updating latest with `Да`. Verified the saved snapshot and remote target, compared the entire staged and committed diff byte-for-byte with the approved patch, and pushed commit b984765f2518c072fd55c6539700bb64eed0ac7e. Created and verified [Ready MR !1](https://gitlab.youdo.sg/data/moderation-bert/-/merge_requests/1) into UV2-6841-offline-training-parity; [branch pipeline 144770](https://gitlab.youdo.sg/data/moderation-bert/-/pipelines/144770) was running at readback. The central rollout TODO remains open.

### Moderation BERT CI staging correction (2026-12-03)

User narrowed the MR follow-up to `Только deploy:staging`. On the existing MR branch, disabled the inherited staging job with an unconditional never rule. GitLab CI Lint compared branch and tag before/after: identical branch jobs, tag drops only deploy:staging; automatic dev and manual production remain. Proposed commit `disable Nomad staging deployment`; patch and snapshot in the existing publication directory under disable-staging. Publication approval pending.

User approved publication with `да`. Confirmed snapshot and source/target refs, compared the staged and committed patch to the approved diff, and pushed fead48c7fd1cc1a50d86e7d9f8b029f063f5e5b5. Verified MR !1 has this SHA and targets UV2-6841-offline-training-parity. Branch pipeline 144772 was running at readback. The central rollout TODO remains open.

### Moderation BERT dev install blocked on Vault (2026-12-03)

Read-only inspection of tag 0.1.7-dev, commit fead48c, job 3348281: Helm reached the first install. Pod reported CreateContainerConfigError because moderation-bert-secrets-0 was missing. VaultStaticSecret reported SecretSynced=False with an empty Vault response for secret/dev/projects/moderation-bert. S3 fetch and API startup had not begun. The deployment values require AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY and CONF_REFRESH_CLICKHOUSE. No Vault or cluster writes. Existing rollout backlog remains open.

Read-only follow-up: VK Nomad job version 13 (image 0.1.6) has a healthy running allocation. Its fetch and ClickHouse templates use secret/ds/s3 and secret/ds/moderation-bert. Both returned HTTP 200 with all four required source fields populated. The destination secret/dev/projects/moderation-bert returned HTTP 404. The ClickHouse connection uses msk3-vertica01.youdo.corp:8123, database realtime. No credential values recorded or external writes made.

User explicitly requested adding the three fields at secret/dev/projects/moderation-bert. Rechecked destination 404, wrote to VK test Vault (204), and verified all three values against the source values in memory. VSO reported SecretSynced=True and created moderation-bert-secrets-0. The previously blocked Pod reached Running with zero restarts; its log showed Uvicorn started. At first startup check readiness was 0/1.

Final readback: GitLab deploy:dev job 3348281 succeeded at 19:39:48 MSK on 2026-12-03, about 30 minutes after the container started. At 20:04 MSK the Pod was Ready 1/1 with zero restarts; the service ingress returned HTTP 200 on /ready with model 2026-09-30-e5814e75, 46872 index rows and refresh enabled. This check covered readiness; scoring acceptance is separate.

Tag 0.1.7.1-dev on merged commit 51b8bfc4: deploy:dev job 3348349 succeeded at 20:41:45 MSK, 24m49s after container start. Only the new Ready Pod remained, with zero restarts. Ingress /ready returned HTTP 200 and reported 46880 index rows.

User approved the exact moderation-bert YouTrack comment, MR field append and checklist edit. Published comment 74-125883, appended data/moderation-bert !1 as the 29th link in field 222-47 and struck service item 16. Independent reads verified the exact description, field and comment. Issue state was outside this update.

### Task closure (2026-12-03)

The user closed DevOps-884. YouTrack readback confirmed Fixed (resolved). Closed the corresponding staged-rollout item in the central TODO; the earlier open rollout status is superseded.
