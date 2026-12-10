---
system: nexus
status: verified
checked: 2026-12-10
tags: [incident, zabbix, usage]
---
# Nexus request limit incident 93956044

## Task

Investigate Zabbix event 93956044 and attribute the excess traffic on December 10. Related work is tracked in [DevOps-904](https://youtrack.youdo.com/issue/DevOps-904).

## Context

All times are MSK. The [Zabbix event](http://zabbix-selectel.youdo.local/tr_events.php?triggerid=595190&eventid=93956044) opened at 14:05:35 with 93,394 requests. Its item reads the Nexus Usage Center trailing 24-hour figure. Both Zabbix and Nexus reported 104,407 after 15:05. The Nexus component count was 16,186 of 40,000.

## Actions

Read the Zabbix event and item history, Nexus metrics and two days of Nexus access logs. Counted all methods and statuses on repository endpoints. The window ending at 15:00 matched Nexus exactly at 104,407. Compared December 9 and 10 from 10:00 to 15:00. Correlated minute bins with GitLab job intervals from all ten runners, with zero skipped runners or collector errors. Read seven monolith traces, six Business gate traces and four failed Docker build traces.

## Findings

December 10 logged 54,434 requests from 10:00 to 15:00, versus 13,298 on December 9. Four disjoint groups explain 37,365 of the 41,136 additional requests (90.8%).

| Source or client | December 9 | December 10 | Increase |
|---|---:|---:|---:|
| Monolith builds, legacy NuGet and npm | 0 | 17,622 | 17,622 |
| .NET workload manifests, NuGet Client V3/6.11.2 | 5,980 | 15,262 | 9,282 |
| Docker requests to Business image paths | 3,913 | 11,254 | 7,341 |
| Node 26/npm 12 traffic matching Business gates | 0 | 3,120 | 3,120 |

- Seven monolith `build`/`build_release` runs cover all 12,078 legacy NuGet requests and 5,544 legacy npm requests. Their traces all show successful restoration of both GitLab caches and subsequent NuGet downloads. The five-hour cutoff clips the npm phase of the seventh build, which produced another 924 requests in the 15:00 hour. Example isolated windows include [3364646](https://gitlab.youdo.sg/youdo/youdo/-/jobs/3364646) with 1,714 NuGet and 924 npm requests, and [3365328](https://gitlab.youdo.sg/youdo/youdo/-/jobs/3365328) with 1,742 NuGet and 924 npm requests. Two pairs overlap, limiting individual job allocation.
- Business rose from 117 jobs across 9 pipelines to 281 across 26. The nine image build targets ran 21 times each. All 15,262 workload requests from NuGet 6.11.2 overlap Business build/test jobs at minute granularity. The shared gateway and common anonymous NuGet client prevent unique per-job attribution. The four npm bursts each contain 780 requests. Gate [3364675](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3364675) is isolated among the Business gates and has a cache miss. The other three bursts overlap gates, including two short attempts in [145218](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/pipelines/145218) and a cache-miss run [3366423](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3366423).
- The reconciled rolling window includes NuGet 59,606 (32,576 workload checks), Docker 27,060, npm 14,348, Maven 3,391 and raw 2.
- Between 15:13:32 and 15:20:16 Nexus returned 23 HTTP 403 responses to Docker layer upload POSTs for Business. The blocked-request metric also reported 23. Nine image jobs failed in [master pipeline 145241](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/pipelines/145241). Four inspected traces explicitly state the Community Edition usage limit, including [3367751](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3367751).

## Changes

Read-only production and GitLab checks. Local incident documentation and system map updated.

## Status and risks

Source diagnosis completed. Zabbix still showed the event active on the last check. Existing DevOps-904 TODO actions cover workload advertising, residual monolith traffic and Business cache and Docker analysis. No remediation or retries were run. No background operations remain.

At 15:30 MSK, Nexus still reported 104,407 requests. The 16:00 rolling window will shed 11,264 requests from December 9 15:00–16:00. December 10's replacement hour had logged 2,145 requests by the consultation, implying 95,288 before additional traffic. Up to 4,711 more requests before 16:00 would still leave the rolling count below 100,000. The expected Zabbix refresh around 16:05 is an estimate based on the observed hourly cadence. Check the refreshed value before retrying publication. The 90,000 Zabbix threshold can keep the alert active after the 100,000 publication limit clears.

## Rolling 24-hour project attribution

The access logs recorded 102,948 requests in the rolling window ending December 10 at 15:31:19 MSK. The last logged repository request at collection was 15:23:54. This direct count has a different cutoff from the hourly Nexus Usage Center sample of 104,407. GitLab returned 903 jobs overlapping the log window across ten runners, with zero skipped runners or collector errors. Counts below are disjoint.

| Project or traffic | Requests | Evidence |
|---|---:|---|
| Monolith `youdo/youdo` | 34,277 | 22,265 NuGet CLI requests and 12,012 npm requests align with 13 builds. All 13 restored both caches and still requested packages from Nexus. |
| `youdo.business` | 23,523 | 20,403 requests for Business Docker image paths, plus 3,120 npm requests matching Business gates. |
| `youdo-call-masking` | 671 | Docker image paths |
| `youdo-chat-agent` | 572 | Docker image paths |
| `moderation-monitoring` | 314 | Docker image paths |
| `youdo-business-tochka-proxy` | 303 | Docker image paths |
| `youdo.userinsurance` | 240 | Docker image paths |
| `docvalidation` | 224 | Docker image paths |
| `antifraud2` | 210 | Docker image paths |
| `fns` | 179 | Docker image paths |
| `escrow.tinkoff` | 176 | Docker image paths |
| `bruteforcingdetector` | 171 | Docker image paths |
| `youdo.content` | 151 | Docker image paths |
| `attribution` | 130 | Docker image paths |
| `cerberus2` | 124 | Docker image paths |
| `badgekeeper` | 105 | Docker image paths |
| `chat-content` | 81 | Docker image paths |
| `kyc` | 20 | Docker image paths |
| `sysadmins/devops-tools` | 7 | Docker image paths |
| `blacklistedemailchecker` | 2 | Docker image paths |
| `pechkin` | 1 | Docker image paths |
| Unattributed .NET workload manifests | 31,541 | All 29,497 requests from NuGet 6.11.2 overlap Business build/test jobs at minute granularity. Nexus sees a shared gateway, so overlap alone cannot establish the caller. |
| Other unattributed requests | 8,286 | 4,769 NuGet, 3,386 Maven, 129 npm and 2 raw |
| Unattributed Docker requests | 1,640 | No image name in the path |
| **Total** | **102,948** | |

Docker paths identify the image project. They do not identify the job or workload that requested the image.

The 20,403 requests for Business Docker image paths included 15,192 HEAD checks (14,982 blobs and 210 manifests), 1,056 GETs (934 blobs and 122 manifests), 3,287 POST/PATCH/PUT calls in layer upload sessions, 688 manifest PUTs and 180 manifest DELETEs. The `docker` repository handled all 16,248 reads. `docker-hosted` handled the 4,155 writes, including the 23 rejected upload POSTs. By image path, the largest counts were business-internal-api (2,393), worker (2,382) and business-api (2,371). The 3,120 npm requests were all successful tarball GETs in four equal bursts. All 29,497 workload manifest GETs by NuGet 6.11.2 overlapped Business build/test jobs, with 15,847 HTTP 200 and 13,650 HTTP 404. Caller attribution remains unavailable behind the shared gateway.

All 14,982 blob HEADs used the `gitlab` account and Docker 28.3.0. Of those, 14,670 occurred in the same minute as a manifest PUT or blocked layer-upload POST for the same image and client. The other 312 were in the adjacent minute. Nexus confirmed the blob existed for 14,646 HEADs (97.8%). In [business-internal-api job 3367188](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/jobs/3367188), BuildKit recorded 14 cached steps. The two pushes at the end of the job still issued 45 blob HEADs, 44 of which returned 200, and two manifest PUTs. Business CI pushes the pipeline image tag and the branch tag separately. Local BuildKit caching saves build work. The registry still receives layer-existence checks at push time.

The 13 monolith builds used four GitLab MR refs: [!10153](https://gitlab.youdo.sg/youdo/youdo/-/merge_requests/10153) had six (3362024, 3363285, 3363611, 3365872, 3366668, 3367736), [!10165](https://gitlab.youdo.sg/youdo/youdo/-/merge_requests/10165) had five (3362481, 3363291, 3363616, 3365877, 3366673), [!10166](https://gitlab.youdo.sg/youdo/youdo/-/merge_requests/10166) had one (3364646), and [!10167](https://gitlab.youdo.sg/youdo/youdo/-/merge_requests/10167) had one release build (3365328).

## Monolith cache diagnosis

Read all 13 exact GitLab job SHAs in the existing checkout after fetching those objects. Every revision contains the npm cache patch and the Cake `NoCache = true` setting. Both GitLab archives extracted successfully in all 13 traces. The separate Cake restore runs before `dotnet restore --packages ./nuget-packages` and does not receive that packages directory. The legacy restore made 22,265 successful GETs, including 11,761 `.nupkg` downloads and 10,504 other NuGet GETs. In job [3364646](https://gitlab.youdo.sg/youdo/youdo/-/jobs/3364646) all 1,714 GETs match the Nexus log.

The npm archive contains `build/cache/npm/`, while the MSBuild targets check a marker under `node_modules` to decide whether to run installation. The targets still run `npm install` in CI. The 12,012 npm requests consist of 11,986 successful tarball GETs covering 505 distinct URLs, and 26 audit POSTs rejected with HTTP 400. This corrects the earlier shape-based classification of all 12,012 as tarball requests. Across the 13 builds this is 922 tarball GETs and two audit POSTs per build on average, with exact counts in isolated windows. The historical paired result was 2,835 to 924 requests with the npm cache change. The restored archive and `prefer-offline` alone do not establish why these tarballs were repeatedly fetched, and no new cache experiment was run.

Git history dates the separate Cake restore to at least July 11, 2017, in [`d8047d68cfe1`](https://gitlab.youdo.sg/youdo/youdo/-/commit/d8047d68cfe118f3f33f6811f8e541532e3818dd). The restore with `NoCache = true` was added to the modern CI Cake scripts on May 11, 2023, in [`10cd9b9b411a`](https://gitlab.youdo.sg/youdo/youdo/-/commit/10cd9b9b411ab240e923e6bd9a82c635cc054b70) in `devops/cake/solutions.cake`. The same call moved into `devops/cake/build.cake` on May 15 in [`d90fa75227a`](https://gitlab.youdo.sg/youdo/youdo/-/commit/d90fa75227afd3191ead6097a347aac07d553940). This predates the December incident and the October npm cache change.

## DevOps-904 monolith MR preparation

The user requested a monolith fix for the Cake NuGet restore and background .NET workload requests, with an MR prepared. The first approval proposal is `youdo/youdo`, existing checkout `~/git/youdo`, new branch `DevOps-904-reduce-monolith-nexus-requests` from freshly fetched `origin/master` at `ebd7d4cfbde2016849a4a426daf72bba6ee4459d`. The current checkout was clean on `DevOps-924-ci-migrations`. The proposed branch was absent locally and remotely, and no open MR uses it.

The user approved that branch and base in the existing checkout before edits. The change removes Cake's explicit cache bypass, persists the NuGet HTTP cache separately for `build` and `build_release`, and points Cake to the existing GitLab-cached `nuget-packages` directory. CI disables background workload manifest downloads through `DOTNET_CLI_WORKLOAD_UPDATE_NOTIFY_DISABLE=true`. Package and npm cache destinations, restore order, Windows publish targets and release rules were preserved.

GitLab CI Lint passed with zero warnings and errors. A structural comparison confirmed that only the requested cache settings, workload flag and Cake restore argument changed. `git diff --check` passed. A localhost fixture using the repository's NuGet CLI 6.5.0 showed a package GET on a cold restore and on the HTTP-cache-only and legacy controls. A second restore with an empty install destination and the shared global package cache issued zero HTTP requests. A full monolith build and live Nexus traffic measurements still require CI.

Prepared commit message `reduce monolith requests to nexus` and Ready MR title `DevOps-904 Reduce monolith requests to Nexus`. The diff, exact body and snapshot are in `~/ai-data/gitlab-workflow/DevOps-904/youdo/` under `monolith-nuget-workload-*`. The actual master-target rules and a comparable pipeline 145197 confirm that opening the Ready MR starts `test`, `build`, `build_docker` and `publish`. These jobs push 20 images to `registry.youdo.sg/youdo/youdo`, push a Git tag and call Lenochka after successful prerequisites. `merge master` stays manual and production-target jobs are excluded for this MR. After reviewing these effects, the user chose to keep the prepared MR local. The patch remains unstaged on the local task branch. No commit, push, MR creation or pipeline run occurred.

## DevOps-941 MR preparation

The user supplied [DevOps-941](https://youtrack.youdo.com/issue/DevOps-941) as the tracker issue for the monolith change and explicitly approved renaming the local task branch. YouTrack confirmed the issue concerns the Nexus CE request limit. The earlier DevOps-904 proposal is superseded for this patch. The branch is now `DevOps-941-reduce-monolith-nexus-requests` in the same checkout at the same base `ebd7d4cfbde2016849a4a426daf72bba6ee4459d`, still matching freshly fetched `origin/master`. The diff is byte-identical to the patch validated for DevOps-904.

The proposal targets `master`, uses commit message `reduce monolith requests to nexus` and MR title `DevOps-941 Reduce monolith requests to Nexus`. The description now links DevOps-941. The approved local branch, diff and proposal were captured in `~/ai-data/gitlab-workflow/DevOps-941/youdo/` under `monolith-nuget-workload-*`. The Ready MR publication effects are the same as previously reviewed. The patch and MR proposal remain local, consistent with the earlier decision. No commit, push or MR creation occurred.

## DevOps-941 repeated npm downloads

The user reopened the residual npm diagnosis. All 13 incident builds used identical blobs for the Moderation and Venus npm v1 lockfiles. Joining the 11,986 tarball GETs to those lockfiles matched all 505 URLs. Every URL had a SHA-1 integrity entry with a public `registry.npmjs.org` resolved URL. There were 11,765 GETs to 488 URLs represented only by SHA-1 and 221 GETs to 17 URLs represented by both SHA-1 and SHA-512 entries. Eight inspected job traces show successful recovery of the same GitLab cache key and another archive of 11,924 entries, along with two npm installs.

Node 8.17.0 ships npm 6.13.4, pacote 9.5.11 and make-fetch-happen 5.0.2. In this version the first tarball lookup uses the lockfile digest. With a public resolved URL and a different configured registry, pacote uses the configured registry's manifest. The live Nexus packuments for `has-flag@3.0.0`, `extend-shallow@2.0.1` and `define-property@0.2.5` report SHA-512 integrity and a Nexus tarball URL. npm stores the fetched bytes under that SHA-512. On the next build, lookup by the unchanged SHA-1 misses and the tarball is fetched again. Cached packuments explain the absence of metadata GETs on the warm run.

A localhost experiment replayed the actual Nexus `has-flag@3.0.0` tarball with the incident npm version. Both the SHA-1 in the Moderation lockfile and the SHA-512 in Nexus metadata matched the received bytes. The simulated warm build started in a fresh directory with only npm's cache retained. With the original public URL and SHA-1, it sent one tarball GET and zero metadata GETs. Changing only lockfile integrity to the verified SHA-512 gave zero tarball GETs on the warm build. Two additional controls gave zero warm tarball GETs when the registry used SHA-1 or when the SHA-1 lockfile URL already pointed to the configured registry. Audit POSTs remained separate. The same results were reproduced with a synthetic package. No full monolith test or CI run was performed. The pending repository patch was verified byte-for-byte unchanged.

## DevOps-941 npm lockfile fix

The user approved replacing the legacy npm integrity digests on the existing DevOps-941 branch. Downloaded 600 unique tarballs from the public URLs already recorded in the lockfiles and verified the old SHA-1 against every archive before calculating SHA-512. Eighteen archives also matched a SHA-512 previously present for the same URL. Updated 590 integrity entries in Moderation and 455 in Venus. Independent structural and textual comparisons confirm that integrity values are the only lockfile changes. Versions, URLs, dependency trees, key ordering and formatting were preserved. All 505 tarball paths from the incident had a SHA-1 entry converted.

The preexisting NuGet and workload changes are byte-identical to their prior reviewed patch. GitLab CI Lint passed with zero warnings and errors. The MR remains local under the existing publication decision.

With npm 6.13.4 and lifecycle scripts disabled, a localhost proxy run installed Moderation from a cold cache with 759 tarball GETs. The old lockfile made 469 tarball GETs on a repeat installation. The updated lockfile made zero tarball GETs from an identical copy of the populated cache. The 828 installed package manifest paths, names and versions matched in both warm runs. The one audit POST remained. The full local Venus run timed out during cold cache population, and the archive prefetch retry was stopped. A test with Venus's real `has-flag@3.0.0` entry independently verified that the update cut warm GETs from one to zero. Full GitLab builds and end-to-end live Nexus savings remain unverified. No local test process remains.

The superseding local proposal is `~/ai-data/gitlab-workflow/DevOps-941/youdo/monolith-nexus-fixes-*`. It includes all four task files, with no change to publication effects. The 440 KiB patch and 64 KiB compressed integrity ledger `npm-integrity-verification.json.gz` are retained alongside it for MR review and independent audit. The ledger contains archive URLs, sizes and verified digests. No tarball copies are retained for this change.

## DevOps-941 publication

The user explicitly approved committing, pushing and opening the Ready MR after reviewing the expanded four-file diff, exact title and description, verification limits, source and target, and automatic registry, tag and Lenochka effects. The pre-staging snapshot matched. The entire staged diff matched the reviewed patch byte-for-byte, and the commit reproduced the same diff. Pushed only `DevOps-941-reduce-monolith-nexus-requests` with commit `b18d00ed120e193d0b978f2e3a3ea8cdfce082a2` and created [MR 10168](https://gitlab.youdo.sg/youdo/youdo/-/merge_requests/10168) to `master`. A separate GitLab read-back verified the source SHA, target, exact title and description, Ready status and assignee.

[Pipeline 145248](https://gitlab.youdo.sg/youdo/youdo/-/pipelines/145248) was running for that SHA. Build 3368275 was running, test 3368274 pending, and Docker publish and tag jobs were still created. No merge, manual job, deployment or CI retry was requested or performed. The post-publication pipeline and Nexus traffic are the next evidence for the existing measurement work.

## DevOps-941 first GitLab build verification

GitLab [build 3368275](https://gitlab.youdo.sg/youdo/youdo/-/jobs/3368275) succeeded on runner 106 at commit `b18d00ed120`. It ran from 16:10:27 to 16:29:06 MSK, took 18m39s and uploaded `artifacts.zip`. Compared with [build_release 3365328](https://gitlab.youdo.sg/youdo/youdo/-/jobs/3365328) from the exact base `ebd7d4cfbde2` on runner 106, the old Cake NuGet CLI logged 1,742 GETs and the new trace logged nine (five package downloads and four other requests). The Nexus access log matched both counts. Legacy npm tarball GETs fell from 922 to zero, with two audit POSTs in each window. These two clients fell from 2,666 to 11 requests (99.6% lower).

The existing NuGet package and npm cache archives were restored. The new `nuget-http` key had no archive on its first run, then the job created it with 18 entries. Therefore the measured gain already includes a cold HTTP cache. The ten-runner inventory had no errors or skips and found no other monolith build in the new window. Monolith test 3368274 began after the npm activity and ran in parallel with the final part of the build.

The shared Nexus access log had 1,092 workload-manifest GETs with NuGet 6.11.2 in the new window. All overlapped Business build/test jobs and the shared gateway hides individual callers. The job-level workload suppression effect could not be independently measured from those aggregate logs. At the last read the rolling Usage Center value was 97,991, and pipeline 145248 was still running. Build Docker was pending and test was running. These checks were read-only and no local operations remain.

## DevOps-941 comment draft

Prepared the monolith changes and measured result as a Russian Markdown comment for DevOps-941. The exact draft is in `~/ai-data/gitlab-workflow/DevOps-941/youdo/youtrack-monolith-result-comment.txt`. A YouTrack GET found zero existing comments. The MR and both build links were verified in GitLab. The draft reports the measured reduction for Cake and npm separately from the workload configuration change. No comment was posted.

The user asked to add the preceding 24-hour count from the project attribution table. The draft now includes 102,948 total requests, with 34,277 (33.3%) attributed to 13 monolith builds. The rest of the comment was preserved.

The user explicitly approved posting the updated draft. Immediately before publication, a GET found no existing comments. The POST returned HTTP 200 and created [comment 74-126049](https://youtrack.youdo.com/youtrack/issue/DevOps-941#focus=Comments-74-126049.0-0). A separate GET verified the exact approved text. The local receipt is `~/ai-data/gitlab-workflow/DevOps-941/youdo/youtrack-monolith-result-comment-receipt.json`.

## Business workload configuration review

The user asked how to disable background workload manifest downloads in Business. On freshly fetched `youdo.business` master `7415870e121a`, the `dotnet-unit-tests` job runs `dotnet restore` and `dotnet test` directly. The five backend images use the local `devops/Dockerfile.backend` SDK stage through `.dotnet-build-docker-b2b-backend`. The four SPA images use the local `devops/Dockerfile` SDK stage through `.dotnet-build-docker-b2b`. Both paths select SDK 8.0 in the project's CI variables.

A project-scoped change would add `DOTNET_CLI_WORKLOAD_UPDATE_NOTIFY_DISABLE: "true"` to the existing GitLab CI variables and `ENV DOTNET_CLI_WORKLOAD_UPDATE_NOTIFY_DISABLE=true` to the SDK stage in each local Dockerfile. The existing final stages start from a separate runtime base. GitLab job environment variables do not automatically reach Docker build stages. This controls background advertising downloads and preserves ordinary NuGet restore and builds. Source inspection only, with no Business repository edits.

## DevOps-941 Business Docker build change

The user approved point 2 only on the new `DevOps-941-disable-workload-downloads` branch in `youdo/microservices/youdo.business` from `origin/master` at `7415870e121a`. Added one `ENV DOTNET_CLI_WORKLOAD_UPDATE_NOTIFY_DISABLE=true` instruction to each local Dockerfile SDK stage with no other changes. Both Dockerfiles parsed with their configured BuildKit frontends using `--call=targets`. The diff and GitLab CI Lint passed. Full image builds and Nexus measurements were not run locally.

The user approved commit, push and Ready MR creation with the nine automatic image builds and two Nexus tags per image. The pre-staging snapshot and staged diff matched the reviewed patch. Commit `156ef132dae2405227ae5bb8a0006e7436b4933b` was pushed to the task branch. [Business MR !4021](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/merge_requests/4021) targets `master`. A separate GitLab read-back verified the exact SHA, title, description and Ready status. [Pipeline 145258](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/pipelines/145258) was created for the MR. No merge or deploy job was performed. The patch and proposal are under `~/ai-data/gitlab-workflow/DevOps-941/youdo.business/`.

## DevOps-941 shared .NET v3 templates

The user approved the new `DevOps-941-disable-workload-downloads` branch in `sysadmins/devops-tools/gitlab-ci-templates` from `origin/master` at `2ed587dac9d9`. Added `DOTNET_CLI_WORKLOAD_UPDATE_NOTIFY_DISABLE: "true"` to `v3/.dotnet-vars.yml` and `ENV DOTNET_CLI_WORKLOAD_UPDATE_NOTIFY_DISABLE=true` to the SDK stage in `v3/files/dotnet.Dockerfile`. Structural checks confirmed only two added lines, the final image stage still uses a separate base, and the Business direct test job inherits the variable through `v3/.dotnet.yml`. BuildKit parsed the Dockerfile. GitLab CI Lint passed for the repository configuration and a temporary configuration containing the updated variable template.

The user approved staging, commit, push and Ready MR creation after seeing the exact diff, title, description and CI effects. The staged and committed diffs matched the saved proposal. Pushed `7fcf81004c4eab030c5ff6472b9c1230c0e0f6c4` and opened [templates MR !100](https://gitlab.youdo.sg/sysadmins/devops-tools/gitlab-ci-templates/-/merge_requests/100) to `master`. A separate GitLab read-back verified the title, exact body, SHA and Ready status. Both repository CI jobs filter for changes under `ai-review/` or to `.gitlab-ci.yml`. The MR pipeline list was empty as expected. No merge was performed. Changes to live v3 consumers and their Nexus traffic remain unverified. The patch and proposal are under `~/ai-data/gitlab-workflow/DevOps-941/gitlab-ci-templates/`.

## DevOps-941 Business and templates merged

The user reported merging both workload MRs. GitLab independently confirmed [templates !100](https://gitlab.youdo.sg/sysadmins/devops-tools/gitlab-ci-templates/-/merge_requests/100) merged into `master` at 16:58:45 MSK (`13d4248ba1a`) and [Business !4021](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/merge_requests/4021) merged into `master` at 16:59:34 MSK (`ae125dfec25`). Raw-file checks at both merged SHAs verified the declared variable and all three SDK-stage `ENV` settings.

The templates change has no pipeline for these paths. Business MR pipeline 145258 and post-merge master pipeline [145260](https://gitlab.youdo.sg/youdo/microservices/youdo.business/-/pipelines/145260) were both canceled before their build jobs started. No deployment job ran in 145260. Runtime workload reductions are still unmeasured, and no retry or deployment was initiated.

## DevOps-941 Business and templates comment draft

Prepared a separate Russian Markdown draft about Business traffic and the two workload MRs, following the existing monolith comment. The exact draft is `~/ai-data/gitlab-workflow/DevOps-941/youdo.business/youtrack-business-workload-comment.txt`. A YouTrack GET found the existing monolith comment and no comment about Business or the templates. GitLab independently confirmed both merges and both canceled Business pipelines. The draft reports the 24-hour baseline and treats the workload reduction as unmeasured.

The user explicitly approved posting the draft. The POST returned HTTP 200 and created [comment 74-126050](https://youtrack.youdo.com/youtrack/issue/DevOps-941#focus=Comments-74-126050.0-0). A separate GET verified the exact approved text. The receipt is `~/ai-data/gitlab-workflow/DevOps-941/youdo.business/youtrack-business-workload-comment-receipt.json`.

## DevOps-941 closed

The user reported closing DevOps-941. A read-only YouTrack check verified `Fixed` and `isResolved=true`. GitLab also confirmed [monolith !10168](https://gitlab.youdo.sg/youdo/youdo/-/merge_requests/10168) merged to `master` as `0e1e24404f2`. This closes the incident task after all three MRs were merged and both comments were posted. The recorded Business pipeline cancellation remains a verification limit.

## Portable lesson

none
