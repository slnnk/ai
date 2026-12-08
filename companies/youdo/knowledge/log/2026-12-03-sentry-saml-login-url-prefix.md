---
system: sentry
status: verified
checked: 2026-12-07
tags: []
---
# Sentry SAML login returns HTTP 500

## Findings

GET /auth/login/sentry/ returned the sign-in form. Three POST requests returned HTTP 500 at 23:48–23:50 MSK. Sentry web 26.8.0 logged `sp_acs_url_invalid,sp_sls_url_invalid`. Its SAML provider builds both URLs from system.url-prefix. The application option resolved to an empty string in the production web pod although the database held https://sentry.youdo.com. The mounted config defined only system.internal-url-prefix and the external prefix environment variable was absent.

## Status

Diagnosed read-only. Proposed supplying the external URL through the managed configuration, then verifying the generated SAML metadata and the sign-in flow. No rollout performed.

## Loop alert delivery failure

On December 7, the Loop channel `errors-ydb` and the n8n delivery table both showed the last successful delivery on December 3 at 20:42:28 MSK. Sentry continued ingesting events for the B2B projects. The `youdo-business-backend` workflow triggered the Loop integration, and the taskworker logged `send_and_save_webhook_request.got_client_error_400`.

The n8n workflow [Sentry to Loop](https://n8n.youdo.com/workflow/ECIg1wE6HbVHlFz1) requires absolute URLs beginning with `https://sentry.youdo.com/` in `data.event.url` and `data.event.web_url`. Four stored webhook inputs contained relative URLs in both fields. Execution 1107999 started immediately before a matching HTTP 400 in the Sentry taskworker log. The validation branch returns `Unsupported Sentry alert` before the Loop delivery node. Both the web and taskworker runtimes returned an empty `system.url-prefix` despite the database option retaining the public URL.

The current web, default taskworker and error post-process pods were created around 20:49 MSK on December 3 from existing ReplicaSets. Helm remained at revision 58. Pod recreation was close to the delivery cutoff. The reason for the recreation and the exact moment the effective option became empty remain unverified. The `ssr-node` channel change at 23:58 occurred after the cutoff.

Read-only diagnosis. Delivery verification after the managed URL correction is included in the existing [Sentry backlog item](../../../../TODO.md#sentry).

## SAML and ingestion recheck on December 7

The login form returned HTTP 200 on GET. At 18:20:26 MSK the Sentry web log recorded `sp_acs_url_invalid,sp_sls_url_invalid` after a sign-in attempt. The six projects routed to `errors-ydb` had 61 issue groups with fresh events over the last hour as of 18:24 MSK. The most recent event was in `youdo-business-backend` at 18:24:07 MSK.

## Persistent configuration

The production module in `infra-tf/prod/sentry.tf` at local `origin/master` (`ec05f3e`) loads `prod/config/sentry-values-v32.yaml`. In a local render of chart `33.8.0`, adding `system.url-prefix: https://sentry.youdo.com` under `config.configYml` populated the shared ConfigMap `sentry-sentry` and changed the pod-template checksum for both web and default taskworker. The rendered internal URL remained `http://sentry-web:9000`. Existing Kafka and Nginx Helm values warnings appeared in both renders. The configuration change remains a proposal.

## DevOps-936 merge request preparation

The user requested MR preparation for [DevOps-936](https://youtrack.youdo.com/youtrack/issue/DevOps-936). Proposed `sysadmins/infra-tf`, branch `DevOps-936-sentry-url-prefix` from `origin/master` (`ec05f3e`, verified against origin). GitLab showed no open MR for the proposed branch, and the branch was absent locally and remotely. The existing checkout is on `DevOps-888-infra-state-a` with an unrelated uncommitted change in `dev/main.tf`. The base also changes that file, which makes a separate worktree the proposed route. Awaiting explicit branch and worktree approval.

The user confirmed the branch, base and separate worktree. Created `/home/slnnk/git/infra-tf-DevOps-936` and added the public URL to the selected production values file. The original checkout still has its `dev/main.tf` modification. The full diff adds two lines and the index is empty. YAML comparison, `git diff --check` and the Helm render checks passed. The original and edited renders both reported the same Kafka and Nginx values warnings.

Prepared a Ready MR titled `DevOps-936 Set the public Sentry URL`, commit subject `set the public Sentry URL`, source `DevOps-936-sentry-url-prefix` and target `master`. The proposal, exact description, diff and snapshot are under `~/ai-data/gitlab-workflow/DevOps-936/infra-tf/`. Branch and MR pipelines can run Code Review from the shared template, including automated comments on the MR. The MR triggers `validate:prod` and `plan:prod`. The `apply:prod` job is manual. Awaiting publication approval.

The user confirmed publication. The snapshot matched, and the full staged and committed diffs matched the reviewed patch. Pushed commit `083b06ab3b5fc82df67d0a2ccd3a404d42fff0cf` and created [MR 226](https://gitlab.youdo.sg/sysadmins/infra-tf/-/merge_requests/226). GitLab verified the commit, title, body, source, target, Ready state and assignee. [Pipeline 144949](https://gitlab.youdo.sg/sysadmins/infra-tf/-/pipelines/144949) was running at verification. The existing backlog item remains open for rollout and checks of SAML and Loop delivery.

## Production apply observation

The user supplied [apply job 3353925](https://gitlab.youdo.sg/sysadmins/infra-tf/-/jobs/3353925). It is running from merged master commit `34c1b8e6`. The shared ConfigMap contains the external URL and the web deployment has a new Ready pod. The public SAML metadata endpoint returned HTTP 200 with HTTPS ACS and SLS URLs on `sentry.youdo.com`. This verifies metadata, while end-to-end account sign-in remains untested. Helm revision 59 was pending its Kafka provisioning hook before recreating the default taskworker and other hook deployments. Loop had no fresh delivery at this checkpoint.

The user subsequently verified successful SAML sign-in. At that checkpoint, `apply:prod` and Kafka provisioning were still running, the previous default taskworker pod was still present, and no new Sentry post had arrived in `errors-ydb`. The remaining delivery check is tracked in the existing Sentry backlog item.

The GitLab apply finished successfully on December 7 at 19:02:39 MSK. Terraform reported five changed resources, zero added and zero destroyed. Sentry Helm revision 59 reported `deployed`. The replacement relay, ingest, post-process and default taskworker pods were Ready. The immediate Loop check still found no new post.

The first new [Sentry alert in errors-ydb](https://youdo.loop.ru/youdo/pl/i85gfizmo7f1tricoppeb6xouw) arrived at 19:05:57 MSK. The n8n delivery table independently recorded success at the same second. With the user-confirmed SAML login, both recovery checks are complete. Prepared a short YouTrack comment draft at the user's request. The issue had no previous comments when checked.

The user removed the sentence giving the first alert's timestamp and explicitly approved posting the shortened comment. Published [comment 74-125938](https://youtrack.youdo.com/youtrack/issue/DevOps-936#focus=Comments-74-125938.0-0) and verified its exact text through the API. The final draft and receipt are in the DevOps-936 task directory. The timestamp omission applies to this comment.

The user closed DevOps-936. YouTrack readback confirmed state `Fixed` and a populated resolution timestamp. The local backlog item was already complete.
