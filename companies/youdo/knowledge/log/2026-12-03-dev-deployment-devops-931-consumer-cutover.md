---
system: dev-deployment
status: verified
checked: 2026-12-03
tags: []
---
# DevOps-931 shared service consumers and cutover plan

## Rollout decision (2026-12-09)

The user treats the Tinkoff test endpoint failures as a provider-side issue and directed DevOps to continue switching the shared-service consumers to dev-single immediately. The bank's response and successful card binding and payment checks are not prerequisites for switching consumers. The December 3 test results below still leave payment and callback behavior unverified. From the last checkpoint, recheck which Escrow stands still use old endpoints, then prepare their rollout through the established deploy jobs. Continue the other service waves independently of the bank. Verify the new routes and check for remaining consumers before retiring each legacy Nomad job under separate approval.

The user set the Escrow rollout scope to all stands where the service is running in Nomad. The initial live VK Nomad read found twelve jobs with running allocations: test, test1–test7 and test11–test14. Only test7 had both dev-single addresses for web, API and worker. During read-only checks, GitLab [pipeline 144793](https://gitlab.youdo.sg/youdo/microservices/escrow.tinkoff/-/pipelines/144793) on tag 13.8.14 showed jobs 3348475–3348481 already running for test through test6. Their Nomad jobs were absent from the follow-up read at 00:18:23 MSK while deployment was underway. The test7 rerun 3355208 succeeded and its live allocation still used both new addresses. The remaining four jobs 3348486–3348489, respectively test11–test14, were manual. Their existing allocations still used the old router. The standard jobs recreate the stand TinkoffEscrow MSSQL databases and require explicit authorization to play. The agent issued no deployment requests. After deployment, verify live web, API and worker allocations and both new addresses on every stand in scope.

## Escrow rollout verification (2026-12-09)

The user completed deployment. At 00:34:56 MSK GitLab reported success for all twelve stand deploy jobs in pipeline 144793, including the latest test4 and test5 retries. All twelve VK Nomad allocations were healthy. Their 36 running web, API and worker tasks and the current job specs all configured the dev-single router and signing endpoints. The public callback router and private dev router returned HTTP 200 on `/hc`. The dev signing service returned HTTP 200 on its configured `/health` endpoint.

During rollout verification the old `escrow-tinkoff-router` job was still running in VK Nomad. The initial name filter omitted the separately named signing job `tinkoffe2csignservice`. A scan of 330 running job specs found no literal legacy router or signing DNS aliases in the task environment, templates or config. The available router stdout tail had no registration or callback markers and no usable dates. Neither check establishes the absence of traffic across a known interval or covers clients outside Nomad.

## Legacy Tinkoff jobs stopped (2026-12-09)

The user stopped `escrow-tinkoff-router` and `tinkoffe2csignservice`. A subsequent VK Nomad API read verified both jobs `dead`, `Stop=true` and zero running allocations. All twelve stand Escrow jobs remained running. The public callback router, private dev router and dev signing service returned HTTP 200 on their configured health paths after the stop. Payment, card binding and end-to-end bank callback verification remain separate. The next independent migration candidate remains UserInsurance Gotenberg.

## UserInsurance Gotenberg MR proposal

The user requested MR preparation. GitLab confirmed `youdo/vsk/youdo.userinsurance` default branch `master` at `a47d2a9a765a61d873391c34f49a7946b7b6652b`, with no existing DevOps-931 branch or MR. Propose `DevOps-931-userinsurance-gotenberg` from that base in the clean existing checkout. Point test API, scheduler and worker service to `http://userinsurance-gotenberg.dev.youdo.corp` in `devops/config.yml` and remove `deploy-test-gotenberg` from `.gitlab-ci.yml`. The existing Helm deploy and production Gotenberg definitions stay in use. The dev ingress `/health` returned HTTP 200. Repository edits await branch and base approval.

The user approved this branch and base. Created the branch and implemented the two-file patch. GitLab CI Lint passed before and after without warnings; the only listed job removed was `deploy-test-gotenberg`. Six component/environment URL renders passed and all other parsed test settings matched the base. The dev ingress health check again returned 200. Stand-level PDF conversion and public-test connectivity remain unverified. Read-only inspection of the three most recent MR pipelines and CI rules supports automatic image builds, manual test and dev deploy jobs, and no production deployment or release from MR publication. The exact patch, Russian description, commit subject, Ready MR title and bound snapshot are in `~/ai-data/gitlab-workflow/DevOps-931/youdo.userinsurance/`. Publication awaits approval. The index is empty.

The user approved the reviewed publication. Verified the snapshot before staging and matched the full staged and committed diffs byte for byte to the reviewed patch. Pushed `d967ab2d2a6b3e6737c41bd7bd483e00861f3add` and opened Ready [UserInsurance !78](https://gitlab.youdo.sg/youdo/vsk/youdo.userinsurance/-/merge_requests/78). Independent readback verified branch, target, SHA, title and exact description, with the intended assignee, squash off and source branch removal on merge. [MR pipeline 145067](https://gitlab.youdo.sg/youdo/vsk/youdo.userinsurance/-/pipelines/145067) was running. The checkout is clean. The next decision is merge after CI and review. Deployment and stand acceptance remain part of the existing DevOps-931 backlog item.

At 00:50 MSK on December 9, VK Nomad readback showed twelve running UserInsurance stands: test, test1–test7 and test11–test14. All 36 running API, scheduler and worker tasks still used `http://userinsurance-gotenberg.vk-test.youdo.local`. The shared legacy converter was also running. GitLab then confirmed !78 merged at `5e75a5d7c678d5a060edb703226da17f643dc742` and MR pipeline success. Tag `0.0.71` points to that merge commit. In [release pipeline 145068](https://gitlab.youdo.sg/youdo/vsk/youdo.userinsurance/-/pipelines/145068) the twelve matching stand deploy jobs 3359885–3359892 and 3359896–3359899 were manual. The standard jobs recreate the stand PostgreSQL database. No deployment was started by the agent.

## UserInsurance rollout verification (2026-12-09)

After the user deployed `0.0.71`, all twelve GitLab stand deploy jobs reported success. At 00:57:40 MSK VK Nomad had healthy running allocations on all twelve stands. All 36 API, scheduler and worker tasks used `http://userinsurance-gotenberg.dev.youdo.corp`. The Kubernetes endpoint returned HTTP 200 on `/health`. The old `userinsurance-gotenberg` job still ran in VK Nomad. No literal legacy Gotenberg URL was found in the environment, templates or config of 328 running job specs. The old converter stdout tail had no usable timestamps, so it did not establish traffic volume for the post-rollout interval. Verify one policy PDF through UserInsurance and check old upstream traffic before stopping the Nomad job under separate approval.

## UserInsurance PDF check (2026-12-09)

Read-only queries against the twelve deployed stand databases found `public.policies` empty on every stand. The UserInsurance policy PDF GET action reads an existing policy before calling Gotenberg, so an end-to-end request could not exercise the converter. A synthetic one-page DOCX sent directly to the dev-single Gotenberg LibreOffice conversion endpoint with `merge=true` returned HTTP 200 and `application/pdf`; `pdfinfo` confirmed one page and `pdftotext` recovered the expected sample text. No policy, order or payment was created. End-to-end UserInsurance verification needs an existing test policy.

## Legacy UserInsurance Gotenberg stopped (2026-12-09)

The user reported stopping `userinsurance-gotenberg` in Nomad and waived the remaining PDF verification. This supersedes the pending checks above. The UserInsurance Gotenberg migration is complete for DevOps-931. The Nomad stop is user-reported, and end-to-end policy PDF generation remains unverified. No further service probes were made after the user instruction. The parent DevOps-931 item remains open for other shared services.

## Proposed next service: BlackListedEmailChecker

Recommend BLEC as the next switch. VK Nomad still lists `blec-staging` as running. The C2C monolith Ansible template sets `BlackListedEmailCheckerUrl` to the legacy alias. The dev-single API at `blec.dev.youdo.corp` returned HTTP 200 and the expected true and false for synthetic addresses on mailinator.com and example.org, respectively. Propose switching the setting on one C2C stand, verifying the email check through the monolith, then rolling out to active consumers before retiring the legacy job. This is a recommendation pending the user's implementation decision.

## Batch the youdo configuration changes (2026-12-09)

The user directed that all shared services consumed by the `youdo` monolith be deployed and ready in Kubernetes before changing their monolith settings together in one rollout, because deploying the monolith takes a long time. This supersedes individual monolith deployments proposed for BLEC and the earlier geocoder pilot. Keep the existing Nomad providers available until their consumers have switched. Coordinate consumers and fixture writers outside the monolith with the same cutover where required. Independent services can proceed separately. DebuggingEvents is a candidate for an independent switch through the test edge, with the direct Android URL and Elasticsearch readers to account for.

## Scope and evidence

[DevOps-931](https://youtrack.youdo.com/youtrack/issue/DevOps-931) requests consumer URL changes followed by shutdown of the old Nomad versions. The [DevOps-884 rollout](2026-11-19-dev-deployment-devops-884-all-services-plan.md) identifies 18 shared releases. ai-qa has its own lifecycle. Read-only inspection on 2026-12-03 checked the default branch devops/config.yml path in 346 accessible nonarchived projects in the youdo, data, sysadmins and team-youdo-testers groups. Of 42 config files four had relevant URL references. Application defaults, test source, central templates, Helm values and Nginx reveal further clients. This is source evidence. Active jobs, effective configuration and traffic still require confirmation before retirement.

## Consumers and destination ingress

Private ingress names below use the suffix `.dev.youdo.corp`. Preserve the path, query and port semantics of the client. The HTTP ingress port can differ from the container port.

| K8s ingress prefix | Test consumers and controls |
| --- | --- |
| geocoder | youdo GeoCoder.BaseUrl in the Ansible environment patch. Live Nomad also has youdo-chat-agent-test7, task youdo-chat-agent-bot-test7, with Geocoder__BaseUrl pointing to the VK test provider. Trace its deployed revision before changing the stand override. |
| blec | youdo BlackListedEmailCheckerUrl, legacy v1.blec-service-staging. |
| recommendations-mock | youdo v1 and v2 recommended tasks, executors and similar tasks. Keep per-method paths in both Jinja branches and resolve the v1.recommended-tasks-mock legacy alias against the new fixture API. Direct C2C suites also set fixtures. |
| taskqualitycontrol | youdo TaskQualityControlApiEndpointUrl and direct QA fixtures. Share the fixture endpoint used by the app and its tests. |
| subcategory-predictor | youdo TasksCategorizerServiceUrl and V2. Producer CI also pins the Nomad URL in test:contract and test:load. Update their deployment dependency and wait for model readiness. |
| daily-compilations | youdo DailyCompilationsEndpointUrl. Test subscription state is in a separate PostgreSQL database. Decide what to carry forward before switching writes. |
| <stand>.houstonv2mock | Four youdo Houston V2 fields, mindbox-integration houstonApi__endpoint and QA setup. Use the same normalized stand label for both interfaces and the fixture writer. Check different values for two stands concurrently. Houston v1 is a separate service. |
| chat-content-uploader / chat-content-downloader | One release. youdo ChatServices.UploadService points to the uploader. The mcdn test Nginx vhost forwards downloads and overrides Host. Switch backend and Host together and keep the public URL on generated links. Check existing object access through the new downloader. |
| textvalidation | youdo TextValidationConfig.Endpoint, antifraud2 TextValidation__Endpoint in three component blocks and QA HTTP/SQL configuration. Establish how fixtures are created and cleaned in the dedicated K8s PostgreSQL. |
| mailer | youdo Mailer.Endpoint. Compare legacy API and queue producers with scheduler/dispatcher in dev-single. Drain outstanding sends before retiring old workers. |
| pechkin | mailer Nomad test.hcl scheduler uses the old ingress. K8s mailer already uses pechkin-web. Test Nginx also proxies pechkin.youdo.sg. |
| youdo-call-service | youdo FlashCall.Endpoint default, B2B FlashCall__Url with its existing enabled flag. Trace HTTP, SendFlashCallEvent fallback and iDigital callback separately. Old Nomad also registers call-service.youdo.sg. Preserve provider callbacks and verify actual test broker routing. |
| userinsurance-gotenberg | youdo.userinsurance sets Policy__GotenbergServiceUrl three times in devops/config.yml. Keep the main per-stand services. |
| t-escrow-router | escrow.tinkoff Router__Url in three blocks, per-stand Router__Instance and WebUrl. Existing test edge targets Nomad. Route private registration and allowed public callbacks to one router, retain the previous route for outstanding registrations or drain them (up to eight hours). Public dev ingress t-escrow-router.dev.youdo.sg, private registration must stay internal. |
| tinkoff-e2c-sign-service | escrow.tinkoff inherits Tinkoff.E2c.SignEndpoint from src/Escrow.Tinkoff.Configuration/appsettings.json; integration fixture has its own settings.json. Override the signing URL for test components. Tinkoff__E2c__Endpoint addresses the bank. |
| doc-generator | Six DocGenerator__Endpoint entries in the special Nomad B2B template, plus youdo-business-tests BUSINESS_DOC_API_URL built from TARGET_PROXY. Kubernetes B2B already uses the stable shared ingress. |
| debuggingevents | Test edge debuggingevents.youdo.sg/events feeds the API. Android and iOS clients use that address. Android test settings also offer a direct endpoint. Check Grafana ES readers, existing data and retention before retiring the old backend. |
| moderation-bert | Conditional C2C consumer AiServices.BertAccountApiEndpointUrl in Variant D. Verify deployed version, enablement and effective setting on each applicable stand. Check /score with a test fixture on an enabled path. |

## Configuration ownership

- The generic Ansible entry point is automation-test-yandex/playbooks/deploy/docker/deploy_microservices.yml. It includes the consumer project's devops/config.yml. Render each affected task block and compare the resulting Nomad env on an unchanged stand and the pilot.
- C2C uses the product YouDo.Configuration/environment.json followed by app_deploy/templates/environment.json.j2, stand variables and nomad_environment.json.j2 overlays. Inspect rendered component JSON after prepare_configs.yml merges. Preserve stand-specific API and broker targets. CallMasking has its own service.
- B2B uses playbooks/deploy/docker/youdo_business.yml and files/nomad_youdo-business/youdo-business.j2. Verify each generated task. Keep the K8s doc-generator cutover already delivered by DevOps-884.
- Test edge addresses live in automation-services/inventories/vkcloud/group_vars/balancers_test with corresponding nginx vhost templates. Check which inventory actually serves DNS before editing. Yandex and public-test have similarly named groups. Validate mcdn backend plus Host, DebuggingEvents, Pechkin, Escrow callback and call-service provider routing; preserve access restrictions.

## QA and rollout

Direct legacy HTTP aliases occur in config/selenium.conf of youdo-api-testing, youdo-web-testing, youdo.webautotests, youdo-ios-testing and youdo-android-testing, and in youdo.static/uitests/config/selenium.conf. The API/web suites include the quality mock; the mobile suite configs have Houston V2, recommendations and textvalidation. Some profiles configure per-stand JDBC for textvalidation. Check the CI-selected repository, branch and suite first. The local API fork is a separate origin. B2B API tests construct a shared document generator URL from a proxy suffix; inspect direct and transitive clients and keep per-stand business application URLs. The service-specific billing, Tochka and TKB suites have a separate TARGET_HOST/TARGET_ENV_SUFFIX contract. Include the UI suite and the iOS successor when checking scheduled jobs. Review test results in reports, including skipped and masked failures.

1. For each shared release, map active Nomad aliases and jobs to actual consumers using rendered app settings, effective runner profiles, test edge config and access logs. Confirm routes from allocations, runners and edge hosts. Record old values, job definitions and state disposition before any switch.
2. On one agreed VK stand, use normal deployment paths. Start with a low-state dependency such as geocoder. Keep the old provider available. Exercise the consumer and observe the request at the K8s ingress. Move fixture writers with their readers; verify two-stand isolation and serialise colliding fixture tests if needed.
3. Switch broker, stateful and callback paths as separate service-specific waves. Verify data, queue drain, public routing and client behavior before broadening. Shared edge changes affect multiple stands at once. Schedule and roll back those separately from the stand pilot.
4. Roll out to remaining active stands and scheduled QA branches. Observe at least a representative full regression and scheduled workload cycle. For each legacy job require zero unexplained traffic and queue activity, QA agreement on state, and a tested configuration rollback. Disable only the matching Nomad redeploy/recreate triggers and staging checks; keep production and K8s delivery intact. Stop old jobs individually under separate deployment approval. Retain job definitions and required data for rollback; define how to reconcile K8s writes before reverting a stateful consumer.

Only the knowledge base changed. No deployment, external write or task repository edit. The implementation proposal is tracked in the [dev-deployment backlog](../../../../TODO.md).

## Live Nomad job coverage (2026-12-03)

A read-only GET of /v1/jobs?namespace=* returned 345 jobs, all running in default. Read the spec for each ID. Literal HTTP(S) hostname matching against the known aliases in task Env, Templates and Config produced hits in 59 job specs, including self-references. The previous repository-only search missed youdo-chat-agent-test7. Verified its bot task environment sets Geocoder__BaseUrl to http://geocoder.vk-test.youdo.local. The source of this exact deployed override remains to be traced. Job status does not establish allocation health or traffic. Settings supplied at runtime by Consul/Vault, images, clients using other protocols, indirect aliases and clients outside Nomad are outside the literal URL scan.

## YouTrack comment draft

The requested consumer table includes the Android test-tools direct DebuggingEvents URL as an in-scope android-youdo4 change. The plan lists 18 providers and 30 distinct repositories, plus the test7 chat-agent variable. First exact draft: `~/ai-data/youtrack-drafts/DevOps-931/consumers.md`. Issue had zero comments at inspection. Draft only.

User authorized publication after removing the final rollout paragraph. Published comment 74-125884 to DevOps-931. An independent GET verified the exact approved table and text.

## Tinkoff MR preparation

The user confirmed preparation in escrow.tinkoff, tinkoff-e2c-sign-service and automation-services. Created the proposed DevOps-931-tinkoff-shared-services branch in each existing checkout from origin/master, respectively f5cb7ea6, 6656aa58 and 0a337dc5. The public test terminal URL is retained. The app changes also cover the packaged local-run defaults because local test registration shares the callback URL. The VK edge proxies the controller's six callback/notification endpoints; source-IP policy and current DNS ownership still need confirmation at deployment. The existing lb-certificate.yml edit is outside the diff. Three exact patches, proposals, descriptions and pre-publication snapshots are under ~/ai-data/gitlab-workflow/DevOps-931, retained for approval and publication verification. All CI configs passed GitLab CI Lint, the two app merged configurations changed only their VK Nomad job, nine test component configs rendered, and four Nginx render/syntax cases passed. Internal HTTP health checks returned 200; no bank transaction or actual cutover was tested. Router registrations expire after eight hours. Publication approval pending; no commits, push, MR creation or deploy.

## Tinkoff MRs published

The user approved the reviewed three-MR publication and stated CI effects. Verified the three snapshots, compared each complete staged and committed patch to the reviewed diff and pushed the approved branch. Independently verified Ready state, SHA, source/target and exact descriptions: [escrow.tinkoff !53](https://gitlab.youdo.sg/youdo/microservices/escrow.tinkoff/-/merge_requests/53) at 37bd899e, [sign service !14](https://gitlab.youdo.sg/youdo/microservices/tinkoff-e2c-sign-service/-/merge_requests/14) at 583e44b8 and [automation-services !1404](https://gitlab.youdo.sg/sysadmins/automation-services/-/merge_requests/1404) at 2f89fef6. GitLab created MR pipelines 144782, 144783 and 144784. Publication complete; rollout remains separately scoped in the existing DevOps-931 backlog item.

## Post-publication handoff

The user flagged the missing next action in the publication response. Readback: sign service pipeline 144783 succeeded, escrow 144782 was building five images and automation 144784 was running Code Review. Next decision after CI and review is separate merge approval. Before deployment, verify live edge ownership, actual access controls, shared callback routing, outstanding registrations and database recreation effects of the selected stand deployment. Coordinate registrations and the public callback switch across all users of the terminal before reopening test operations. Next proposed independent dependency is UserInsurance Gotenberg.

## Short cutover option

Eight hours is the route cache TTL, not a required maintenance window. The running Nomad router stdout file contained 20 registration messages without embedded timestamps; this does not establish how many operations remain open. After briefly pausing new test forms across all stands using the terminal, switch as soon as QA confirms prior flows completed or explicitly accepts rerunning outstanding test flows. Verify delivery at the target stand: the router can acknowledge an unknown notification with HTTP 200. No cutover authorized by this discussion.

The user accepted repeating interrupted test operations and assigned the test payment and card binding to the DevOps team. This supersedes the QA assignment for this Tinkoff cutover. No eight-hour wait is needed. All three MR pipelines subsequently succeeded. Automation-services !1404 has two open nonblocking review threads about automated vhost coverage and the documented reason for the backend switch. No merge or deployment was authorized in this clarification.

User confirmed that future public-test escrow deployments must also use the dev-single services. The supplied Nomad jobs view shows no escrow job on that stand. Prepared a two-line follow-up to !53 on its existing branch, removing both DC conditionals. Six renders verified the shared service URLs and per-stand registration settings. Publication of the revised diff and MR description is pending.

User requested the existing inline env convention for this follow-up. Both shared ingress URLs now appear directly in web_env, api_env and worker_env. This supersedes the pending two-variable proposal. Six component/stand cases passed and the bound patch is under inline-endpoints in the escrow task artifacts. Publication pending.

User approved publication of the inline-endpoints follow-up. Staged and committed patch matched the reviewed diff. Pushed 51fc221 to !53 and independently verified the new SHA, target and revised description. Pipeline 144786 was running. Merge approval remains separate.

User questioned the extra callbacks-only setting. Removed the inventory flag locally on !1404 and reused the existing consul_datacenter variable to select VK callback routing. Verified nginx -t for both inventories that configure this vhost. Publication pending.

User restricted !1404 to the backend migration. Restored the existing vhost template locally and verified the only net task change against master is the VK upstream hostname. This supersedes both the callback filter and the remove-flag proposal. Revised commit and description await publication approval.

Published the approved automation-services backend-only correction as 63cc7259. GitLab !1404 description and SHA verified; its complete remote diff contains only the VK upstream change. Pipeline 144788 created. User also excluded the separate public-test Nomad signing service deployment. Prepared a follow-up to !14 removing the test Nomad template and redundant variables/override. GitLab CI Lint passed and the remaining job definitions match; publication approval pending.

Publication approval applied to updating !14. The pre-stage remote check found its source branch absent. GitLab independently confirmed !14 merged at 22:06 MSK as ac6e3c86; master still includes the Nomad test template and disables only VK. The approved follow-up remains local and unstaged. Proposed a replacement MR from DevOps-931-remove-nomad-test-deploy based on current master; new branch and publication require updated approval.

User approved the replacement MR on master ac6e3c86. Repeated GitLab CI Lint, compared the staged and committed patch to the reviewed diff, pushed b97f343b and verified Ready [sign service !15](https://gitlab.youdo.sg/youdo/microservices/tinkoff-e2c-sign-service/-/merge_requests/15) including its exact remote diff, description and SHA. Pipeline 144790 was running. Merge remains a separate decision.

Readback of user-linked signing pipeline 144791: !15 merged as 61bbe710, tag 0.0.13 on that exact SHA. Build, deploy dev, production canary/update and release succeeded; rollback manual. Job list contains no Nomad test deploy. Dev ingress health returned HTTP 200. Escrow !53 and automation-services !1404 still open with successful head pipelines. No agent release or rollout action.

User explicitly requested manual application of merged !1404 (fa4bed62) to VK balancer_test02. On 10.18.20.113 verified the sole old upstream, healthy direct dev upstream, and local vhost 200. Changed only the proxy_pass hostname in /etc/nginx/conf.d/t-escrow-router.test.youdo.sg.conf, nginx -t passed and reload created new worker processes; Nginx active. Local TLS vhost and public HTTPS /hc returned 200. Root-only backup /var/backups/DevOps-931-escrow-flyh7amz/t-escrow-router.test.youdo.sg.conf. Readback: !53 merged 4a47d079; all twelve running escrow-tinkoff test job specs still configure the Nomad router for registration. Pending the consumer rollout, the public route and registration endpoints differ; no bank operation executed.

Pipeline 144793 on tag 13.8.14 at merged !53 SHA 4a47d079 is manual overall. Builds, unit tests, dev router 3348472 and stand test7 job 3348482 succeeded. Read-only Nomad verification: test7 web/API/worker are running in a healthy allocation and all three configure both new URLs; the other eleven active stand specs have not switched both endpoints. Public router /hc returned 200. No test payment, card binding or additional deploy triggered.

## Test7 card binding and payment check

The user explicitly approved two functional checks using the test terminal on test7. Isolated UI test fixture creation registered new stand-only users, but both UI scenarios stopped during setup before reaching the bank. For the independent service-level checks, used those fresh fixture users, created a dedicated SBR task and test deal, then requested each real bank form through the test7 Escrow API. The running tasks targeted rest-api-test.tinkoff.ru. The form requests returned HTTP 500. Nomad API exceptions and the stand TinkoffRequestLogs table independently confirmed /e2c/AddCard HTTP 503 at 22:42:44 MSK (954 ms) and /v2/Init HTTP 503 at 22:44:50 MSK (982 ms). Both response bodies indicated upstream connect error, reset before headers, connection timeout. The responding intermediary's identity is unconfirmed. The test executor's card list was empty, the deal remained created and there was no pay-in record. Dev-single router logs contained zero registrations and callbacks since the stand deployment. No payment form, browser return or provider notification was obtained. Do not treat this as functional cutover acceptance. Private scratch logs and build tree removed; test artifacts in the stand were not deleted. Next diagnostic scope is outbound connectivity from test7 to the bank test endpoint; repeat both flows after it recovers.

Read-only checks from the active test7 Escrow API container resolved rest-api-test.tinkoff.ru to 178.130.128.53. Both HEAD requests reached nginx with verified TLS; /v2/Init returned 503. Public IPv4 echo from the same container reported 85.192.34.208; the node used the same next hop for both destinations. Bank-side observed source and allowlist are unverified. Next action: merchant support should check that source IP and both failed POST timestamps from 2026-12-03, add the IP if missing or investigate their upstream if allowed. Repeat both test flows on test7 after the bank responds.

Fresh IPv4 echo requests to api.ipify.org from the Nomad test7 API and both dev-single Tinkoff pods (router and signing service, same K8s worker) all returned 85.192.34.208. This measures the tested destination and instances. The failed AddCard/Init requests originate in Nomad; bank-side source verification remains the next step.

## Test5 control run

User requested the same two functional checks on test5. Verified running API image 13.8.12, Nomad Router__Url, the image's legacy SignEndpoint and observed public IPv4 85.192.34.208. Created fresh test5 fixtures and a test task with the web-test library. Requested a card binding form and created a dedicated 100 test-ruble deal, then requested its payment form via the stand API. Both form requests returned HTTP 500. The allocation's API exception timestamps were 22:54:25 and 22:54:35 MSK 2026-12-03: E2c.AddCardAsync and Eacq.InitAsync each received upstream HTTP 503. Confirmed zero cards, deal created, no pay-in. Neither flow reached browser return or bank notification. Thus the pre-form failure is reproducible with the old client configuration and cannot establish callback behavior. Private scratch dependencies and raw fixture data removed locally.

## Regular Jenkins regression on December 3

Checked all 12 builds started today in the Web+API Tests view, including reruns and console snapshots for builds without final reports. In interrupted test regression 3546 the card number field did not appear in testAddOfferSbr, and testInsuredExecutorSelectionTaskSBR failed in MobileApi.addOfferSbr before the payment form, with missing paymentId/requestId. In ongoing test regression 3554 testAddOfferSbr started at 22:09:09 MSK. The test stand's own TinkoffRequestLogs recorded POST /e2c/AddCard HTTP 503 at 22:09:56 and 22:11:03, during the two attempts. Time correlation does not establish one-to-one identity. The available test stand log contained 17 AddCard 503 responses and no /v2/Init entries for the day when queried; test1 had no rows for these methods. Nine archived reports had 19 failed method executions, all in four other tests. Regular regression independently confirms a card-binding failure before the manual test7/test5 checks; no Jenkins payment-init 503 established. Bank-side versus network cause still open.
