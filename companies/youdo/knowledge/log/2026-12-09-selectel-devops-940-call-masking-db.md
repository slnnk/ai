---
system: selectel
status: verified
checked: 2026-12-09
tags: [DevOps-940, postgresql, terraform]
---
# Selectel: DevOps-940 Call Masking production database

## Task

[DevOps-940](https://youtrack.youdo.com/youtrack/issue/DevOps-940) requests production delivery preparation for Call Masking. The user selected the PostgreSQL portion first and asked for an MR in selectel-tf.

## Context and findings

Current GitLab default branch is master. Fetched origin/master at 62ee1fb7d43e481dbfcbd77b10b219907b3a093f. The existing checkout is clean on DevOps-923-kyc-prod-db. No branch or open MR was found for the proposed source name.

The repository uses positional addresses for the C2C database list and documents appending new databases. It also documents adding each new database to the grants stack. MR CI plans both stacks and exposes separate manual apply jobs. The grants stack operates inside the new database, so its plan may require the database to exist.

For a production S3 comparison, youdo.business at 7353801e4 reads `SERVICE_URL` and both bucket names from `secret/resources/ceph-s3/business`. The user supplied a screenshot of `SERVICE_URL` pointing to `https://s3.ru-1.storage.selcloud.ru`, which confirms Selectel S3 in ru-1 for that configuration. Bucket names were outside the screenshot.

The user reported creating the `youdo-call-masking-records` bucket in Selectel. Its name matches `RecordingStorage__Bucket` in the service production HCL. Bucket region, effective endpoint, and the worker service account access were not verified.

## Approval checkpoint

Proposed branch DevOps-940-call-masking-db from origin/master in sysadmins/selectel/selectel-tf. Scope is appending youdo_call_masking to the C2C database and baseline grants lists. The user confirmed the proposed branch and base with “Yes”. Created the branch at the agreed SHA.

## Publication proposal

The local patch appends `youdo_call_masking` with `extensions = []` in the C2C database list and adds the same name to the C2C baseline grants list. The service migrations contain no explicit PostgreSQL extension requirement. `git diff --check` passed. Terraform console parsed both complete variable files and proved that the only semantic change in each is the appended C2C entry. The Git index is empty.

Proposed commit `add call masking production database`. Ready MR title `DevOps-940 add call masking production database`, assignee a.solonenko, source DevOps-940-call-masking-db, target master, squash off and remove branch after merge. The proposal and exact body were captured in the DevOps-940 selectel-tf publication snapshot under ai-data.

Feature branch push triggers AI review. The MR triggers AI review and validation and plan for both DBaaS stacks. Apply jobs require manual action with a saved plan. The grants plan may need a fresh run after the database exists. The user confirmed the complete publication proposal with “Yes”.

## Publication outcome

The snapshot matched and the staged diff contained only the approved additions. Commit 1a9668e788fbae8a98c1bad288cee46f419cea40 was pushed to the agreed branch. GitLab [MR !102](https://gitlab.youdo.sg/sysadmins/selectel/selectel-tf/-/merge_requests/102) was opened and verified against the approved SHA, title, description, source and target. The assignment and Ready status matched the proposal. [Pipeline 145080](https://gitlab.youdo.sg/sysadmins/selectel/selectel-tf/-/pipelines/145080) was running when checked. No Terraform apply or merge was performed.

## Terraform plan verification

Pipeline 145080 for 1a9668e finished both validation jobs, both plan jobs, and Code Review successfully. GitLab reports the pipeline as manual while the apply jobs await approval. The [DBaaS plan](https://gitlab.youdo.sg/sysadmins/selectel/selectel-tf/-/jobs/3359946) proposes adding only C2C database youdo_call_masking (1 add, no changes or destroys). The [grants plan](https://gitlab.youdo.sg/sysadmins/selectel/selectel-tf/-/jobs/3359947) proposes 21 grant and default privilege resources isolated to the same database, with no changes or destroys. Both saved plans were uploaded. Apply order is database first, grants after successful creation. Neither apply job has run.

## C2C extension list correction

The user corrected the initial empty list: the Call Masking database should use the existing C2C declaration `extensions = ["dblink", "pg_stat_kcache", "postgres_fdw"]`. Updated only that line locally on the existing MR branch. Terraform parsed the modified file and the whitespace check passed. The C2C extension resource is commented out in the current repository, so the list is declarative. The exact follow-up patch and unchanged MR description are captured in the extensions snapshot. Awaiting approval to push a follow-up commit to MR !102. No apply was launched on the prior plan.

The user then declined additional changes once told that the C2C extension resource was commented out. Reverted the unpublished one-line edit. MR !102 remains at 1a9668e with an empty list. No follow-up commit, push or apply was performed.

## Production database created

The user reported that they had already run apply. Fresh GitLab API checks confirmed [pipeline 145080](https://gitlab.youdo.sg/sysadmins/selectel/selectel-tf/-/pipelines/145080) succeeded and both apply jobs completed. [DBaaS apply 3359948](https://gitlab.youdo.sg/sysadmins/selectel/selectel-tf/-/jobs/3359948) created the C2C database with 1 resource added. [Grants apply 3359949](https://gitlab.youdo.sg/sysadmins/selectel/selectel-tf/-/jobs/3359949) created 21 grant resources for that database. Both apply summaries report zero changes and zero destroys. GitLab confirms MR !102 merged as 0dfc862e. This supersedes prior snapshots of manual pending jobs. The prior user-facing status repeated a stale approval requirement before checking the live jobs. Application connectivity was not tested.

## Production Vault prerequisite

The user clarified that preparing Vault secrets belongs in the remaining DevOps-940 scope. Production HCL reads seven service keys from `secret/dotnet/youdo-call-masking`: `internal_api_secret`, `exolve_webhook_token`, `exolve_api_key`, `exolve_application_id`, `s3_access_key`, `s3_secret_key`, and `monolith_secret`. The latter must match the monolith Call Masking configuration. S3 credentials need access to the Selectel recordings bucket. Existing shared PostgreSQL and RabbitMQ paths are also referenced. No production Vault values were read or written during this check.

## Nomad HCL preflight on service MR !5

The user selected [MR !5](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/merge_requests/5) as the destination for follow-up commits and shared the location of the service credentials. The exact MR head is 88bcd56df50b6bcb3b87f14a7ac15da442abdc52 on codex/Site-25764-moderation-reader-2, targeting master. The existing checkout is clean and three commits behind after the read-only fetch. Proposed fast-forward to the MR head and a scoped HCL patch on that branch.

Both web and worker still use `managed_host` with no explicit port. The proposed change uses `managed_host_c2c` and `managed_port_c2c` for both and corrects the stale B2B comment. The current HCL points both groups to the existing recordings bucket using the same Selectel S3 endpoint. Region and runtime access remain unverified. In addition to the worker pair already recorded above, MR !5 introduced two web-only read keys, `s3_read_access_key` and `s3_read_secret_key`. The current HCL therefore references nine service Vault keys. No credential message content was read, and no secret values were accessed or written. Awaiting confirmation of repository, branch and base before editing.

## Nomad HCL patch ready

The user approved preparation on the specified MR base. Fast-forwarded the local branch to 88bcd56 and changed the web and worker templates to `managed_host_c2c` and `managed_port_c2c`. Corrected the B2B reference in the HCL comment. Updated the existing `DeploymentConfigTests` assertion because it previously required the generic host. Nomad parsed the rendered job offline and the structural check confirmed the expected connection target for both groups. `git diff --check` passed. The .NET SDK is absent locally, so the unit test is pending CI.

Proposed commit `use c2c postgres for call masking`. Push only to existing Ready MR !5 with its title and description intact. Pipeline 145032 on the same base had three build jobs and the unit-test job. Test deployments are manual. Production trigger is disabled for this MR push under current rules. Exact patch captured in ai-data; awaiting publication approval.

Vault inventory correction: the MR head also references optional `SENTRY_DSN` for both groups, in addition to the nine keys previously listed. No Vault operation was performed.

## Nomad HCL published

The user explicitly authorized publication. The prepared snapshot and remote source head matched. Inspected the staged patch and confirmed the committed tree matched. Pushed commit 2bab90ecd4042dbca5b9a7319cb6d2215ab177cc to the existing branch and verified [MR !5](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/merge_requests/5) at that exact SHA. No MR metadata writes were made. [Pipeline 145085](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/pipelines/145085) was running when verified. The HCL patch is published; production CI configuration and Vault preparation remain. No production job or migration was run.

## Monolith secret prerequisites

The user clarified that both matching monolith values still need to be created. A read-only presence check found neither CallMasking nor InternalApi in the active `youdo-web` (version 324) and `youdo-svc` (version 151) Nomad environment maps and embedded templates. The monolith pipeline clones the `youdo/config` repository and decrypts Selectel configuration during deployment using its existing CI configuration secret. The config repo protected master was at 6c5265a393cd32c65549f76b312b3902ed63a9eb. No values were extracted from Nomad or written to any system. The proposed task uses two independent secrets, pairing monolith `Services.CallMasking.Secret` with Vault `internal_api_secret`, and monolith `Services.InternalApi.Secret` with Vault `monolith_secret`. Configuration editing and a Vault write need their own approvals.

The user requested local generation first. Generated and verified two distinct tokens in the company `.env` as `CALL_MASKING_PROD_INTERNAL_API_SECRET` and `CALL_MASKING_PROD_MONOLITH_SECRET`. Values were not printed. Neither monolith production configuration nor Vault was updated.

The user asked about the Exolve webhook token during local preparation. The supplied Loop message uses a placeholder instead of an assigned value. The current Nomad HCL uses that value as a URL path segment for the callback and forwarding endpoints. Generated and verified a URL-safe value locally in the company `.env` as `CALL_MASKING_PROD_EXOLVE_WEBHOOK_TOKEN`. The Vault destination is `exolve_webhook_token`. No value was printed and no external setting was changed.

## Shared Selectel S3 credentials decision

For DevOps-940, the user chose the same production Selectel S3 Vault pair for web and worker: `secret/resources/s3selectel`, fields `aws_access_key_id` and `aws_secret_access_key`. Proposed direct Vault references in production HCL rather than copies into the Call Masking service path. Content Nomad HCL uses that path with the same named policies (`resources`, `dotnet`). The account is shared with other workloads; effective rights on `youdo-call-masking-records` have not been verified. Proposed reusing open service MR !5 at 2bab90e for the scoped patch. No credentials were accessed and no Vault or repository change was made.

The user approved applying the previewed S3 diff locally. Branch and remote head matched 2bab90e. Both Nomad task templates now reference the shared Vault pair, and the existing deployment test checks both groups. Nomad parsed the job offline and a structural check confirmed the exact shared path and fields and the original bucket and endpoint. The whitespace check passed. The .NET SDK is unavailable locally, and write permissions on the recordings bucket were not tested. Proposed commit `use shared selectel s3 credentials for call masking` in the existing MR branch. The reviewed state is captured in ai-data and awaits publication approval.

The user then explicitly approved publication. Verified the snapshot and prior remote head, inspected the staged patch, and pushed commit c7c021dc6cf35bd649ee15730de2962f8ccbc7aa. GitLab [MR !5](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/merge_requests/5) was verified at that SHA. [Pipeline 145086](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/pipelines/145086) was running when checked. S3 credentials are sourced directly from the shared Vault path; the service Vault path now needs five integration keys plus optional SENTRY_DSN. Runtime permissions on the recordings bucket were not checked.

## Service Vault secret created

The user reported creating `secret/dotnet/youdo-call-masking` in production and supplied a screenshot. The six visible key names match the HCL at c7c021d: `internal_api_secret`, `monolith_secret`, `exolve_api_key`, `exolve_application_id`, `exolve_webhook_token`, and `SENTRY_DSN`. Values remain masked, so equivalence with the monolith tokens and effective runtime access were not verified. The published S3 references use the shared resource path separately.

## Production nginx prerequisite

The user added the production Selectel nginx vhost to DevOps-940. The service HCL advertises `call-masking.youdo.com` for Exolve and requires that only `/exolve/` be publicly routed to the web service. `/v1/bindings` and the remaining internal routes must stay off the public vhost. The candidate source is the production balancer inventory in automation-services; verify the Nomad proxy Host and TLS when designing the exact change. Existing test vhosts belong to DevOps-933. No production config was edited, applied, or reloaded.

## Monolith config branch prepared

At the user’s request, fetched youdo/config master and created local branch DevOps-940-call-masking-secrets at the agreed 6c5265a393cd32c65549f76b312b3902ed63a9eb in the existing checkout. Verified branch HEAD equals origin/master, the diff is empty, and there is no remote task branch. No config edits, secret reads, or push were performed.

The user decrypted the Selectel config locally and asked to add the two tokens to `selectel/environment.json`. Added `Services.CallMasking.Secret` and `Services.InternalApi.Secret` from the two company dotenv variables. Verified that the stored values match those variables and all other JSON settings match the original. The local plaintext file is ignored by Git and has mode 0600. The encrypted tracked file and remote branch are untouched.

The user re-encrypted the local configuration. Reviewed the Git diff against 6c5265a: only `selectel/environment.enc.json` changed. The first-line encryption comment changed and exactly two JSONC keys were added, under `Services.CallMasking.Secret` and `Services.InternalApi.Secret`. All pre-existing JSONC values are identical. Neither locally generated plaintext token occurs in the tracked file, and the cleartext file remains ignored. Whitespace checks passed. The assistant does not have the encryption password and has not performed a decrypt round-trip to verify the ciphertext values.

## Monolith config publication proposal

The user requested publication. Prepared the exact local patch from 6c5265a in youdo/config, source DevOps-940-call-masking-secrets to master. The only task file is selectel/environment.enc.json. Proposed commit `add call masking secrets to monolith config` and Ready MR title `DevOps-940 add call masking secrets to monolith config`, assigned to a.solonenko. Project API reports disabled builds, no CI config, Auto DevOps disabled, and no project hooks. No CI or deployment is expected from this push. The exact description and diff snapshot are stored in the DevOps-940 config publication folder. Awaiting confirmation of the reviewed publication proposal.

## Monolith config MR published

The user confirmed the exact publication proposal. Verified the snapshot and remote base, staged only the encrypted artifact, and checked that the staged content has the two intended keys with no known plaintext token. Pushed commit 825e40f5113880a40e3d2293435fda29010db78a and created Ready [MR !49](https://gitlab.youdo.sg/youdo/config/-/merge_requests/49) to master, assigned to a.solonenko. Verified source, target, SHA, title and description via GitLab. Project builds are disabled; the pipeline endpoint returned HTTP 403. The merge and production monolith rollout remain pending.

The user merged configuration MR !49. GitLab confirms merge commit 5fd88582a1941388f53460ac88b50a7be5e9d87b on master. Fetched master, verified the task commit is an ancestor, and confirmed the encrypted file matches commit 825e40f. Runtime rollout has not been verified.

The user assigned the monolith release to the development team. DevOps preparation can proceed independently, with the monolith release remaining an integration dependency. Fresh GitLab API evidence confirms service MR !5 is open at c7c021d and pipeline 145086 succeeded. The service still selects manual mode with an auto-only wrapper, and the migration job still derives its PostgreSQL host from `DB_ADDR`; prepare a manual trigger and verify that the effective migration endpoint targets C2C while preserving failure gating before Nomad. No repository or external state changes were made.

## Manual tag-based production CI

The user confirmed that `DEPLOY_PROD_MODE: manual` is intentional and the release process creates a tag. Preserve manual mode. On current shared templates master 2ed587d, the included `v3/.deploy-prod-web-migrations-auto.yml` launches its production child only for auto on master. The standard `v3/.deploy-prod-web-migrations.yml` uses manual rules for release semver tags; verify the migration-to-deploy dependency and C2C DB routing in the resolved tagged configuration before selecting or adapting the template. No tag or CI change was made.

Reviewed the current shared templates at 2ed587d after the user asked for a tag-based template with service start and stop jobs. `v3/.deploy-prod-full.yml` is the C2C manual semver template that preserves web canary and runs explicit stop/start jobs around pre/post migrations. Attribution uses this template with `DEPLOY_PROD_MODE: manual`, `DEPLOY_PROD_SERVICES_COUNT: 1`, web canary, and svc count zero in HCL. Call Masking uses the Nomad group name `worker` and count one today. To use the full template while keeping that group name, target worker in both scale job overrides and use initial worker count zero so canary deployment does not start it early. The shared migration job defaults to `allow_failure: true`, so verify strict ordering and failure gating for the release tag. The Call Masking migration script does not use `M_TAG`; the two template migration jobs would run the same idempotent SQL. Check the effective C2C migration endpoint and port before rollout. No app repository edits were made.

## Nomad group names for the full manual template

The user specified `web` and `svc` as the Nomad group names. This supersedes the earlier suggestion to keep `worker` as the group name and override the shared CI scale steps. Set the initial `svc` count to zero so the standard full template can start it after migrations, with `DEPLOY_PROD_SERVICES_COUNT: 1`. The worker image and task can retain their current names. The existing DeploymentConfigTests split on the old group name and need to follow the rename. Service MR !5 is open at c7c021d. The production Nomad API returned 404 for the job in the queried namespace. No app files or production resources were changed.

## Manual production CI patch

The user approved the scope and base c7c021d for the local patch in service MR !5. Changed the CI include to the full manual template, set service count one, renamed the Nomad group to svc with initial count zero, updated existing configuration assertions, and chained the manual production jobs with blocking pre/post migrations.

The user corrected the assumption about the default database address. The GitLab group variable `DB_ADDR` is a reference to `$POSTGRES_ADDR_C2C`, whose hostname matches the C2C Terraform instance and resolves to its address. Removed the proposed local override. Migrations use the inherited C2C default. The prior check compared the unresolved variable string to a DNS name and incorrectly inferred a different target.

Nomad parsed the rendered job offline and verified web=2, svc=0, with the original worker image and connections. GitLab CI Lint accepted the draft and resolved the blocking chain. A dry run of the same YAML using Attribution’s existing SemVer tag 1.0.22 exposed seven manual production jobs. Dry run on Call Masking master exposed no jobs. No tag was created. Local .NET tests are unavailable because the SDK is absent. Proposed commit `configure manual production deploy for call masking`; keep the current MR metadata. Awaiting publication approval for the captured diff.

The user explicitly approved publication of the manual production CI patch. Verified that the snapshot and remote source head matched, inspected the complete staged diff, and pushed commit 58708a2c2f95d236c12ffd83f7e83e2b652222cf. GitLab [service MR !5](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/merge_requests/5) was verified at that SHA. [Pipeline 145087](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/pipelines/145087) was running when checked. No release tag or production deploy was created.

Production nginx read-only preflight: fetched automation-services master 6329019b. Found only the test vhost for Call Masking. The test template proxies all paths and uses the existing access log format; production needs a separate restricted vhost because the token is part of the webhook URL. Application routes are POST /exolve/{token}/events and POST /exolve/{token}/follow-me. Both the public DNS name and the proposed private proxy hostname resolve from the workstation. The latter resolves to shared Traefik addresses and does not prove a live Nomad route yet. The local automation-services checkout contains an unrelated lb-certificate.yml edit. No repository files or live config were changed.

## Production nginx branch proposal

The user requested implementation with no nginx method filter and access limited to the required URLs. Proposed sysadmins/automation-services branch DevOps-940-call-masking-prod-vhost from origin/master 6329019b9e095592dce635b0bffd6d3762ae81fc. No matching branch or open MR was found. Reuse the current call-masking template with a production-only setting, add the vhost to the Selectel inventory, allow only the two Exolve path shapes, and prevent raw token-bearing requests from appearing in this vhost’s nginx logs. The test template output should remain identical. An unrelated local lb-certificate.yml edit is present and must stay outside the task. Its base file is identical in the current branch and proposed master. Awaiting first supervised approval.

The user then specified that test vhosts should have the same behavior. This supersedes the production-only toggle. Proposed branch DevOps-940-call-masking-vhost from the same origin/master 6329019b, sharing the exact allowlist across both environments and preserving their existing backend and certificate settings. Production public DNS returns the same address as chat-agent and KYC, whose vhosts are in the common production balancers inventory; business.youdo.com resolves to the separate public subgroup’s address. The test public health URL will also be outside the allowlist. No Git branch or files were changed at this stage.

Independent read-only review corroborated the common inventory placement from the existing Servicepipe-routed vhosts and noted that the exact origin for the new hostname remains to be verified during rollout. It also confirmed that the shared access format includes the request URI and that inherited error logging can include it. Preserve methods through an HTTPS redirect with 308 when using HTTP, and test that the routing guard cannot forward a disallowed raw path merely because the normalized URI matches.

## nginx patch and publication proposal

The user confirmed hardware balancer placement and asked to publish. Created the proposed branch from the verified master and applied the preview. The shared production parent inventory change is effective only on the hardware group: the internal, redirect, and public subgroups explicitly override the vhost list. The existing lb-certificate.yml edit was carried through untouched and excluded from the task paths. The shared template restricts both listeners to the two Exolve callback URLs, accepts any method, and suppresses nginx URI-bearing vhost logs. HTTP uses a method-preserving 308 for permitted paths.

Strict Jinja2 renders for production and test both passed nginx syntax validation and 48 routing/method checks using a local mock upstream. The production Servicepipe origin and the live Traefik route are still unverified. Proposed Ready MR from DevOps-940-call-masking-vhost to master, commit `restrict call masking nginx to exolve webhooks`, title `DevOps-940 restrict call masking nginx to exolve webhooks`, assigned to a.solonenko. The exact description and diff snapshot were prepared. AI review will run; there is no deploy job. Awaiting confirmation of the reviewed publication proposal.

## nginx MR published

The user approved the publication proposal. Verified the snapshot and remote target, inspected the complete staged diff, and pushed commit 4d01791f18e0f9f568712965781f495f66df3040. Created Ready [MR !1412](https://gitlab.youdo.sg/sysadmins/automation-services/-/merge_requests/1412) assigned to a.solonenko. Verified its source, target, SHA, title and description. [Pipeline 145088](https://gitlab.youdo.sg/sysadmins/automation-services/-/pipelines/145088) was running when checked. The pre-existing lb-certificate.yml edit remains local and unstaged. The MR was not merged and no nginx rollout was executed.

## nginx naming correction and manual preflight

During preparation for a manual hardware rollout, the user corrected the shared template name from `call-masking.youdo.sg` to `call-masking.youdo.com`. Renamed the single Jinja2 template locally and updated both production and VK test inventory references. Production and test outputs are byte-identical across the rename. Config filenames still derive from inventory item names. The follow-up diff is captured against 4d01791f for MR !1412.

Read-only SSH preflight on msk3-balancer02 and msk3-balancer03 found active nginx 1.30.8, no existing call-masking.youdo.com vhost, matching wildcard certificate and backend DNS resolution. Rendered only the intended production vhost as a local artifact. Proposed installation of the file under /etc/nginx/conf.d on the two hardware hosts, syntax check and reload in sequence before verifying URL handling. No remote writes or reloads yet.

The user explicitly approved publication only (item 1). The staged patch contained a 100% template rename and its two inventory references, with no change to the rendered vhost and no unrelated certificate edit. Pushed commit f44357006666ccda17514fb793b2465fea920579 and verified existing MR !1412 with its title and description intact. Pipeline 145091 was pending and 145090 running at verification. Manual production installation and reload remain pending. No changes were made to either balancer.

## Manual production nginx rollout

The user explicitly approved item 2, the manual installation on the two hardware balancers. Verified the local render against published MR !1412 head f4435700. Installed only `/etc/nginx/conf.d/call-masking.youdo.com.conf` on msk3-balancer02 and msk3-balancer03 in that order. Both files have SHA256 c04cf9f8ea42d45aa2a6479c8d01f6fe6ea092f570eff866efef761fb441c724. Both `nginx -t` checks passed with warnings about server_names_hash sizing, and both reloads returned success with nginx active. Local checks on each host returned 308 for an allowed PATCH path over HTTP and 404 for blocked HTTP/HTTPS paths, including a callback with a trailing slash. Public TLS via Servicepipe validated; the internal path and a synthetic callback returned 404. The production Nomad API still returned 404 for the job, so a functional callback was not verified. No test-balancer writes or Servicepipe changes. MR !1412 remains open.

The user merged nginx MR !1412. GitLab confirms merge commit ac57f2c545871c5f394e0cf55e385dda9654c1d5. Fetched master, confirmed f4435700 is an ancestor, and rendered the production vhost from master. It matches the manually installed artifact byte for byte. Service MR !5 is still open at 58708a2 and its pipeline 145087 has succeeded. No live changes were made in this turn.

The user assigned both releases and production verification to the development team. DevOps preparation is complete and handed off. DevOps-940 remains open pending their release and verification results; no deployment or verification run should be inferred from this handoff.

## YouTrack work summary

Drafted the Russian progress summary for DevOps-940 and checked the four MR states and the existing comment list. The user explicitly approved publication without edits. Created YouTrack comment `74-126001` and read it back; the posted text, formatting and all four links match the original approved draft exactly. The comment itself is the record of both versions. Issue status was not changed.

## Monolith Call Masking endpoint gap

The user asked whether the monolith calls the public vhost. The merged Selectel monolith environment contains only `Services.CallMasking.Secret` and no `Endpoint` in that section. The inspected active monolith job likewise had no Call Masking settings. The DevOps-916 test overlay uses a private web backend for the monolith caller. Proposed production counterpart is `http://youdo-call-masking-web.proxy.youdo.local`; DNS resolves to the production proxy, but the service job is not yet registered. The public nginx vhost forwards only Exolve callbacks, so the monolith integration must use an internal route. Add `Services.CallMasking.Endpoint` before verifying the integration. No runtime or repo configuration edits in this check.

The user approved the local endpoint branch. Created `DevOps-940-call-masking-endpoint` at verified master `5fd8858` and added only `Services.CallMasking.Endpoint` = `http://youdo-call-masking-web.proxy.youdo.local` to ignored `selectel/environment.json`. A full semantic comparison verified every other setting is unchanged. The tracked encrypted artifact remains identical to master and no push was made. The user owns re-encryption.

The user re-encrypted the endpoint config. Reviewed `selectel/environment.enc.json` against 5fd8858: the first-line encryption comment changed and only `Services.CallMasking.Endpoint` was added. The existing encrypted Secret and all other JSONC values are identical. The local cleartext sibling has the intended internal endpoint, but the new tracked value is encrypted and no decrypt round-trip was possible without the encryption password. No commit, push or MR for the endpoint was made in this turn.

## Monolith endpoint MR proposal

The user requested publication. Prepared the exact patch from master 5fd8858 in youdo/config, source DevOps-940-call-masking-endpoint to master. Only selectel/environment.enc.json is in scope. Proposed commit `add call masking endpoint to monolith config` and Ready MR title `DevOps-940 add call masking endpoint to monolith config`, assigned to a.solonenko. Project builds remain disabled, with no custom CI config or Auto DevOps. Exact description and reviewed snapshot are stored in the endpoint publication directory. Awaiting approval of the concrete publication proposal.

## Monolith endpoint published and merged

The user approved the publication proposal. Verified the snapshot, staged only the encrypted artifact, and checked that the Endpoint was the sole semantic change. Pushed commit 38c1024b0289e13bcea590ba150d3adc99f2d3fe and created Ready [MR !50](https://gitlab.youdo.sg/youdo/config/-/merge_requests/50) to master. Verified source, target, SHA, title and description. Builds are disabled and the pipeline API returns HTTP 403. The user merged the MR; GitLab confirms merge commit 63da138c21d59ebc0e5bf306bc65dc46e77be668. Fetched master and confirmed the encrypted file matches commit 38c1024. The development team owns the production releases and verification.

## Task closure

The user closed DevOps-940 on 2026-12-09. YouTrack read-back confirmed `Fixed` and resolved status. DevOps preparation, configuration MRs, and the manual hardware nginx installation are recorded above. The releases and end-to-end production verification were assigned to the development team; those results were not independently checked by the agent. No further DevOps work remains in this task.

## Release 1.0.1 Nomad port failure

On 2026-12-09, all eight production `web` allocations for job version 0 failed on three Selectel clients with `Port "web_port" not found, check network block`. The [reported allocation](http://nomad.service.selectel.consul:4646/ui/allocations/e3427810-5a6b-d363-4e6a-aa6bd2dd1d44/youdo-call-masking-web) had an allocated host port. Its job spec and release tag `1.0.1` (`25e7c58`, also the observed remote master) declared both ports under `task.resources.network` while Docker referenced them through `config.ports`. Neither group had a group-level `network` block. The `svc` group was at count zero and has no runtime evidence.

Proposed moving `web_port` and `worker_port` into their respective group-level `network` blocks on branch `fix/nomad-group-ports` from `origin/master`. An offline `nomad job run -output` preview confirmed both labels matched the Docker and Consul service references and preserved counts `web=2` and `svc=0`. Production recovery is pending. This is a new release follow-up in the Selectel backlog.

The user supplied [userinsurance production HCL](https://gitlab.youdo.sg/youdo/vsk/youdo.userinsurance/-/blob/5e75a5d7c678d5a060edb703226da17f643dc742/devops/production.hcl#L134) as the working reference. At the fetched revision and in the active Selectel job version 50, group `web` declares a dynamic `api_port` mapped to container port 80. The Docker config, service, and health check reference that label. Both active web allocations were running. Call Masking uses the shared ASP.NET 10 base whose Dockerfile sets `ASPNETCORE_URLS=http://*:80`, and both entry points expose `/_/healthcheck`. The updated preview adds `to = 80` for both group ports. Offline parsing confirmed the mapping, matching labels, and existing health paths. Repository edits and deployment are pending.

The user confirmed the local edit (`Да`). Created `fix/nomad-group-ports` from the confirmed remote master SHA `25e7c58` in the clean existing checkout. The unstaged diff changes only `devops/production.hcl`. Offline `nomad job run -output` verified both dynamic group ports map to 80 and match the Docker and Consul labels. Comparing the complete parsed job before and after with only network fields excluded found no other differences. `git diff --check` passed. No commit, publication, or production run was performed. The Selectel backlog item remains open for recovery.

The user requested MR publication. The second-stage proposal uses `fix/nomad-group-ports` to `master`, commit `fix nomad port mappings`, and Ready title `DevOps-940 Fix Nomad port mappings`. The diff is one HCL file with 12 insertions and 8 deletions. GitLab CI Lint accepted the project configuration. Inspected shared rules at `2ed587d`: MR jobs build the three images and run .NET tests; test deployments are manual. Production deployment is manual on a semver tag. GitLab inspection found no open MR for the branch and identified the requesting user as assignee. The approved local edit and proposed publication are captured separately. Publication awaits the second confirmation.

The user approved the publication proposal (`Да`). The saved snapshot matched, the complete index showed only the reviewed HCL diff, and commit `2f000153504e7a6fc160e6eaf6d47776ce2cb5f2` matched the expected base and content. Pushed the new source branch and created [MR !6](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/merge_requests/6) as Ready. Independent read-back verified the source, target, title, description, commit, and assignee. [Pipeline 145112](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/pipelines/145112) was running at read-back. The Selectel backlog remains open for production recovery.

## Release 1.0.2 worker RabbitMQ URI failure

The production job runs tag `1.0.2` (remote master `00b99da`), job version 2. Both web allocations are healthy and the [worker allocation](http://nomad.service.selectel.consul:4646/ui/allocations/f12dc190-bcf2-c000-d1b9-d9eea2df761a/youdo-call-masking-worker) reaches the .NET startup, confirming the previous port failure no longer blocks container creation. The worker repeatedly exits with code 134. Filtered Nomad logs found three `System.UriFormatException` instances in stderr and no bus-start marker. Release source line 120 passes `RabbitMq:Url` to `new Uri()`. The Nomad template sources it from `.Data.url` at `secret/resources/rabbitmq`. The userinsurance, DocValidation, and KYC production HCL use `.Data.youdo_conn_string` for the same setting, and the active userinsurance job contains that reference. Vault values were not inspected.

Proposed replacing only the referenced Vault field with `.Data.youdo_conn_string` in the worker template, on `fix/call-masking-rabbitmq-url` from `origin/master` (`00b99da`). An offline Nomad preview parsed the proposed env template. The separate RabbitMQ recovery backlog item remains open. Production and repository files were not edited during diagnosis.

The user requested MR preparation and asked to keep checks minimal. Created the proposed branch from the verified remote master and applied the one-line HCL change. `git diff --check` passed. The project CI configuration and shared template revision are unchanged from the port MR. Prepared a Ready MR proposal to `master`, with commit `fix worker rabbitmq url` and title `DevOps-940 Fix worker RabbitMQ URL`. The publication snapshot is saved and awaits second-stage confirmation.

The user confirmed publication (`Да`). The saved snapshot matched, the complete index showed the reviewed one-line change, and commit `82e27fdd62d03dcbbb3db244c3fce00d07c34eca` matched the expected base and content. Pushed the new branch and created [MR !7](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/merge_requests/7) as Ready. Read-back confirmed the title, description, source, target, assignee, and commit. [Pipeline 145114](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/pipelines/145114) was running. Production recovery remains open in the Selectel backlog.

## Release 1.0.3 recovery

The user reported a successful release. Selectel Nomad read-back confirmed release `1.0.3`, job version 5, with both web allocations and the worker healthy and zero restarts. The active worker template uses `.Data.youdo_conn_string`. The [worker allocation](http://nomad.service.selectel.consul:4646/ui/allocations/83298a55-4ce1-cf14-5a37-30d704f6f58d/youdo-call-masking-worker) logged bus startup, and both Consul checks passed. Closed the RabbitMQ startup incident in the Selectel backlog.

## Release 1.0.3 internal Traefik route missing

The user reported `404 page not found` for `http://youdo-call-masking-web.proxy.youdo.local/_/healthcheck`. The exact Host returned HTTP 404 on all three production Traefik nodes. Both Consul-registered backends returned HTTP 200 on that path when reached directly. The live `youdo-call-masking-web` Consul service has no tags, and tag `1.0.3` (`ad51a2f`, also observed on master) has no Traefik tags for it. The working userinsurance service uses `traefik.enable=true` plus a Host rule. The monolith config and public nginx Exolve upstream both use the missing internal hostname. Public nginx intentionally returns 404 for the public health endpoint.

Proposed adding only the enable and internal Host router tags to the web Consul service in `devops/production.hcl` on `fix/call-masking-traefik-route` from `origin/master` (`ad51a2f`). Offline Nomad parsing confirmed the proposed tags, existing port and health path. Live routing repair is pending and tracked separately in the Selectel backlog. Repository and infrastructure configuration were not edited.

The user noted that comparable services already implement this routing and asked why it was missed. The original preparation verified Nomad job structure and exercised nginx with a mock backend. The monolith config established the exact internal Host before the first release, but the service's Consul tags were not compared with an existing Selectel service for that Host route. This comparison was possible before a live allocation existed. Passing Nomad and nginx checks covered their respective components and left the Consul-to-Traefik registration unverified.

The user requested MR publication after the local change proposal. Created `fix/call-masking-traefik-route` from verified master `ad51a2f` and applied only the two tags. `git diff --check` passed, and offline Nomad parsing verified both tags and the existing service port and health check. CI config and the shared template revision are unchanged from MR !7. Prepared a Ready MR proposal to `master`, commit `add internal traefik route`, and title `DevOps-940 Add internal Traefik route`. The publication snapshot is saved and awaits second-stage confirmation.

The user confirmed publication (`Да`). The saved snapshot matched, the complete index showed only the two Traefik tags, and commit `2ca67715b16a8ce5654f6c78ecfd45ae6e69bf67` matched the expected base and content. Pushed the new branch and created [MR !8](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/merge_requests/8) as Ready. Read-back confirmed the title, description, source, target, assignee, and commit. [Pipeline 145119](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/pipelines/145119) was running. Live route verification after rollout remains open.

## Internal Traefik route verified

On 2026-12-11 GitLab confirmed that [MR !8](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/merge_requests/8) merged on 2026-12-09. Tag `1.0.4` points to the merge commit `7ca6419a`. The [production deployment's start-services job](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/jobs/3362018) succeeded. A direct GET to `http://youdo-call-masking-web.proxy.youdo.local/_/healthcheck` returned HTTP 200 on 2026-12-11. The route item is complete.

## Worker Exolve forwarding URL

The user requested adding `Exolve__ForwardingUrl` to the worker and confirmed the local branch proposal. On `DevOps-940-worker-exolve-forwarding-url` from verified master `7ca6419`, added one line to the existing worker Vault template in `devops/production.hcl`. It uses the same callback URL and `exolve_webhook_token` field as web. Offline Nomad parsing confirmed one identical setting in each group's environment template, and `git diff --check` passed. The change is local and unstaged.

The user requested an MR. Prepared a Ready proposal to `master`, commit `set worker exolve forwarding url`, and title `DevOps-940 Set worker Exolve forwarding URL`. GitLab showed no existing MR for the branch. The CI config and shared template revision match the preceding MR: build and .NET test jobs run in the MR pipeline, and manual production jobs require a semver tag. The saved snapshot is awaiting second-stage confirmation.

The user confirmed publication (`Да`). The saved snapshot and complete staged diff matched the proposal. Pushed commit `bdd635c4a36e6baa5e65cbdc776ad239cbc28c6b` and created Ready [MR !9](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/merge_requests/9). Read-back verified the title, description, branches, assignee, and commit. Production delivery remains pending.

A subsequent read by MR IID confirmed the MR had already merged into `master` at `3bdff9b`. [MR pipeline 145130](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/pipelines/145130) was `canceling` at read-back.

The user requested a direct Nomad update while [release pipeline 145131](https://gitlab.youdo.sg/youdo/microservices/youdo-call-masking/-/pipelines/145131) was running. The active Selectel job `youdo-call-masking` in namespace `default` was release `1.0.4`, job version 8, index `28890667`, and the worker lacked the setting. The scheduler dry-run of the one-line template change showed one worker replacement and two in-place web updates with no web configuration diff or failed placements. Proposed registering that update with an enforced job index after rechecking rollout state. Production registration is awaiting per-action confirmation.
