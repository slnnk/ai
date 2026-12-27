---
system: dev-deployment
status: verified
checked: 2026-12-25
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

## Test dependencies reviewed on 2026-12-22

The user confirmed that `badgekeeper` is required. The initial 11-service recommendation missed this direct dependency. [Web test YD-7994](https://gitlab.youdo.sg/youdo/Test/youdo-web-testing/-/blob/e8e9a6bb8/src/test/java/portal/suites/common/CommonTestSuite.java#L2765) calls `BadgeKeeperApi.addUserBadge`. The active insurance purchase test in `InsuranceTestSuite.java:114` and the monolith payment URL call in `InsuranceManager.cs:373` support including `userinsurance`. Include `escrow-tinkoff` provisionally for safe-deal coverage. Provider selection for individual tests and end-to-end coverage remain unverified. Only the badgekeeper correction was confirmed by the user.

## C2C stand diagnostics on 2026-12-22

The user proposed including `logreader` in the required set. VK Nomad GET `/v1/job/logreader` shows one web instance configured per C2C stand (test through test7). Recommend one instance per dynamic C2C namespace connected to the matching SQL database for diagnostics. With the proposed attribution and fns additions the working list has 17 entries, including 3 existing Kubernetes services (docvalidation, youdo-sms-service, fns). This is a scope proposal only.

## Jenkins preparation (2026-12-22)

The user explicitly included Jenkins preparation in DevOps-885. Existing master `1c9c9f3` uses `config/deploy-dev-b2b.groovy` and `pipelines/deploy-dev-b2b.Jenkinsfile`. Proposed scope: reuse the existing job for B2B, C2C and combined deployments. Resolve the same catalog from the form and GitLab trigger, including explicit mode selection for shared projects. Provision and check MSSQL and Elasticsearch before migrations and workloads. Preserve the existing primary and missing dependency upgrade behavior, data and ingress reports. Verify all modes, repeat deployment and cleanup. The implementation remains open in the existing DevOps-885 backlog item.

## Separate Jenkins job (2026-12-22)

The user superseded the job reuse proposal. Keep `test` and `pipelines/deploy-dev-b2b.Jenkinsfile` unchanged. Stage one copies the file byte for byte to `pipelines/deploy-dev.Jenkinsfile` and prepares a separate `Deploy dev` Jenkins job. Functional changes are deferred to the next stage. The working branch in `jenkins-pipelines` is `DevOps-885-deploy-dev` from `origin/master` at `1c9c9f31bdcd510ff4693ead9669086e88a14a90`. Proposed commit: `copy b2b pipeline for separate dev deployments`. No MR requested.

Local copy verified with cmp and SHA-256. The deployment set Groovy tests passed in a temporary directory with only the test input path redirected. Jenkins GET confirmed the source job's SCM, seven parameters, no triggers and lightweight checkout disabled. In-memory XML verification changed only the branch and script path. The user confirmed both actions with `Да` following the explicit branch-only push and job creation question. Staged and committed diff: `copy pipelines/{deploy-dev-b2b.Jenkinsfile => deploy-dev.Jenkinsfile} (100%)`, mode 100644, 1083 lines. Branch, scope and commit subject unchanged from proposal. Remote SHA [4285d1735d7a2dd3f6cd8b2e27efffdde7a75b9a](https://gitlab.youdo.sg/sysadmins/devops-tools/jenkins-pipelines/-/commit/4285d1735d7a2dd3f6cd8b2e27efffdde7a75b9a) verified. Master unchanged, clean checkout, zero MRs. Pipeline list returned 403. Project builds disabled, commit last_pipeline null. Created [Deploy dev](https://build.youdo.sg/job/Deploy%20dev/) from test XML with only SCM branch and script path changed. Readback matched all sections. Source XML unchanged. No last build or queued item. No build authorized. The unchanged script still uses the B2B catalog and can target existing namespaces when run.

## Initial C2C catalog (2026-12-22)

The user selected all four projects now, including LogReader without devops/dev.yml, and approved commit and push without MR or build. On `DevOps-885-deploy-dev` from 4285d17, [d2d645d](https://gitlab.youdo.sg/sysadmins/devops-tools/jenkins-pipelines/-/commit/d2d645defec28d022c093d1086e2b53975863dd6) `use c2c service catalog for dev deployments` adds config/deploy-dev-c2c.groovy and switches only pipelines/deploy-dev.Jenkinsfile to it. Staged and committed diffs matched the approved patch (32 additions, 5 deletions). All three load paths, primary selection, IDs, deployment orders and repeat selection passed Groovy checks. Remote SHA verified. No changes to B2B. The saved Jenkins form still requires a pipeline run to refresh. LogReader master lacks devops/dev.yml and cannot deploy yet.

## Obsolete YAML removal (2026-12-22)

The user requested deletion and approved commit and push only. On `DevOps-885-deploy-dev` from d2d645d, [f59bce6](https://gitlab.youdo.sg/sysadmins/devops-tools/jenkins-pipelines/-/commit/f59bce6556e88f1a5550a898b94e95641fd8d843) `remove unused b2b deployment yaml catalog` deletes only config/deploy-dev-b2b.yml (57 lines). Reviewed, staged and committed diffs matched. No references found. B2B Groovy tests, C2C selection checks and whitespace checks passed. Remote SHA verified, master unchanged, no MR, CI disabled, no Jenkins build requested.

## LogReader dev values (2026-12-22)

Requested local preparation only. YouDo.Web.LogReader project 99, branch DevOps-885-logreader-dev from master 642c1c70c65b89aa8a6bdbd88557bde4d8811a08. Only devops/dev.yml added locally. Preserved the preexisting unstaged deletion of devops/autotest.hcl. No staged changes, publication, MR, Vault mutation or deployment. Web listens on 5000 explicitly in Program.cs, so the existing port and TCP probes take precedence over the generic ASP.NET port convention. Replicated the Nomad /keys memory mount. Helm lint and render assertions passed against microservice chart aa956e8 with Jenkins parameters, a sample image tag, six resources, both Vault destinations and no database workload.

The shared secret/dev/logreader field LogreaderConnectionString targets YouDoLogsExceptions. No connectivity or stand isolation check. VK Vault dev-ephemeral-deployer can read secret/dev/* only. The proposed secret/dev/projects/logreader USER and PASSWORD are absent. The Nomad source is secret/dotnet/logreader. This is a prerequisite for the existing DevOps-885 rollout, not permission to copy credentials.

## Shared MSSQL path (2026-12-22)

The user retained /keys and selected dev/mssql as the shared Vault path for C2C SQL consumers. This supersedes dev/logreader for the local LogReader values. The one-line change retains the existing LogreaderConnectionString field name and separates the UI login at dev/projects/logreader. VK Vault GET for secret/dev/mssql returned 404. Populating the SQL and UI keys remains a prerequisite of the existing rollout. No Vault changes or changes to Fns or DocValidation. Helm lint and rendered Vault mappings, secret references and memory mount passed.

## LogReader Vault provisioning (2026-12-22)

The user confirmed separate UI credentials and explicitly approved creation of both VK test Vault paths. Created secret/dev/mssql (LogreaderConnectionString from secret/dev/logreader, changing only Data Source to mssql,1433) and secret/dev/projects/logreader (USER and PASSWORD from secret/dotnet/logreader). Both paths were absent immediately before writing. Both POSTs returned 204. Exact readback passed for all three fields and both sources were unchanged. This supersedes the missing-secret status above. No Kubernetes Service named mssql was present. DNS, database login and UI access remain untested pending the DevOps-885 deployment.

## LogReader CI and MR (2026-12-22)

Requested completion for YouDo.Web.LogReader on DevOps-885-logreader-dev from master 642c1c7. The proposal adds devops/dev.yml and enables v3/.deploy-dev.yml in .gitlab-ci.yml with job-specific JENKINS_DEPLOY_DEV_JOB set to Deploy%20dev. No shared template edit. The reviewed diff contains exactly 37 insertions. Preserve the unrelated unstaged deletion of devops/autotest.hcl. Prepared commit `add logreader dev deployment`, Ready MR `DevOps-885 add logreader dev deployment` targeting master. Proposal and snapshot in ~/ai-data/gitlab-workflow/DevOps-885/YouDo.Web.LogReader. GitLab CI Lint, merged MR manual rules for deployment, TTL and cleanup, Jenkins job URL resolution, Helm lint, template and whitespace checks passed. MR CI builds the image and runs tests. No deployment or merge approval. The user approved commit, push and MR only. Snapshot check passed. The staged and committed changes matched the reviewed patch exactly (.gitlab-ci.yml +5, devops/dev.yml +32), with original names retained. Pushed d79b14b122fc3fb69417829d238509143a4c592a. Verified [MR !42](https://gitlab.youdo.sg/youdo/microservices/YouDo.Web.LogReader/-/merge_requests/42) including title, description, source, target, SHA, Ready state and assignee. No squash, source removal enabled. The preexisting unstaged deletion remains outside the commit. [CI 146573](https://gitlab.youdo.sg/youdo/microservices/YouDo.Web.LogReader/-/pipelines/146573) succeeded. build-web and dotnet-unit-tests succeeded, but no test report or coverage artifacts were found. No test count verified. Job 3404585 is manual, TTL and cleanup skipped. No Jenkins deployment or merge performed.

## LogReader CI cleanup (2026-12-22)

The user expanded the initial unit-test-only change to include the previously unrelated local deletion of devops/autotest.hcl, then approved both in a single push. The revised snapshot passed. On DevOps-885-logreader-dev from d79b14b, [baf793c](https://gitlab.youdo.sg/youdo/microservices/YouDo.Web.LogReader/-/commit/baf793c7626f16086220c3cf3bcb5b1e94b4ae5d) `disable unit tests and remove unused autotest job` replaces the proposed `disable unit tests for logreader`. Reviewed, staged and committed patch matched (.gitlab-ci.yml +1/-2 and devops/autotest.hcl -111). Lint, merged rules and whitespace checks passed. The dynamic Nomad autotest include was commented out. Verified existing MR !42 unchanged title and target master with new SHA and clean checkout. [Pipeline 146574](https://gitlab.youdo.sg/youdo/microservices/YouDo.Web.LogReader/-/pipelines/146574) started without dotnet-unit-tests. No merge or deploy.

## MSSQL image and migration ownership (2026-12-22)

The user confirmed weekly image preparation. Reuse the current Nomad image without a separate build or migrations for MSSQL itself. Each application supplies its migration image and runs it as for PostgreSQL. Read-only VK Nomad mssql-test2 verification found registry.youdo.sg/sysadmins/dba_projects/dba/mssql_preseed:latest without an explicit data mount. The dba preseed_scripts/docker/Dockerfile copies prepared files into /var/opt/mssql/data. An empty volume mounted directly there would hide them. Persistence across Pod replacement is undecided. No implementation authorized by this clarification.

## MSSQL PVC implementation plan (2026-12-22)

User selected persistent storage for C2C. Work in helm-charts on DevOps-885-mssql-pvc from origin/master aa956e8. 1. Add opt-in namespace-local mssql:1433 and single-replica workload with a per-namespace Ceph SSD RWO claim. 2. Initialize only a fresh claim from the weekly image without hiding prepared data, preserving existing databases across Pod replacements. 3. Verify both charts, disabled behavior, fresh and repeated initialization, and isolated namespaces. Jenkins integration, deployment, and other repositories remain outside this iteration.

### PVC implementation and approval

All three local steps complete. The user approved the reviewed patch for commit, source push and Ready MR only. Original and final scope and names matched. Verified snapshot, staged diff and commit (+197/-1 in five files), clean checkout, [MR !9](https://gitlab.youdo.sg/sysadmins/helm-charts/-/merge_requests/9) from DevOps-885-mssql-pvc to master at 569aeeda16abd2d010bc37948ad70a570f15181f. Commit `add persistent mssql to ephemeral namespaces`, title `DevOps-885 add persistent mssql to ephemeral namespaces`. The body and proposal are under ~/ai-data/gitlab-workflow/DevOps-885/helm-charts. Helm lint and template both charts, shell tests, CI lint and B2B byte comparison passed. The new isolated multi-namespace test disables RabbitMQ because its existing template cannot render two namespaces together. The standard single-namespace path includes RabbitMQ. Seed and recovery tested with local fixtures only. No cluster deployment. Pipeline 146575 passed validate:helm (job 3404598).

## Jenkins deployment type selection (2026-12-22)

The user selected radio buttons for B2B (default), C2C and B2B + C2C. Their final choice explicitly allows the combined mode from GitLab too, superseding the temporary two-mode restriction. On jenkins-pipelines DevOps-885-deploy-dev from f59bce6: `select b2b, c2c or combined dev services` (branch only). On gitlab-ci-templates DevOps-885-deploy-type from origin/master 401ddd4: `forward dev deployment type to jenkins`, proposed Ready MR `DevOps-885 forward dev deployment type to jenkins` to master. The two snapshots are under ~/ai-data/gitlab-workflow/DevOps-885 by repository in deploy-type. The local proposals were published as recorded below. Both Groovy test suites, real local HTTP form encoding with all three labels, legacy fallback and invalid input, CI lint and manual-rule verification passed. Service counts 13/4/14. Auto selection on Deploy dev uses GitLab project ID and defaults shared entries to B2B. Explicit DEV_DEPLOY_TYPE selects Deploy dev. Legacy calls without overrides retain their job. Helm MR !9 required before SQL deployments, and LogReader MR !42 before using its master dev values. No merge or deployment authorized.

### Publication and form check

The user approved both patches and one empty form refresh. Snapshots, staged and committed diffs matched, original and final names unchanged. Published jenkins-pipelines 64afe2b1f96a87b0ef931b8d8e673a5b18436777 (+222/-59, branch only) and gitlab-ci-templates b4ed3a71bd50f05cbcde5c9cb930812b2ac618b6 (+17) with verified [MR !121](https://gitlab.youdo.sg/sysadmins/devops-tools/gitlab-ci-templates/-/merge_requests/121), no matching CI jobs. [Deploy dev build 1](https://build.youdo.sg/job/Deploy%20dev/1/) succeeded and stopped after registering parameters. The old test config hash did not change. The user separately approved the four exact pending Active Choices scripts. Verified each against the locally generated script and controller ID, approved and checked removal from pending. Confirmed B2B radio selected, all three choices and live reactive form callbacks: 13/4/14 version selectors, correct primary and 12/3/13 master defaults, no GitLab errors. No application deployment or merge.

## Jenkins pre-merge C2C smoke test (2026-12-22)

The user approved one test deployment to dev-devops-885. [Deploy dev 2](https://build.youdo.sg/job/Deploy%20dev/2/) replayed build 1 after comparing the main script and both loaded catalogs against 64afe2b. Only the replay selected C2C, logreader MR 42 and helm-charts branch DevOps-885-mssql-pvc (569aeed). LogReader checked out baf793c. No ref change or merge. Jenkins used master dependencies DocValidation, Fns and SMS. The namespace has an 8-day TTL. The 20Gi claim data-mssql-0 bound on csi-ceph-ssd-ms1. Cinder reported creating before automatic attachment succeeded. Seed init exited 0. Read-only SQL check via temporary localhost port-forward confirmed YouDoLogsExceptions ONLINE and SELECT access to dbo.Exceptions with the dev/mssql credentials. No rows read. The forwarding process stopped. The LogReader ingress redirected to login (200). UI authentication was not attempted.

Replay 2 SUCCESS in 234 seconds. 15 pods Ready, six migration pods Succeeded, zero container restarts. Fns /health, DocValidation /hc and SMS /_/heartbeat HTTP 200. Published ingress and environment artifacts. Stand left running. Fns and DocValidation still read dev/logreader for Exceptional, unlike LogReader which reads dev/mssql. This test does not establish local exception delivery. No restart or persistence test. Ordinary Jenkins checkout still uses helm-charts master.

## Exceptional service MRs (2026-12-25)

The user chose direct devops/dev.yml edits in Fns and DocValidation instead of a Jenkins override and approved both reviewed diffs with `Да, опубликовать оба MR`. Original and final scope identical. Each staged diff replaced only dev/logreader with dev/mssql, preserving Exceptional: LogreaderConnectionString. Both commits matched the staged patches. Branch DevOps-885-mssql-logging from origin/master (Fns 7e819e8, DocValidation 0c48a6c). Subject `use dev mssql for exceptional logging`, title prefixed with DevOps-885. Original and final bodies and approval snapshots retained under ~/ai-data/gitlab-workflow/DevOps-885/{Fns,docvalidation} (32 KiB total, publication evidence). No corrections.

- [Fns !112](https://gitlab.youdo.sg/youdo/microservices/Fns/-/merge_requests/112) 150f815feea4e9f8c110799acd4b2745270ca1e3, pipeline 147064 running at verification.
- [DocValidation !155](https://gitlab.youdo.sg/youdo/microservices/docvalidation/-/merge_requests/155) dcd5e2a8bc7de77c793621e53c0d7af75018952c, pipeline 147065 running at verification.

Both Ready MRs verified against master including body and SHA. Clean checkouts. git diff --check, helm lint and template passed for both, including all six deployments. MR deploy jobs manual. Production automated on master. No merge or deployment. On December 25 the user accepted missing Fns and DocValidation Exceptional logs on B2B-only stands. No local MSSQL, logging fallback or MR revision is required for this purpose. Live settings unchanged.

### User merges verified on 2026-12-25

The user merged both MRs. GitLab and fetched master agree on Fns !112 a2b75ca and DocValidation !155 e6e7a33. Both MR pipelines passed. Both master files now map Exceptional to LogreaderConnectionString at dev/mssql. Fns master pipeline 147066 and downstream production pipeline succeeded. DocValidation master pipeline 147068 was running at first check, production trigger created. No dev deployment authorized by the merge report. Verify both services on C2C after an approved redeployment, including existing releases. B2B-only missing logs remain accepted.

## Candidates before monolith deployment (2026-12-25)

Read-only source assessment, no rollout decision or runtime test. None of the twelve main applications had devops/dev.yml on master. Nomad deployment metadata alone does not establish a runtime dependency.

- FeatureToggle 2d8d141 FeatureController and BadgeKeeper 86cba42 UserBadgeService can exercise independent database operations. Prepare PostgreSQL migrations and service configuration. BadgeKeeper remains required.
- Cerberus2 b87d826 requires Orleans, PostgreSQL and RabbitMQ. Independent API checks are possible but ban.execution.command needs the Users.Service handler for completion. Attribution 023cf90 ChannelController can exercise channel CRUD. UserActionService/Program.cs consumes user.created, task.created and taskoffer.created from youdo.events. End-to-end processing needs events.
- Content 9ad6036 Startup.cs registers SQL data repositories and storage. Check YouDo schema and S3 before including it. Static ce1bc99d32 SsrApi.ts uses ssr. Asset delivery can be tested separately.
- Socket ServerApi.ts requires chat authentication. Broadcast ChatService, BruteForcingDetector UserDeviceService, AntiFraud BannedObjectHandler, UserInsurance IYouDoApi and Escrow CallbackService use the monolith for specific features. This does not prove a startup failure.

## PostgreSQL initialization for four C2C services (2026-12-25)

Read-only source review. Standard Nomad test deployment in automation-test-yandex 668f79b playbooks/deploy/docker/deploy_microservices.yml:155–198 creates missing PostgreSQL databases. Cloning a named application template requires both recreate_db=true and db_template_name. None of the four uses such a clone by default.

| Service | Nomad test | Migration content |
| --- | --- | --- |
| featuretoggle 2d8d141 | featuretoggle-<stand> preserved, recreate_db=false disables the named featuretoggle template | Pre creates feature tables. No default feature set found in migrations. |
| badgekeeper 86cba42 | badgekeeper-<stand> recreated empty | Pre creates badge tables and inserts badge and assignment data. |
| cerberus2 b87d826 | Dedicated cerberus2.yml:29–41 recreates Cerberus_<stand> empty | Nomad invokes Pre and Post. Initial Pre includes Orleans main, clustering and reminders. Only Pre tags found. |
| attribution 023cf90 | attribution-<stand> recreated empty | Pre creates tables and seeds reference data. Post removes renamed columns. |

Helm microservice chart aa956e8 uses PostgreSQL 16, POSTGRES_DB and a PVC, with migration jobs receiving M_TAG and CON_STR. Empty initialization is a candidate for all four. An upgrade reuses data by default, unlike normal Nomad resets for three services. No reset policy change approved. Migration execution on a fresh PostgreSQL 16 database and required test data remain unverified under the existing rollout item.

## FeatureToggle initial data (2026-12-25)

The user requires populated flags for new C2C stands. A read-only test5 GET /api/v1/features returned 216 distinct keys. The scope=youdo filter returned 207 flags, 118 enabled. Other scopes were mindbox (7) and escrow.walletone (2). FeatureStateDto exposes key, enabled, scope and description. FeatureController.Add returns 409 on an existing key. FeatureRepository.AddAsync creates local history in the same transaction. Proposed baseline and loading method are pending, with no data exported or written. Include verification of initial flags in the existing DevOps-885 rollout.

## PostgreSQL template usage (2026-12-25)

Among 38 locally registered service configurations inspected, three declare db_template_name. GitLab master confirmed DocValidation e6e7a33 uses DocValidation on ordinary Nomad tests. GitLab jobs 3412709, 3411720 and 3411706 on December 24 executed the template SQL with changed=true and rc=0. Kubernetes dev values instead use PostgreSQL and migrations. Legacy youdo.form 2da1cf9 declares Forms and is excluded from rollout. FeatureToggle 2d8d141 disables recreation. Separately, current Jenkins dynamic_deploy config references automation-test-yandex playbooks/deploy/db/recreate_db_postgres_monolith.yml in Restore. It clones YouDoSoul, YouDoMessages, Seo and Kraghag, and creates PremoderationMachine empty. No external writes or live data comparison.

## Status

On 2026-12-25 the user resumed diagnostics and approved one LogReader login. VK namespace dev-devops-885 was Active, refreshed 2026-12-21T23:02:45Z with 8d TTL (expiry 2026-12-30 02:02:45 MSK). All 15 pods Ready with zero restarts. data-mssql-0 Bound 20Gi. Fns, DocValidation, SMS probes and LogReader login page HTTP 200. All three reviews below remain open at 569aeeda, baf793c7 and b4ed3a71 respectively. No deployment, TTL change, restart or test write. Local forwards stopped. [Central backlog](../../../../TODO.md) retains DevOps-885.

Live pod envFrom and synced VaultStaticSecret mappings confirmed that Fns and DocValidation API, scheduler and service use dev/logreader. In-memory comparison confirmed both Exceptional targets share a server distinct from the LogReader dev/mssql target mssql,1433. Database names match. Authenticated LogReader index returned HTTP 200 and Empty. SELECT COUNT_BIG(*) from local YouDoLogsExceptions.dbo.Exceptions returned zero. No test exception generated. A local Helm render with Fns 7e819e85 and DocValidation 0c48a6cf confirmed that overriding only the matching secrets index path to dev/mssql preserves the Exceptional mapping and the Fns project secret. B2B without the override retains dev/logreader. This is a simulation only. Existing releases may be skipped on mode changes, so verify that both services are upgraded when switching to local logging. No approval for external changes remains.

[Replay 2](https://build.youdo.sg/job/Deploy%20dev/2/) verified only the four-service C2C pilot, including SQL read access and HTTP checks. The regular job still reads Helm master. Preserve the existing test job. Jenkins branch DevOps-885-deploy-dev is published without an MR by request. The last observed open reviews were [Helm !9](https://gitlab.youdo.sg/sysadmins/helm-charts/-/merge_requests/9), [LogReader !42](https://gitlab.youdo.sg/youdo/microservices/YouDo.Web.LogReader/-/merge_requests/42) and [CI templates !121](https://gitlab.youdo.sg/sysadmins/devops-tools/gitlab-ci-templates/-/merge_requests/121). No merge or tracker update performed.

### Resumption order

1. Checked the namespace, TTL, PVC and MR state on December 25. Recheck before deployment. If expired, obtain approval for a new stand before runtime checks.
2. Diagnostics complete on December 25. After approved deployment of the service changes, check Fns and DocValidation Exceptional routing to the local C2C SQL database. Missing logs from these services are acceptable on B2B-only stands. Verify delivery through the authenticated LogReader UI.
3. With approval, verify that a known test record survives replacement of mssql-0 on the same PVC. The first run verified initialization only.
4. After the corresponding reviews and separate merge approvals, verify normal Jenkins and GitLab deployment without Replay, including combined mode, repeat deployment and B2B regression.
5. Continue Elasticsearch 6.8.23 with prepared indexes, S3, DNS and TLS, remaining application values and catalog entries, then web and Android regression. Verify Kafka and Consul needs before provisioning. Working set beyond the four pilot entries: youdo, youdo-static, youdo-content, cerberus2, featuretoggle, bruteforcingdetector, antifraud2, socketChat, broadcast, badgekeeper, userinsurance, escrow-tinkoff and attribution. Full regression dependencies remain unverified.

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
