---
system: dev-deployment
status: verified
checked: 2026-12-17
tags: [b2b, ephemeral-dev, jenkins, gitlab-ci, helm, kubernetes, yandex-dev, roadmap]
---
# B2B dev deployment: authoritative system map and roadmap

## Summary

The shared Terraform module `infra-tf/modules/k8s-ttl-controller` supplies Helm resources for `vk-test`, its only remaining caller. [DevOps-950 controller check](../../log/2026-12-23-dev-deployment-devops-950-business-web-oom.md#vk-test-only-revision) records the vk-test-only override merged and applied via infra-tf MR 240 on December 25 (128Mi request, 512Mi limit, one ready replica). The user reported merging business MR 4076. Deployment was not checked. [Separate dev removal](../../log/2026-12-23-dev-deployment-devops-950-business-web-oom.md#separate-dev-removal) merged into master at `28b670c` via [MR 241](https://gitlab.youdo.sg/sysadmins/infra-tf/-/merge_requests/241) with Consul state preserved. [DevOps-950 closed as Fixed](../../log/2026-12-23-dev-deployment-devops-950-business-web-oom.md#closure-on-2026-12-25).

On 2026-12-23, [DevOps-950](../../log/2026-12-23-dev-deployment-devops-950-business-web-oom.md) traced HTTP 503 on `dev-site-26272` to gaps in availability of the sole `business-web` replica. Kubernetes reported `OOMKilled` at a 256Mi limit on the last restart.

The [December 15 Doc Generator rollout](../../log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#b2b-rollout-on-six-remaining-stands-2026-12-15) switched all seven active Nomad Business stands to the shared generator. All 42 endpoints were verified in running allocations. The test12 pilot confirmed two act PDF responses and a [manual DOCX check](../../log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#manual-docx-verification-2026-12-15) passed. The [VK test Nomad generator was stopped](../../log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#legacy-b2b-generator-stopped-2026-12-15) and its routes were removed. The public-test job remains available separately.

[December 15 check](../../log/2026-12-15-knowledge-base-todo-relevance.md). Business master includes the public mock login redirect template and ingress. VK has a Ready TTL controller and the Jenkins namespace carries an eight-day TTL. The generator is shared. The earlier memory check only verified deployed values.

On 2026-12-11, a live Kubernetes read in VK confirmed all 18 DevOps-884 application releases in `dev-single`. All 23 Deployments and five StatefulSets reported their desired Ready replicas. This covers Kubernetes readiness. The [DevOps-931 cutover log](../../log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md) records consumer changes separately.

For DevOps-931, the Mailer publisher switch is verified on [all 12 active VK C2C stands](../../log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#deploy-the-mailer-rabbitmq-host-switch-on-the-remaining-eleven-c2c-stands-2026-12-16), and [14 legacy VK Nomad jobs were stopped](../../log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#stop-fourteen-legacy-vk-nomad-jobs-2026-12-16). The user accepted regression for this cutover and will investigate issues if they arise. The AutoTest agent cannot reach the Mailer PostgreSQL ClusterIP. QA will move Mailer status tests to the API, and the Jenkins database access proposal is closed. The remaining DevOps-931 work is to disable CI/CD redeployment of the legacy jobs. [December 17 closeout decision](../../log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#current-closeout-decision-2026-12-17).

### Singleton test services

On December 17 the user confirmed that singleton test services absent from VK test Nomad do not need to be recreated there. Deploy new singleton test services directly to Kubernetes. This decision applies to singleton test delivery in VK. [DevOps-931 deployment decision](../../log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#vk-singleton-test-deployment-decision-2026-12-17).

[DevOps-885 C2C catalog proposal](../../log/2026-11-26-dev-deployment-devops-885-c2c-service-catalog.md) uses the live VK Nomad inventory for test through test7. The proposal includes fifteen C2C applications and reuses four entries in the upstream B2B Jenkins catalog. On December 22 the user confirmed that `badgekeeper` is required for C2C tests (YD-7994). The user also proposed per-stand diagnostics with `logreader` for DevOps-885. On December 22 the user chose a separate `Deploy dev` job and `pipelines/deploy-dev.Jenkinsfile`. Preserve the existing `test` job and B2B pipeline. Branch commit d2d645d uses the initial C2C catalog (docvalidation, fns, youdo-sms-service, logreader). LogReader lacks devops/dev.yml on master. [LogReader MR !42](https://gitlab.youdo.sg/youdo/microservices/YouDo.Web.LogReader/-/merge_requests/42) adds a manual deploy via Deploy dev. Its values on DevOps-885-logreader-dev reference USER and PASSWORD at secret/dev/projects/logreader and LogreaderConnectionString at secret/dev/mssql. Both VK test Vault paths were created and verified on December 22. The first test of mssql,1433 succeeded in dev-devops-885 via [Deploy dev Replay 2](https://build.youdo.sg/job/Deploy%20dev/2/) with unmerged Helm and LogReader branches. SQL read access and all four HTTP probes passed. On December 25 live Fns and DocValidation used dev/logreader for exceptions on a different SQL server. The authenticated LogReader view and local exception table were empty. The switch merged on December 25 in [Fns !112](https://gitlab.youdo.sg/youdo/microservices/Fns/-/merge_requests/112) and [DocValidation !155](https://gitlab.youdo.sg/youdo/microservices/docvalidation/-/merge_requests/155) targets local MSSQL. On December 25 the user accepted missing Exceptional logs from these two services on B2B-only stands without local MSSQL. See the [pilot diagnostics](../../log/2026-11-26-dev-deployment-devops-885-c2c-service-catalog.md#status). Reuse the weekly Nomad mssql_preseed image. Applications run their own migration images as for PostgreSQL. [Helm MR !9](https://gitlab.youdo.sg/sysadmins/helm-charts/-/merge_requests/9) adds opt-in mssql.enabled with a 20Gi csi-ceph-ssd-ms1 PVC per namespace. The init container seeds the claim once. Namespace deletion removes the disk. Deploy dev branch 64afe2b enables MSSQL for C2C and combined mode once the chart reaches master. Build 1 refreshed the form only. B2B defaults to 13 services, C2C has 4, combined 14. [CI template MR !121](https://gitlab.youdo.sg/sysadmins/devops-tools/gitlab-ci-templates/-/merge_requests/121) adds DEV_DEPLOY_TYPE for all three choices. The user chose dev/mssql for shared C2C SQL configuration. See the [pre-monolith dependency assessment](../../log/2026-11-26-dev-deployment-devops-885-c2c-service-catalog.md#candidates-before-monolith-deployment-2026-12-25) for independent API checks and event dependencies. [PostgreSQL initialization](../../log/2026-11-26-dev-deployment-devops-885-c2c-service-catalog.md#postgresql-initialization-for-four-c2c-services-2026-12-25) covers the four candidates and reset behavior. See [PostgreSQL template usage](../../log/2026-11-26-dev-deployment-devops-885-c2c-service-catalog.md#postgresql-template-usage-2026-12-25) for DocValidation and monolith Restore. New C2C stands require [initial FeatureToggle flags](../../log/2026-11-26-dev-deployment-devops-885-c2c-service-catalog.md#featuretoggle-initial-data-2026-12-25).

DevOps-884 now plans 18 shared applications in permanent namespace `dev-single`. On November 26 the generator ran as one Ready replica in `dev-single`. Jenkins build 214 used the shared endpoint and its B2B namespace contained no generator workload. All three cutover MRs merged. End-to-end document generation was waived. [Stand verification](../../log/2026-11-19-dev-deployment-devops-884-all-services-plan.md#business-mr-dev-deployment-observed), [merge verification](../../log/2026-11-19-dev-deployment-devops-884-all-services-plan.md#youtrack-doc-generator-cutover-proposal). Fifteen shared releases were Ready on 2026-11-24 after daily-compilations became the first Data rollout. `ai-qa` remains in `dev-ai-qa`; MR !4 moved image publication to Nexus, and master deployment of `master-41` was verified on 2026-11-26. [Current assessment](../../log/2026-11-19-dev-deployment-devops-884-all-services-plan.md).

DevOps-884 shared Helm deployments currently target VK through group `KUBECONFIG_DEV`. The first TaskQualityControl install failed when the Nexus pull host was absent. The `sysadmins` group now supplies it, and the fresh pipeline 143937 deployed successfully. [Verified failure and access](../../log/2026-11-19-dev-deployment-devops-884-all-services-plan.md#taskqualitycontrol-dev-image-failure-confirmed-in-vk-2026-11-23).

- What: B2B ephemeral dev deployment. A service MR pipeline deploys the service plus its catalog dependencies into a task-named namespace (`dev-devops-689` style) in the VK dev cluster, then can run post-deploy autotests. VK placement was verified for Jenkins-created B2B stand `dev-site-26070` on 2026-11-26. YouTrack article DevOps-A-50. This is the authoritative note; component notes (`gitlab-ci-deploy-dev.md`, `jenkins-deploy-dev-b2b.md`, `helm-charts.md`) are history.
- Flow: service pipeline builds images (Nexus) -> manual `1 deploy dev` -> `gitlab-ci-templates` `v3/.deploy-dev.yml` -> Jenkins job `test` (`jenkins-pipelines`, `deploy-dev-b2b.Jenkinsfile`, pinned to `node('AutoTest')`) -> `helm-charts` (`ephemeral-namespace`, `microservice`) with each service's `devops/dev.yml` and a generated routing overlay -> `generated/deploy-dev.env` back to GitLab -> `2 extend dev` / `3 delete dev`.
- Catalog at build 145: 13 Jenkins services, all active (Jenkins `master` `10ef2517` removed the pilot `allowed_services`); fresh full-catalog deploy proven by Jenkins build `145` (GitLab job `3100718`); nine service repos have `devops/dev.yml` plus the CI include in `master`. Repeat, lifecycle, `fns`-primary and negative cases are operator-verified without job IDs.
- Post-deploy autotests: Tochka (pipeline `137961`), Billing (`137991`/`137992`) and TKB (`138093`) runtime-proven; Tochka/TKB/Billing autotest support merged to `master` 2026-09-29, youdo.business pending; old-ReplicaSet fix verified by build `158`, 512Mi/1Gi consumed (build `155`); test failures are masked by `ignoreFailures=true`/`allow_failure`. Details in `post-deploy-autotests.md`.
- Naming: task ID (`Site-`, `DevOps-`, `AP-`) from MR title/branch, else branch slug; primary `master` forbidden; primary always upgraded, existing dependents skipped; lifecycle jobs guard with `createdBy`, environment and `jenkinsJobId`.
- Known problems: no Jenkins lock on final namespace (collision proven 2026-09-29, Jenkins `166`); no automatic HTTP health smoke in Jenkins; `k8s-ttl-controller` installed 2026-10-07 as a safety net (DevOps-886, infra-tf `1f5f6c4`, watches only namespaces; TTL = GitLab auto-stop + 1 day: deploy `8d`, `2 update ttl dev` `6d`, verified by pipeline `140403`; [log](../../log/2026-10-07-dev-deployment-devops-886-ttl-controller.md)) (before controller installation, GitLab auto-stop expiry was verified on September 14 by job `3120803`); memory OOMs (Billing webapp, TKB `mock-api`/`worker-mock`, fixes via 512Mi/1Gi limits; TKB fix `aa4d083` deployed by job `3120801` on 2026-09-07, same 2 test failures); Jenkins agent lacked `python3` (pinned to `AutoTest`); no chart schema tests; Jenkins job still named `test`; local kubeconfig permissions `0664`.
- Read `Current status` for dated runtime evidence (newest first, long); `End-to-end delivery path` and `Naming and lifecycle contract` for design; `Routing model` for `routing.env`; `Kubernetes and shared infrastructure` for cluster and Jenkins prerequisites.
- Read `Repositories and ownership` for local paths; `Service catalog and rollout state` and `dev.yml freshness audit` for per-service status (project IDs); `Verified runtime history` for pilot and two-service runs.
- Read `Known gaps and risks` and `Rollout plan` (Phases 0-4) for open work; `Basic diagnostics` for kubectl/helm commands and the failure investigation order; `Related log entries` for detail. Never store secrets or kubeconfig contents.
- Stale: none unresolved. 2026-09-30: build `145` revision `2eafc2ee` ("fix for gitlab ci", Groovy tests) is the direct successor of `10ef2517` on `jenkins-pipelines` `master`, so the full-catalog change was included. The body `Last verified` is 2026-09-07; later facts come from `~/ai/TODO.md` Done.

Last verified: 2026-09-07  
YouTrack: [DevOps-A-50](https://youtrack.youdo.com/youtrack/articles/DevOps-A-50/Dev-deployment)

Post-deploy autotest status and migration plan: `~/ai/current/knowledge/systems/dev-deployment/post-deploy-autotests.md`. The Tochka Kubernetes pilot is runtime-proven. Jenkins old-ReplicaSet handling and both dependency memory changes are merged to `master`; their runtime verification is intentionally deferred to the next service onboarded to post-deploy autotests (superseded 2026-09-04: see `Current status`, Billing build `158` verified the old-ReplicaSet fix and build `155` proved the 512Mi/1Gi declarations are consumed; load sufficiency for doc-generator/automation-web is still open in TODO). The rollout strategy is to prepare autotest support across all selected projects on feature branches first, then merge the coordinated set together (done 2026-09-29: Tochka/TKB/Billing test projects and services merged to `master`, per TODO Done). QA-owned tag selection, failure propagation, credential fallback, and retry behavior remain intentionally outside the pilot.

TKB post-deploy autotest support is runtime-proven for an initial deployment. Pipeline `138093` at service commit `6b24286` used Jenkins build `159`, created `dev-devops-832`, deployed TKB as primary with all catalog dependencies, and automatically started smoke job `3120789`; regression job `3120790` was also run manually. The new `mock-webapp`, `worker-mock`, and `b2bautomation` task endpoints all return HTTP 200, both TKB pods are Ready with zero restarts, and Kubernetes has no Warning events. Both suites executed 183 Gradle tests with the same two failures; GitLab imported 174 cases with 172 passed and 2 failed. Failures are masked by `ignoreFailures=true`/`allow_failure` and are tied to incoming-payment status/data behavior rather than endpoint connectivity. TKB `mock-api` sampled at 256388Ki and `worker-mock` at 180880Ki against 256Mi limits. Commit `aa4d083` raises both workloads to 512Mi request / 1Gi limit; MR pipeline `138096` built and tested it successfully and is waiting for manual deploy job `3120801`. Runtime resource verification, repeat-deploy, and cleanup evidence remain pending. (superseded 2026-09-29: job `3120801` deployed on 2026-09-07, smoke `3120883` / regression `3120884` 172/174 each with the same 2 failures, peak memory not recorded; `auto_stop_in` cleanup by job `3120803` on 2026-09-14; TKB repeat deploy Jenkins `169` done; see TODO Done.)

This is the authoritative local knowledge source for the B2B ephemeral development deployment system. Narrower notes (`gitlab-ci-deploy-dev.md`, `jenkins-deploy-dev-b2b.md`, and `helm-charts.md` in this directory, plus the helm-charts log entries under `~/ai/current/knowledge/log/`) are implementation history and should not be used to determine current rollout status without checking this file.

## Purpose

Deploy a B2B service under development, together with its catalog dependencies, into an ephemeral task-specific Kubernetes namespace in the VK dev cluster, driven from a GitLab merge-request pipeline through a Jenkins job and shared Helm charts, and run the service's existing autotests against that environment.

## Current status

### KYC catalog onboarding plan (2026-11-17)

KYC project630 supplies dev values and the CI bridge. Four KYC fields were copied into secret/dev/projects/kyc with user approval and exact readback verification; original fields retained pending cutover. Dedicated dev path published as KYC MR4/86db5c8; catalog entry youdo-kyc/project630 published as Jenkins MR3/135e951. Both publications verified. Jenkins MR3 merged9e60d3e; User confirmed KYC MR4 merged on2026-11-17 (no new API audit); it includes7a00265 adding internal API ingress youdo-kyc-api-int.dev.youdo.corp plus aligned documentation; Helm render/agent lint passed, CI143321SUCCESS; user deploy3305096/Jenkins209SUCCESS, migrationsCompleted and three apps+PG1/1/0restarts in rollout log. Independent internal/external API and worker liveness/readiness allHTTP200 on2026-11-17. First KYC-primary deploy3304994/Jenkins208 SUCCESS: pre-migration Completed, three apps and PostgreSQL Ready/restarts0 in build log. Initial external api-ext health301 was resolved after user applied dedicated nginx vhost; all3endpoints nowHTTP200. Repeat deployment verified. User cancelled extend/delete verification and old-source Vault key cleanup on2026-11-17; do not resume those optional steps. User confirmed nginx MR1399merged; production HCL and later production route verification are deferred in central TODO. Groovy deployment-set tests and Helm render passed. The new entry expands every full-catalog deployment after merge. See [task evidence](../../log/2026-11-17-dev-deployment-devops-923-kyc-plan.md); remaining acceptance and cleanup tracked in central TODO.

### VK Kubernetes access for BuildAPI (2026-10-14)

- Jenkins2006 duration analysis2026-10-20: wall267min, test phase263min, effective test concurrency~11.45/12. Browser-start sample median0.828s; API response durations consume66%of60passed sample time. Same max-offer test API sum953s/370calls vs Yandex K8s165s/369calls; registration/signin medians~8–10s. Underlying API latency cause unisolated. [Analysis](../../log/2026-10-20-web-autotests-jenkins-2006-duration-api-latency.md).

- Live check2026-10-20 14:16:49UTC during Jenkins two/2007: autoscaler Healthy/4Ready/min3/max10; Chrome13/13Ready, Grid ready,3busy/13slots, queue0. Chrome-triggered3->4 at14:08:43 succeeded, worker Ready14:12:54. [Evidence](../../log/2026-10-20-web-autotests-jenkins-2007-live-autoscaler-selenium.md).

- Build-window autoscaling verified2026-10-20: Jenkins web two/2006 ran09:37:39–14:04:38UTC. Chrome triggered workers3->4 at13:51:25, new node registered13:56:30, autoscaler scale-down14:01:22 and removal14:02:31. Full-window metrics returned no samples; shared demand is not uniquely attributable to this build. [Evidence](../../log/2026-10-20-web-autotests-jenkins-2006-k8s-autoscaling.md).

- Evening scaling 2026-10-19 20:17 UTC: six Ready workers, min3/max10. Selenium HPA reached16Chrome replicas; pending Chrome pods directly triggered3->4 at20:04UTC,4->5 at20:06:50,5->6 at20:09:20 due CPU/memory requests. Chrome later8Ready; autoscaler has3scale-down candidates. One old worker CPU99%/RAM97%, others substantially lower; no configuration changes. Historical timeout cause remains unresolved. [Evidence](../../log/2026-10-19-vk-cloud-k8s-six-workers-selenium.md).

- Scaling outcome 2026-10-19 12:11 UTC: manual minimum increase succeeded; min3/target3/max10 and3Ready workers, including new workers-2 at10.18.26.125. Autoscaler Running/Healthy. Raw managed autoscaler logs remain unavailable; A subsequent Selenium run successfully triggered3->4workers; all12Chrome pods became Ready by12:21:57UTC ([observation](../../log/2026-10-19-jenkins-selenium-vk-scale-observation.md)). [Evidence](../../log/2026-10-19-vk-cloud-k8s-manual-minimum-scale-check.md).

BuildAPI recovery now targets existing `vk-ms1-k8s-test`, API `https://10.18.26.57:6443`, separately from the historical Yandex B2B pipeline described below. Two workers and required Traefik/VSO platform deployments are ready. Terraform CI identity from `vkcloud-tf` project 625 has working cluster reads; private exec kubeconfig was prepared and tested. This does not imply B2B workloads or BuildAPI have been deployed. Corrected master-based kubectl image pipeline 140923 and scoped project-77 `KUBECONFIG_DEV` file upload are verified. BuildAPI MR !39 merged after explicitly approved removal of legacy Nomad/Terraform CI; master lint/kustomize/build passed. Four VK manifest changes passed client dry-run, while manifest publication and backend apply were explicitly approved on October 15. User requires existing Nomad token reuse: corrected backend helper performs Vault writes only, no Nomad ACL/token writes. Approved Vault-only apply passed and four-manifest MR !40 passed pipeline 140931 and merged as master `9531d9ef`. Tag `0.5.13` created on master; release pipeline 140932 and manual deployment 3226672 passed. Five workloads/pods are ready, MongoDB PVC Bound, VSO secrets synced, primary `http://buildapi.dev.youdo.corp` HTTP 200, pod Nomad jobs GET 200 and Redis SRV verified. User declined optional VK alias DNS work; existing alias observation is retained, no DNS changes made. Primary route works and BuildAPI recovery is complete. No BuildAPI Kubernetes deployment has occurred. CI image update and approvals are documented in the [BuildAPI access log](../../log/2026-10-14-dev-deployment-devops-898-buildapi-vk-kubeconfig.md).

- On 2026-09-07 TKB pipeline `138093` / deploy job `3120707` / Jenkins build `159` runtime-proved the initial TKB post-deploy path. Automatic smoke `3120789` and manual regression `3120790` reached all three task endpoints and published reports. Each ran 183 tests with two identical incoming-payment failures; GitLab imported 174 with 172 passed and 2 failed. Infrastructure is healthy, but `mock-api` reached roughly 97.8% and `worker-mock` roughly 69% of their 256Mi limits. Published commit `aa4d083` raises both to 512Mi request / 1Gi limit; pipeline `138096` is waiting for manual deploy `3120801` (superseded 2026-09-07/2026-09-29: job `3120801` ran, see TODO Done and `post-deploy-autotests.md`). See `~/ai/current/knowledge/log/2026-09-07-dev-deployment-tkb-pipeline-138093.md`.
- On 2026-09-04 Billing pipeline `137991` / service commit `1b6ed25` runtime-proved the second post-deploy autotest integration. Deploy job `3114239` triggered Jenkins build `155`, which loaded `jenkins-pipelines/master` commit `20b9d78`, created fresh namespace `dev-devops-832`, deployed Billing as primary plus the 12 catalog dependencies, and automatically started `smoke tests` job `3114321`. The job used test image `youdo-business-billing-service-tests:devops-832-dev-autotests`, derived `TARGET_ENV_SUFFIX=-devops-832`, reached the task-specific Billing ingress, and published Allure/JUnit. GitLab reports 545 cases: 542 passed and 3 failed; the job and pipeline are green only because the existing QA suite uses `ignoreFailures=true` and the CI job is allowed to fail. The failures are test/data/application-level, not deployment connectivity failures. `regression tests` job `3114322` remains manual.
- Billing regression job `3114322` was started manually and exposed a confirmed infrastructure resource failure. The Billing webapp hit its 256Mi limit and was `OOMKilled` at 19:29:14 MSK (exit 137, one restart); Traefik consequently returned 502 for the remaining test requests. Gradle recorded 553 tests with 540 failures; GitLab imported 545 with 532 failures and 13 passes. Every imported failure was an expected 200/400 versus actual 502 mismatch. The job remained green because of `ignoreFailures=true`. Raise Billing webapp memory, initially to 512Mi request / 1Gi limit, redeploy, and rerun regression before accepting Billing runtime stability. (superseded 2026-09-04: see the pipeline `137992` / Jenkins build `158` bullet; 512Mi/1Gi deployed, no 502 or OOM.)
- The attempted repeat deployment in pipeline `137992`, GitLab job `3114330`, failed in Jenkins build `156` before the Billing Helm upgrade. Build 156 was scheduled on Jenkins node `Jenkins` (`/data/jenkins/workspace/test`), while successful build 155 ran on `AutoTest`. The Jenkinsfile calls `python3` plus PyYAML in `writeServiceRoutingOverlay`; node `Jenkins` has no `python3`, so the main-service parallel branch exited 127 while reading `devops/dev.yml`. The namespace chart reached revision 2 and existing dependencies were preserved, but Billing application release remained revision 1 on pipeline-137991 image and 256Mi/256Mi. This is a Jenkins agent toolset/label portability defect, not the old-ReplicaSet race. Remove the undeclared Python dependency or make the eligible-node tool contract uniform before retrying. (superseded 2026-09-04: resolved by pinning to `AutoTest` in commit `ae1a125`, next bullets.)
- At operator request, `jenkins-pipelines/master` commit `ae1a125` (`fix node`) pins the pipeline to `node('AutoTest')`; README and the Groovy source-contract test were updated, and tests pass. On 2026-09-04 the agent host `jenkins-agent-test-01` (`10.16.26.23`) was cleaned safely: the unused previous Jenkins-agent Docker image was removed and systemd journal was vacuumed to 200MiB. Root free space increased from 1.1GiB (89% used) to 2.1GiB (78% used); the active agent image/container were not touched. Jenkins retained its stale disk-monitor block, so it was explicitly toggled online after cleanup. API verification then reported `offline=false`, `temporarilyOffline=false`, five executors.
- Pipeline `137992` was successfully recovered on 2026-09-04. Retried deploy job `3114414` triggered Jenkins build `158`, which checked out `jenkins-pipelines` commit `ae1a125`, ran on `AutoTest`, completed the Python/PyYAML routing step, and upgraded only Billing to Helm revision 2. The live Billing webapp is Ready on image `devops-832-dev-autotests-137992`, with 512Mi request / 1Gi limit and zero restarts. Smoke job `3114412` and regression job `3114413` each imported 545 cases: 543 passed and 2 failed. Both failures are the same `GetYouDoBalanceHistoryTest.getYouDoBalanceHistoryWithIncorrectPeriod` assertion (`expected not 0.0, was 0.0`); there are no mass 502 failures or new OOM evidence. The jobs remain green because test failures are ignored/allowed.
- Build 155 also proved that the merged dependency resource declarations are consumed: doc-generator API and automation-web both run at 512Mi request / 1Gi limit with zero restarts/OOM. This Billing suite does not load those endpoints, so it proves rollout/configuration but not their load sufficiency.
- On 2026-09-04 Tochka pipeline `137961` proved the post-deploy autotest chain end-to-end. Successful retry job `3112466` triggered Jenkins build 153, deployed the task environment, and automatically played `smoke tests` job `3112464`. The job validated namespace ownership, used `TARGET_ENV_SUFFIX=-devops-832`, published Allure/JUnit, and reported 603 cases: 587 passed, 16 skipped, no failures/errors. `regression tests` job `3112465` remains manual. Tochka's four workloads ran with 512Mi requests / 1Gi limits and zero restarts/OOM.
- The first attempt in the same pipeline, GitLab job `3112382` / Jenkins build 152, exposed a Jenkins readiness race: after current Deployments rolled out, the extra all-pod phase check failed on an old ReplicaSet pod briefly in `Error` while being deleted. `jenkins-pipelines/master` commit `20b9d78` retries the check six times at five-second intervals, ignores deletion-marked old pods and Job pods, and still fails for persistent non-Running active pods. Runtime verification completed in Billing Jenkins build `158`: an old ReplicaSet pod was `Terminating`, the check ignored it correctly, and the build succeeded.
- Memory changes were merged on 2026-09-04 after the first smoke/regression run. Doc-generator MR 34 merged commit `e9d86aa` through merge commit `bdee550d` and sets API to 512Mi request / 1Gi limit. `youdo.business` MR 3738 merged commit `a41e0a0` through merge commit `b7d1df43` and sets automation-web to 512Mi request / 1Gi limit. At the 18:36 MSK read-only check, the existing `dev-devops-832` namespace had not consumed either commit: doc-generator remained 256Mi/256Mi with three restarts and retained `OOMKilled`, while automation-web remained on the live patch 896Mi/1280Mi with zero restarts. By operator decision, the merged values and Jenkins race fix will be runtime-checked during the next service autotest onboarding rather than through another immediate Tochka run. (superseded 2026-09-04: Billing build `155` proved the resource declarations consumed and build `158` proved the race fix; see the bullets above.)
- A fresh full-catalog deployment is now runtime-proven. GitLab job `3100718` / pipeline `137654` triggered Jenkins build `145`; all 13 Helm releases deployed successfully in `dev-devops-689`, all migrations completed, every workload was Ready with zero restarts, and no Warning events existed at the post-build check.
- On 2026-08-31 the operator reported successful manual verification of full-catalog repeat isolation, extend/delete cleanup, `fns` as primary, rejection of primary `master`, and no-task-ID fallback naming/cleanup. No additional job/build identifiers were supplied, so these are recorded as operator-verified rather than independently trace-correlated evidence.
- (superseded 2026-08-30: see the `10ef2517` bullet below, which removed `allowed_services`.) Jenkins `master` commit `56691cc6` contained the two-service configuration:

  ```groovy
  deployment: [scope: 'all', allowed_services: ['docvalidation', 'fns']]
  ```

- The full `docvalidation`-primary lifecycle was verified with `fns` as the dependent service: initial deploy, repeat deploy, extend, and delete.
- On repeat deploy, `docvalidation` was upgraded while the existing `fns` Helm revision and pods remained unchanged.
- The namespace, application releases, PVC, and PV were removed by the delete job. There were no `dev-*` namespaces left after cleanup.
- Nine service repositories now have both `devops/dev.yml` and the shared `v3/.deploy-dev.yml` include in `master`: `docvalidation`, `fns`, `youdo-notifications`, `youdo-sms-service`, `youdo-business-landings`, `youdo-business-billing-service`, `youdo-business-mobile-id`, `youdo-business-tkb-proxy`, and `youdo-business-tochka-proxy`.
- All nine master values contain no stale `.dev.youdo.local` endpoints and pass fresh `helm lint` plus `helm template` against the current `helm-charts/master`.
- Jenkins `master` commit `10ef2517` removes the pilot `scope`/`allowed_services` model and activates all 13 catalog entries. Build `145` proves the initial full catalog; repeat and lifecycle semantics were subsequently confirmed manually by the operator.
- The first `youdo-business` trigger exposed a service-name boundary defect: GitLab job `3100457` passed `CI_PROJECT_NAME=youdo.business`, while Jenkins expects canonical name `youdo-business`. Jenkins build `140` rejected it before namespace creation. The same mismatch affects `youdo.business.landings`, `youdo.kitcut`, and `youdo.notifications`; see `~/ai/current/knowledge/log/2026-08-30-dev-deployment-deploy-job-3100457-service-name.md`.
- The GitLab bridge now sends `GITLAB_PROJECT_ID`, and Jenkins resolves it through the catalog to the canonical service name. Jenkins build `142` provided runtime proof with `423: youdo.business -> youdo-business`.
- Build `142` failed later because three migration Job names exceeded the Kubernetes 63-character label-value limit: billing service (66), Tochka proxy mock migration (68), and auth service post-migration (64). Ten other releases deployed. See `~/ai/current/knowledge/log/2026-08-30-dev-deployment-jenkins-test-142-migration-job-name-length.md`.
- The migration hook correction is published in `helm-charts/master` commit `4ab8743`; hooks render as `-mpre`, `-mpost`, `-mpre-mock`, and `-mpost-mock`. Jenkins build `145` proved the names at runtime for all catalog services, including the three releases blocked in build `142`.
- The partial build-142 namespace was cleaned and replaced by the successful build-145 environment. The earlier Hangfire distributed-lock error was transient; the repeatable worker failure was a `256Mi` OOM.
- `youdo.business` commit `83b2e24f` persists worker requests/limits at `512Mi`. Build `145` deployed that value; the worker was Ready with zero restarts at verification.
- Configured readiness endpoints on `.dev.youdo.corp` returned HTTP 200. Task-specific `.dev.youdo.sg` hosts continue to resolve to public `178.154.207.53`, but the public test nginx now routes the supported dynamic hostname patterns to dev Traefik `10.16.26.101:80`. The change is merged in `automation-services/master` as `ccd39521` (regexp commit `f18471ca`). On 2026-09-01 all seven generated hosts passed normal public HTTPS checks without forced DNS: TLS verification succeeded, no redirect occurred, and every public response matched direct Traefik. Readiness returned HTTP 200 on `/health` for the five general hosts and `/_/heartbeat` for both auth hosts.
- Ingress reporting is published and runtime-proven. `jenkins-pipelines/master` `8ae44be0` and `gitlab-ci-templates/master` `7ddb8813` were exercised by Jenkins build `147` / GitLab job `3103126`. Jenkins printed and archived all 26 RabbitMQ/service/component URLs and added 26 clickable build-description links; GitLab printed and retained the report and published all links in Environment `456` description via `CI_JOB_TOKEN`. All seven `*.dev.youdo.sg` URLs use HTTPS; the other 19 use HTTP.
- The YouTrack article was updated on 2026-08-28 with the same repository/runtime distinction and the paused-work continuation plan.
- `youdo-business-auth-service`, `youdo-business-doc-generator`, and `youdo-kitcut` are now present on `master` and were runtime-proven as dependencies in build `145`.
- `youdo.business` MR 3567 commit `83b2e24f` contains the current deployment configuration, including removal of stale `bot-web` configuration and the persisted `512Mi` worker limit; build `145` proved it as primary.
- On 2026-09-03 MR 3567 pipeline `137949` at commit `1d3ebc0c` completed successfully. Its `1 deploy dev` job `3111628` triggered Jenkins build `148`, which finished `SUCCESS` and refreshed environment `dev/devops-689-k8s`. The operator reported the fresh deployment as good; an independent public check immediately afterwards returned HTTP 200 from both `https://employee-devops-689.dev.youdo.sg/` and `/health`. This runtime-proves the `devops/dev.yml` environment correction introduced by commit `a067c985` (`Development` → `Staging`) and closes the employee-web HTTP 500 gap. MR 3567 was then merged to `master` as `a4f80388` at 2026-09-03 20:33 MSK. The pipeline's 117 deploy-test/autotest jobs remained manual and therefore do not constitute post-deploy autotest evidence.

## End-to-end delivery path

1. A service GitLab pipeline builds component images and publishes them to Nexus with a branch/pipeline-derived tag.
2. A user manually starts `1 deploy dev` in an MR pipeline.
3. The shared GitLab CI template calls the Jenkins deployment job and passes the service, MR/branch selector, project ID, pipeline/job URLs, and triggering-user audit fields.
4. Jenkins queries GitLab for the selected MR/branch and latest successful/relevant pipeline, derives the image tag, task-based namespace, stable Helm release names, and ordered deployment set.
5. Jenkins checks out `helm-charts/master` and the selected revisions of the service repositories.
6. The `ephemeral-namespace` chart creates the namespace and namespace-local infrastructure: Vault integration, registry secret synchronization, RabbitMQ, Redis, and RabbitMQ management ingress.
7. For every selected service, Jenkins loads `devops/dev.yml`, generates a routing overlay, and applies the `microservice` chart.
8. Jenkins waits for namespace infrastructure, Vault-backed secrets, migration hooks, deployments, and pods, then archives generated routing and `generated/deploy-dev.env`.
9. GitLab imports the Jenkins dotenv artifact and creates the GitLab Environment used by `2 extend dev` and `3 delete dev`.
10. Cleanup is performed by the GitLab environment `on_stop`/delete job. Since 2026-10-07 `k8s-ttl-controller` (infra-tf `dev`) deletes namespaces whose `k8s-ttl-controller.twin.sh/ttl` (from `refreshed-at`) expired, one day after GitLab auto-stop; Jenkins drops an orphan namespace release in `default` before reinstall.

## Naming and lifecycle contract

- Task IDs are extracted case-insensitively from the MR title or branch: `Site-123`, `DevOps-321`, or `AP-435`.
- A task such as `DevOps-689` maps to namespace `dev-devops-689`.
- If no task ID exists, a DNS-safe source-branch slug is used, limited to 63 characters.
- The namespace and release names stay stable across pipelines of the same task, enabling Helm upgrade and PVC reuse.
- `master` is forbidden for the primary service and allowed as the default version for dependencies.
- The primary service is always upgraded. An already installed non-primary application release is skipped; a missing one is installed to recover a partial first deployment.
- GitLab lifecycle jobs validate `createdBy`, environment, and the Jenkins build number before extending or deleting a namespace. A stale pipeline cannot manage an environment refreshed by a newer Jenkins build.
- GitLab `resource_group` serializes one project/ref. Different refs can still derive the same task namespace; Jenkins currently has no lock on the final namespace.

## Routing model

`devops/dev.yml` contains stable fallback addresses and a `routing.env` contract. Jenkins produces a generated values overlay:

- `type: self` points to the current task-specific hostname;
- `type: dependency` points to an ephemeral hostname only when that target service is in the effective deployment set;
- otherwise the stable `*.dev.youdo.corp` endpoint remains in use.

Current explicit routing targets in the two verified service files are:

| Source | Target | Behaviour |
|---|---|---|
| `fns` | `docvalidation` | Ephemeral when both are deployed; stable fallback otherwise. |
| `docvalidation` | `youdo-business` | Stable fallback until `youdo-business` is enabled in the set. |
| `docvalidation` | `cerberus2` | Stable fallback; `cerberus2` is intentionally outside the current Jenkins catalog. |

### ASP.NET Core container listener

Use port `8080` for non-root ASP.NET Core services in dev Kubernetes (user decision,
2026-11-19). Set the actual listener via `ASPNETCORE_URLS` and match the chart
component port and probes. The Kubernetes Service can still expose port `80`.
The same Kestrel bind failure was observed in
[youdo.business dev-107](../../log/2026-06-26-dev-deployment-youdo-business-dev-yml.md#2026-06-26-dev-107-deployment-monitoring)
and [geocoder](../../log/2026-11-19-dev-deployment-devops-884-all-services-plan.md#geocoder-exit-134-root-cause-verified).

## Kubernetes and shared infrastructure

Historical Yandex observation from 2026-08-27, kubeconfig `/home/slnnk/.kube/config-yandex-dev`.

- The Yandex dev cluster has two Ready worker nodes, each with 8 CPU and roughly 48 GiB memory.
- Kubernetes API server version was `1.34.1`.
- Traefik, Vault Agent Injector, Vault Secrets Operator, VictoriaMetrics, and Loki workloads were Ready.
- No ephemeral `dev-*` namespace remained after job `3095886`.
- No `k8s-ttl-controller` workload, resource, or API was found. (superseded 2026-10-07: installed, DevOps-886)
- Local kubeconfig permissions were observed as `0664`; reduce them to `0600` if this file remains a personal credential.
- Local kubectl was 1.29 while the server was 1.34. Lifecycle jobs use the controlled `kubectl:1.34.0` CI image.

### Developer and QA kubectl access (DevOps-883, verified 2026-10-07)

- Shared kubeconfig, no SSO: ServiceAccount `k8s-access/k8s-dev-developer`, long-lived token Secret `k8s-dev-developer-token`, ClusterRole `dev-namespace-lister` (namespaces get/list/watch) in `infra-tf/dev/developer-access.tf`; namespace `k8s-access` in `infra-tf/dev/namespaces.tf`.
- `helm-charts/ephemeral-namespace` (master `7b3b491`) adds RoleBinding `developer-access` -> ClusterRole `edit` and Pod Security `baseline` labels (`enforce`/`warn`/`audit`) to every `dev-*`; takes effect on the next deploy of a namespace.
- Kubeconfig: Vaultwarden `https://vaultwarden.youdo.com`, collection `test_passwords/yandex-test`, item `k8s kubeconfig dev cluster`. Developer instruction and rotation: YouTrack DevOps-A-51 (child of DevOps-A-50).
- Build/check: `~/ai/current/scripts/k8s_dev_developer_kubeconfig.sh build|check`. Rotation: `terraform apply -replace=kubernetes_secret_v1.k8s_dev_developer_token` in `infra-tf/dev`, rebuild, update Vaultwarden.
- Limits: no per-user audit (all actions as the ServiceAccount), revocation only by rotation; `edit` exposes namespace secrets including the registry pull secret. SSO alternative (Pinniped + Keycloak `auth-tech.youdo.com/realms/youdo`) in the DevOps-883 log entry.

The namespace chart creates RabbitMQ and Redis without persistence. The microservice chart can create PostgreSQL as a StatefulSet with a PVC. The PVC persists across Helm upgrades inside the namespace and is deleted with the namespace. `PGDATA` points to a subdirectory to avoid `lost+found` initialization failures.

Leave CPU requests and limits at the chart defaults for dev service components
(user decision, 2026-11-19). Omit both `services[].cpu` and
`services[].cpuLimit` from service values. The current chart defaults for
both are null.

Ephemeral service and PostgreSQL memory requests/limits should normally remain at or below `256Mi`. Current prepared service values do not exceed this cap. (superseded 2026-09-04: the `256Mi` cap caused OOMs; Billing webapp, TKB `mock-api`/`worker-mock`, doc-generator API, automation-web and the `youdo.business` worker now run 512Mi request / 1Gi limit, see `Current status`.)

## Repositories and ownership

| Component | Local repository | Current verified state | Responsibility |
|---|---|---|---|
| Jenkins orchestration | `/home/slnnk/git/jenkins-pipelines` | remote/Jenkins-loaded `master` at `10ef2517` on 2026-08-30, since advanced: `8ae44be0`, `20b9d78` (readiness retry, build `155`), `ae1a125` (pin `AutoTest`, build `158`, 2026-09-04); local checkout may require refresh | All 13 catalog services active; service selection, GitLab lookup, namespace/image resolution, Helm deployment, waits, artifacts. |
| GitLab CI bridge | `/home/slnnk/git/gitlab-ci-templates` | local feature refs stale; remote `master` includes MR 76 at `b8bff9a4`, since advanced: `7ddb8813` (ingress reporting), `DevOps-832-dev-autotests` templates merged `12b72c9`, then `76347cd` (2026-09-29; assuming these TODO Done commits are in this repo) | Manual deploy/extend/delete jobs, Jenkins bridge, dotenv/environment lifecycle and stale-job guards. |
| Shared Helm charts | `/home/slnnk/git/helm-charts` | clean `master`, `4ab8743`; migration short-name fix runtime-proven | Namespace infrastructure and generic application/PostgreSQL deployment contract. |
| CI tool image | `/home/slnnk/git/base-images` | runtime image built from the `kubectl/1.34.0` definition; repo master has since advanced | Helm, kubectl, curl, and jq used by lifecycle jobs. |
| Cluster IaC | `/home/slnnk/git/yandex-tf` | dirty user worktree; do not overwrite | Yandex Kubernetes cluster and surrounding infrastructure. |
| Platform services | `/home/slnnk/git/infra-tf` | user branch with untracked `helm-charts/`; do not overwrite | Vault operator/injector and other cluster platform services. |

Jenkins job prerequisites:

- Pipeline from SCM with lightweight checkout disabled;
- GitLab API token in the configured Jenkins global environment;
- `kubeconfig-dev` Jenkins credential;
- SCM credential for `helm-charts` and service checkouts;
- Active Choices, Script Approval, Hidden Parameter, and Build User Vars support.

The current bridge endpoint is the pilot Jenkins job `https://build.youdo.sg/job/test`; `JENKINS_DEPLOY_DEV_JOB` can override it.

## Service catalog and rollout state

The table records the August catalog. At Jenkins revision `1c9c9f3` the catalog had 13 project IDs and excluded generator project 527. The catalog order is controlled by Jenkins. Dependencies below affect selection and routing, not arbitrary repository checkout order.

| Order | Jenkins service name | GitLab project | Jenkins catalog dependencies | Configuration state (2026-08-28, corrected where noted) |
|---:|---|---:|---|---|
| 1 | `youdo-business` | 423 | `youdo-notifications`, `docvalidation` | MR 3567 commit `1d3ebc0c` includes the persisted `512Mi` worker limit and `Staging` dev identity; build `145` proved the full initial deployment and build `148` proved the corrected employee-web root endpoint. |
| 2 | `youdo-business-auth-service` | 544 | — | `master` configuration, migrations, PostgreSQL, and both web workloads runtime-proven in build `145`. |
| 3 | `youdo-business-billing-service` | 491 | `youdo-business` | `master` configuration, migrations, PostgreSQL, and webapp runtime-proven in build `145`. |
| 4 | `youdo-business-doc-generator` | 527 | — | `master` configuration and API workload runtime-proven in build `145`. |
| 5 | `youdo-business-landings` | 532 | — | `master` configuration and API/web workloads runtime-proven in build `145`. |
| 6 | `youdo-business-mobile-id` | 551 | `youdo-business` | `master` configuration, external image, and mobileid/web workloads runtime-proven in build `145`. |
| 7 | `youdo-business-tkb-proxy` | 535 | `youdo-business` | `master` configuration, migrations, PostgreSQL, mock API, and worker runtime-proven in build `145`. |
| 8 | `youdo-business-tochka-proxy` | 492 | `youdo-business` | Both migration paths, PostgreSQL, and all four workloads runtime-proven from `master` in build `145`. |
| 9 | `youdo-kitcut` | 513 | — | `master` configuration with tracing disabled, migrations, PostgreSQL, API, and web runtime-proven in build `145`. |
| 10 | `youdo-notifications` | 505 | — | `master` migrations, PostgreSQL, webapp, and worker runtime-proven in build `145`. |
| 11 | `youdo-sms-service` | 498 | — | `master` migrations, PostgreSQL, webapp, and worker runtime-proven in build `145`. |
| 12 | `docvalidation` | 223 | `youdo-business` | Runtime-proven in the pilot, two-service lifecycle, and full build `145`; `dev.yml` and CI include are in master. |
| 13 | `fns` | 244 | — | Runtime-proven as non-primary in the two-service lifecycle and full build `145`; primary-service lifecycle was operator-verified on 2026-08-31 (deploy, repeat, extend, delete; no job IDs). |

`youdo-business-tickets` has an untracked local `devops/dev.yml`, but it is not in the approved 13-service Jenkins catalog and is outside the current rollout. Jenkins build `145` provides initial runtime proof for every approved catalog entry; repeat/lifecycle evidence for the full catalog was operator-verified on 2026-08-31 (no job IDs; superseded pending state).

## `dev.yml` freshness audit

Audit updated: 2026-08-28. Remote refs were refreshed before comparison. The nine master-ready files pass `helm lint` and `helm template` against `helm-charts/master`, but that only proves chart compatibility. It does not prove that Vault paths and keys are valid, probes answer successfully, or the service starts with the selected application revision.

| Service | Assessment | Evidence / required action |
|---|---|---|
| `fns` | Master-ready and runtime-proven as non-primary | `dev.yml` and CI include are in master `7e819e8`; component set matches current CI (`api`, `service`, `scheduler`, `migrations`). Primary-service lifecycle operator-verified 2026-08-31 (was pending at the 2026-08-28 audit). |
| `docvalidation` | Master-ready and runtime-proven | `dev.yml` and CI include are in master `a87c447`; component set matches current CI; full lifecycle proven. |
| `youdo-business-auth-service` | Initial runtime proven | Build `145` used `master`; migrations, PostgreSQL, Vault-backed startup, and both web workloads succeeded. |
| `youdo-business-billing-service` | Initial runtime proven | Build `145` used `master`; migrations, PostgreSQL, and webapp succeeded. |
| `youdo-business-doc-generator` | Initial runtime proven | Build `145` used `master`; the API and its image/Vault startup succeeded. |
| `youdo-business-landings` | Initial runtime proven | Build `145` used `master`; both Node.js web and API workloads succeeded. |
| `youdo-business-mobile-id` | Initial runtime proven | Build `145` used `master`; the external mobileid image and web workload started successfully. |
| `youdo-business-tkb-proxy` | Initial runtime proven | Build `145` used `master`; migrations, PostgreSQL, mock API, and worker succeeded. |
| `youdo-business-tochka-proxy` | Initial runtime proven | Build `145` used `master`; normal/mock migration paths, PostgreSQL, and all four workloads succeeded. |
| `youdo-kitcut` | Initial runtime proven | Build `145` used `master`; migrations, PostgreSQL, API, and web succeeded with Jaeger disabled. |
| `youdo-notifications` | Initial runtime proven | Build `145` used `master`; migrations, PostgreSQL, webapp, and worker succeeded. |
| `youdo-sms-service` | Initial runtime proven | Build `145` used `master`; migrations, PostgreSQL, webapp, and worker succeeded. |
| `youdo-business` | Master-ready and primary runtime proven | Build `145` used MR 3567 commit `83b2e24f`; migrations and all seven workloads succeeded, including the worker at `512Mi`. Pipeline `137949` / Jenkins build `148` used commit `1d3ebc0c` and proved the `Staging` correction with HTTP 200 on employee-web `/` and `/health`. MR 3567 was merged to `master` as `a4f80388` on 2026-09-03. |

Cross-service checks from this audit:

- The prepared service/migration component names match current master CI for every service except the stale `youdo-business` definition. `youdo-business-landings` is an intentional special case: its `web` image comes from `.nodejs-build-docker`.
- Every `routing.env.targetService` matches a Jenkins catalog name except `cerberus2`, which is an intentional stable-only fallback outside the catalog.
- The nine master-ready values contain no remaining `.dev.youdo.local` entries; the five previously local-only `.corp` correction sets are now merged.
- All prepared memory limits stay within the established ephemeral `256Mi` cap. (superseded 2026-09-04: several workloads now use 512Mi/1Gi, see `Current status`.)
- Build `145` provides current-pipeline initial runtime evidence for all 13 services. Repeat-upgrade isolation and full-catalog lifecycle cleanup were subsequently confirmed manually by the operator. Public nginx routing and application readiness are runtime-proven for all seven generated `.dev.youdo.sg` ingress hosts.

## Verified runtime history

### Single-service pilot

The earlier `docvalidation` pilot verified creation and repeat upgrade in one stable namespace, preservation of the PostgreSQL PVC and an SQL marker, RabbitMQ/Redis reuse, extend, stale-job protection, complete delete, migrations, Ready workloads, no Warning events, and HTTP 200 from `/hc`.

Key historical identifiers: GitLab pipelines `137262` and `137264`, Jenkins builds `132` and `133`, stale extend job `3087694`, delete job `3087854`.

### Two-service deployment

| Operation | GitLab job | Jenkins / result | Evidence |
|---|---:|---|---|
| Initial deploy | `3095877` | Jenkins build `137` | `docvalidation` deployed from MR 133; dependent `fns` deployed from `master`, pipeline `137459`, tag `master-595`; both healthy and `fns` routed to ephemeral `docvalidation`. |
| Repeat deploy | `3095884` | Jenkins build `138` | `docvalidation` upgraded to the newer image from pipeline `137462`; `fns` Helm revision and pod UIDs remained unchanged. |
| Extend | `3095885` | success | Kubernetes TTL metadata refreshed to five days and GitLab environment auto-stop moved to 2026-09-01. |
| Delete | `3095886` | success | Namespace, application releases, PVC, and PV removed; GitLab environment stopped. |

This historical run proved dependency deployment and skip-existing-dependent behaviour for `docvalidation` as primary. It did not by itself prove `fns` as primary or three-or-more-service ordering; both were covered later by build `145` plus the operator-reported manual checks.

## Known gaps and risks

### Remaining baseline checks

- Attach job/build identifiers if durable trace-level evidence is later needed for the operator-verified repeat, lifecycle, `fns`-primary, and negative scenarios.

### Reliability and safety

- Add a Jenkins lock keyed by the final namespace. GitLab `resource_group` alone cannot serialize different refs that resolve to the same task ID. Collision proven 2026-09-29 (TODO): three services on task DevOps-832 deployed into `dev-devops-832` at once, Jenkins `166` failed with Helm `another operation ... is in progress`, smoke of `164`/`165` rejected by the ownership check.
- Add an HTTP health smoke stage after rollout; Jenkins currently validates Helm, migrations, rollout, and pod phase but does not perform the earlier pilot's `/hc` request automatically.
- Decide whether to install and own a TTL controller. Until then, document GitLab `on_stop` as the only enforced automatic cleanup path.
- Verify a real `auto_stop_in` expiry, not only manual `delete`. Done 2026-09-14: `3 delete dev` job `3120803` fired 7 days after deploy `3120801` and deleted `dev-devops-832`. The remaining decision is TTL-controller ownership.
- Restrict `/home/slnnk/.kube/config-yandex-dev` permissions if appropriate.

### Configuration quality

- Resolved and merged: `employee-devops-689.dev.youdo.sg/` had returned HTTP 500 while `/health` was 200 because `ASPNETCORE_ENVIRONMENT=Development` enabled `UseProxyToSpaDevelopmentServer` and attempted to execute `npm` in the runtime image. Commit `a067c985` changes the shared environment identity in `devops/dev.yml` to `Staging`. Pipeline `137949`, GitLab job `3111628`, and Jenkins build `148` runtime-proved the correction on 2026-09-03; both `/` and `/health` returned HTTP 200. MR 3567 was merged to `master` as `a4f80388`.
- Add `values.schema.json` or equivalent validation and chart template tests for `ephemeral-namespace` and `microservice`.
- Document the source of truth and owner for the external Vault role/policy `dev-ephemeral-deployer`; runtime proves it works, while repository agent notes still describe it as deferred.
- Reconcile or archive stale repo documentation, especially `helm-charts/docs/agents-ephemeral-deploy-plan.md`, `helm-charts/AGENTS.md`, and `helm-charts/docs/ephemeral-namespace-role.md`.
- Rename the Jenkins pilot job `test` after the interface stabilizes and update the CI variable/default endpoint.

### Deferred, non-MVP improvements

- Developer access to namespace-local Redis without distributing a cluster kubeconfig. (superseded 2026-10-07: shared developer kubeconfig with `edit` in `dev-*`, DevOps-883; see `Kubernetes and shared infrastructure`.)
- Optional Adminer or a database catalog/autodiscovery mechanism.
- Removal of old stopped GitLab Environment records created under superseded naming schemes.
- `youdo-business-tickets` onboarding, which requires an explicit catalog decision.

## Rollout plan

### Phase 0 — Freeze the verified baseline

1. Completed by operator manual verification: `fns` as primary through deploy, repeat, extend, and delete.
2. Completed by operator manual verification: negative primary-`master` and no-task-ID branch scenarios, including cleanup.
3. Completed: YouTrack DevOps-A-50 was refreshed on 2026-09-01 with full-catalog, ingress-reporting, public-nginx, and seven-host smoke evidence plus the remaining hardening plan.

Exit criterion: both services can independently be primary, the shared CI include is on permanent refs, and the baseline documentation matches production configuration.

### Phase 1 — Harden the platform before broad rollout

1. Serialize builds by calculated namespace in Jenkins.
2. Add an HTTP smoke check driven by service health configuration.
3. Add chart schema/template regression tests.
4. Decide TTL-controller ownership or formally standardize GitLab-only cleanup; verify one actual auto-stop expiry (expiry verified 2026-09-14, job `3120803`; ownership decision open).
5. Document the Vault deployer role and reduce local kubeconfig permissions.

Exit criterion: concurrent task deployments cannot collide silently, rollout includes application-level health evidence, and cleanup responsibility is explicit.

### Phase 2 — Validate the full active catalog

The staged `allowed_services` rollout was retired by operator decision on 2026-08-30. The prepared Jenkins change treats all 13 `services` entries as active: a fresh namespace installs the full catalog, while a repeat deploy upgrades only the selected primary and preserves existing non-primary releases.

1. Completed: the Jenkins all-services change is published and build `145` loaded `jenkins-pipelines` revision `2eafc2ee`.
2. Completed: build `145` selected the primary MR and `master` for all 12 dependencies, each with a successful image-producing pipeline.
3. Completed: fresh 13-service deployment, migrations, Ready workloads, ingress-level smoke checks, routing artifacts, and public HTTPS routing/readiness for all seven `.dev.youdo.sg` hosts were verified.
4. Completed by operator manual verification: repeat deploy advanced only the selected primary and preserved non-primary releases/pods.
5. Completed by operator manual verification: extend and delete cleanup semantics.
6. Initial-run evidence is in `~/ai/current/knowledge/log/2026-08-31-dev-deployment-deploy-job-3100718-full-catalog-success.md`; later checks have no supplied job/build identifiers.

### Phase 3 — Complete dependency and repeat-deploy proof

Build `145` completed the initial runtime onboarding of auth-service, doc-generator, kitcut, notifications, and `youdo-business` with its full selected catalog. The operator also manually confirmed repeat behavior and `fns` as primary. Remaining work:

1. Verify `youdo-notifications` and `docvalidation` fallback and ephemeral routing independently.
2. Run additional representative non-`youdo-business` primary services if broader per-primary upgrade evidence is desired beyond `fns`.
3. Completed on 2026-09-01: all seven generated `.dev.youdo.sg` hostnames were checked without forced address overrides; public results matched direct Traefik and every configured readiness endpoint returned HTTP 200.

### Phase 4 — Operationalize

1. Rename the Jenkins pilot job and update the shared CI default.
2. Add monitoring/alerting for stale `dev-*` namespaces, failed migrations, unavailable Vault secrets, and expired GitLab environments that still have Kubernetes resources.
3. Define routine cleanup and recovery commands in the operator documentation.
4. Decide separately whether to add `tickets`, Adminer, Redis developer access, and database discovery.

## Basic diagnostics

The active Jenkins B2B stand `dev-site-26070` was found in VK Kubernetes on 2026-11-26 at API `10.18.26.57:6443`. The user confirmed that the earlier `10.16.*` subnet is obsolete for this workflow. Use the existing VK operational kubeconfig and its Keystone helper for read-only diagnostics. [Live stand check](../../log/2026-11-19-dev-deployment-devops-884-all-services-plan.md#doc-generator-reachability-from-b2b-2026-11-26).

```bash
export PATH="$HOME/ai-data/buildapi-vk/bin:$PATH"
kubectl --kubeconfig "$HOME/ai-data/buildapi-vk/kubeconfig-ci.yaml" get ns -l createdBy=jenkins
kubectl --kubeconfig "$HOME/ai-data/buildapi-vk/kubeconfig-ci.yaml" -n <namespace> get pods,deploy,sts,job,svc,ingress,pvc
```

Investigation order for a failed deployment:

1. GitLab `1 deploy dev` trace and linked Jenkins build.
2. Jenkins generated service routing and dotenv artifacts.
3. Helm release status/history and migration hook jobs.
4. Namespace events, Vault resources/secrets, pod descriptions, and logs.
5. Image existence/tag correctness in Nexus and corresponding GitLab service pipeline.

## Documentation maintenance rules

- Update this file after every newly enabled service or platform contract change.
- Separate verified facts from plans; include the verification date and job/build identifiers.
- Update YouTrack after a phase exit rather than after every exploratory edit.
- Preserve service worktrees and unrelated user changes. In particular, do not overwrite dirty `yandex-tf` or `infra-tf` worktrees.
- Never store tokens, kubeconfig contents, Vault values, or other secrets in this document.

## Related documents in this directory

- `post-deploy-autotests.md` — DevOps-832 post-deploy autotest status and design.
- `jenkins-deploy-dev-b2b.md` — Jenkins `deploy-dev-b2b.Jenkinsfile` component note and verified build history.
- `gitlab-ci-deploy-dev.md` — GitLab `v3/.deploy-dev.yml` bridge and lifecycle jobs.
- `helm-charts.md` — historical chart-specific observations (PostgreSQL persistence).

## Related log entries

Newest first, all under `~/ai/current/knowledge/log/`:

- `2026-09-07-dev-deployment-tkb-pipeline-138093.md`
- `2026-09-07-dev-deployment-tkb-autotests-preparation.md`
- `2026-09-04-dev-deployment-devops-832-handoff.md`
- `2026-09-04-dev-deployment-devops-832-billing-autotests-prepared.md`
- `2026-09-04-dev-deployment-jenkins-pod-race.md`
- `2026-09-03-dev-deployment-devops-832-tochka-dev-autotests-prepared.md`
- `2026-09-03-dev-deployment-devops-832-tochka-dev-autotests.md`
- `2026-09-03-dev-deployment-devops-832-mock-worker-probe-failure.md`
- `2026-09-03-dev-deployment-youdo-business-dev-deploy-pipeline-137949.md`
- `2026-09-01-dev-deployment-employee-web-root-500.md`
- `2026-09-01-dev-deployment-ingress-public-smoke.md`
- `2026-08-31-dev-deployment-deploy-job-3100718-full-catalog-success.md`
- `2026-08-30-dev-deployment-jenkins-test-142-migration-job-name-length.md`
- `2026-08-30-dev-deployment-deploy-job-3100457-service-name.md`
- `2026-07-30-dev-deployment-dev-master-node-replacement-db-recovery.md`
- `2026-06-26-dev-deployment-youdo-business-dev-yml.md` and the other `2026-06-*` dev.yml onboarding entries
- `2026-06-18-dev-deployment-service-url-routing.md`
