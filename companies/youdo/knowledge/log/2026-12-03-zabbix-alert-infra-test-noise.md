---
system: zabbix
status: verified
checked: 2026-12-03
tags: []
---
# Test infrastructure channel notification volume

## Task

Assess ten days of [test infrastructure notifications](https://youdo.loop.ru/youdo/channels/alert-infra-test) and identify changes for discussion.

## Evidence

Read channel history backwards with the Mattermost API before cursor until the start boundary. Counted 459 distinct post IDs between November 23 and December 3 at 23:29 MSK. Grouped Sentry notifications by issue ID and Zabbix notifications by source event link, using the embedded event times for duration.

- Sentry ssr-node generated 202 posts for five issues. Issues 34146, 27280 and 17996 accounted for 69, 68 and 62 posts respectively.
- Zabbix generated 257 posts for 133 distinct events. Both transitions were visible for 123 events, only PROBLEM for six and only OK for four. One repeated PROBLEM shared the same event link.
- Disk accounted for 113 posts, including 64 on ipsec-vm and 28 on nomad-agent-test-01. The latter had a low-space episode lasting seven days and fourteen hours. The last critical report showed 90.64% used.
- Load on rabbitmq-test01 generated 34 pairs, median ten minutes, longest 91 minutes. Memory on nomad-agent-test-01 generated 22 pairs, median seven minutes, longest 35 hours 21 minutes.
- The blog web check generated 24 posts. Eleven paired events lasted 43 to 102 seconds. One further event had no matching recovery in the window. Remaining notifications comprised four certificate recoveries and four Sentry endpoint web-check messages.

## Status

Channel evidence only. No changes applied. Routing ssr-node to its owner would have removed 44% of this channel volume. Disk capacity investigation takes priority over notification tuning. See [proposal in the backlog](../../../../TODO.md#zabbix).

## Agent 01 disk check at 23:34 MSK

Read-only SSH confirmed the alert host at 10.18.26.34. Root used 82,562 MiB with 8,601 MiB available (91%). Containerd used 70,102 MiB, including 56,453 MiB of overlay snapshots and 13,633 MiB of content. Docker reported 105 active images, 143 running containers and zero reclaimable bytes. The largest writable layer belonged to mssql-test14 (9.74 GB). Its YouDoLogsExceptions.mdf occupied 7,689 MiB under /var/opt/mssql/data in the container filesystem. The file size does not establish database utilization or growth rate. Nomad used 8,501 MiB, including 3,398 MiB of subcategory-predictor models. Host /var/log used 292 MiB. No cleanup performed. The ipsec-vm check in the linked proposal remains open.

## Approved test14 exception history cleanup

The user approved truncating dbo.Exceptions and requested a 256 MiB data file. Confirmed the live mssql-test14 container port mapping before connecting. TRUNCATE completed and the immediate count was zero. DBCC SHRINKFILE returned 32,768 pages. File stat confirmed 268,435,456 bytes. Root available space rose from 9,009,553,408 to 16,749,555,712 bytes (91% to 83% used). This resolves the requested one-time cleanup.

## Production-domain checks on the test Zabbix instance

Read-only API inventory on December 3 found five enabled hosts in Sites attached to Template Website. Six enabled web scenarios resolve HOST.HOST to production-domain targets: blog.youdo.com HTTPS root every minute, cash/freelance/sentry.youdo.com HTTP roots every minute, youdo.com HTTP root every 15 seconds and HTTPS /tasks every 30 seconds. The five root scenarios inherit Main Check. Tasks Check is local and no dedicated trigger was found on the host. Blog has a disabled five-sample trigger and an enabled last-code trigger 24774 allowing 200, 307 and 301, or firing on 20 minutes without data. The scenario accepts 200 and 307 without following redirects. Event 6947 recorded successful Mattermost delivery through action 7. Host description contains no rationale. Check equivalent production coverage and ownership before deciding where to keep these probes; this supersedes the earlier blog timing suggestion as the first decision.

## Production comparison

Read-only production inventory matched four of the six test endpoints. Blog, freelance, Sentry and the site root all returned a recent successful web scenario sample and have enabled availability triggers. Blog trigger 77129 checks three response codes and 15 minutes without data. Test checks one response and 20 minutes without data. Both instances accept 200, 301 and 307 in the trigger. Production polls the main site root every minute versus 15 seconds on test. No production HTTP scenario matched cash or /tasks. Cash has IIS pool performance counters. In the ten-day window no production blog trigger event was found. The Sentry availability event had one failed Grafana OnCall alert and no observed successful delivery. Alert ownership and delivery still need confirmation before removing test coverage.

## Test notification routes

For the five hosts, the ten-day test Zabbix alert log showed 24 successful Mattermost deliveries for blog and two for sentry, all to alert-infra-test. Rocket.Chat recorded the same counts as failed deliveries to fault-other. Action 7 also configures Grafana OnCall, with no alert log records for these hosts in the window. No delivery entries for cash, freelance or the site root. The tasks scenario has no separate availability trigger.

## Web monitoring decision

The operator disabled all five hosts on test. Read-only host.get confirmed status 1 for blog.youdo.com, cash.youdo.com, freelance.youdo.com, sentry.youdo.com and youdo.com, covering all six web checks. The user closed the production transfer proposal without implementation. This also closes the earlier suggestions for blog timing and routing. Sentry ssr-node application errors are a separate notification source.

## Sentry notification source

Project ssr-node (34) uses the Node platform. Group-environment metadata for issues 34146, 27280 and 17996 showed production only. Their 199 channel posts accounted for most of the project's 202. Active rule 31 is named `Sent to Slack`, matching the notification footer. Sample posts were incoming webhook messages with display name Sentry.

## Webhook channel override

The enabled project-level Slack plugin explicitly sets slack:channel to alert-infra-test. Its configured incoming webhook matched the id on a sampled Mattermost post; the hook has channel_locked=false and defaults to the same channel. Rule 31 references separate services, so its label alone does not establish routing. Webhook URLs are omitted.

## Shared project webhook

Production Sentry project options showed eleven active projects with the same Slack webhook URL, each with a channel override. Only ssr-node selects alert-infra-test. Six select errors-ydb (business-doc-api, youdo-business-backend, youdo-business-billing-service, youdo-business-jarvis, youdo-business-tochka-proxy, youdo-business-tochka-proxy-worker), business-frontend selects errors-ydb-frontend, jivo-bot selects errors-c2c, and raka and recommended-tasks select alert-data. houston-classifier has the plugin enabled without a project webhook URL. Configuration inventory only.

## Approved channel change

On December 3 at 23:58 MSK the operator approved moving only ssr-node to errors-c2c. Updated slack:channel via Project.update_option. The application returned the new value and an independent database comparison found exactly one changed channel among eleven projects. End-to-end message delivery was not verified.

On December 4 the operator deferred investigation of the rabbitmq-test01 load and nomad-agent-test-01 memory alerts during migration to Kubernetes. The separate ipsec-vm disk investigation remains a proposal.

## IPsec gateway disk check, December 4

Read-only SSH confirmed ipsec-vm at the alarm address. At 00:08 MSK root used 9,116 MiB with 610 MiB available (94%). Logs used 6,500 MiB. syslog.1 was 3,025,074,767 bytes and current syslog 2,180,247,953 bytes. The system journal reported 960 MiB. The active logrotate timer uses a weekly rsyslog policy with delaycompress. Of the latest 5,000 syslog lines, 3,749 came from named (1,872 DNS format errors) and 1,215 from charon. No cleanup or configuration change performed.

## Approved syslog rotation on the VK gateway

On December 4 the operator approved compressing syslog.1 and changing syslog alone to daily rotation with seven archives. Split its stanza from /etc/logrotate.d/rsyslog, retaining the rsyslog reopen helper and enabling immediate compression. Verified syslog.1.gz with gzip -t before removing the source. Full logrotate debug validation passed. Archive size 161,030,465 bytes. Root availability rose from 599 to 3,330 MiB (94% to 66% used). Daily timer already active. The operator owns no DNS investigation in this task.

On December 4 the operator disabled the rabbitmq-test01 host load-average trigger 39982. Test Zabbix API confirmed status 1; host monitoring and CPU utilization trigger 39973 remained enabled, with 39973 OK. The underlying load investigation remains deferred during migration.

## SQL host passive agent availability on December 4

Zabbix reported connection resets for sql-test and sql-test1. DNS and authenticated Windows hostname checks confirmed 10.18.26.17 and 10.18.26.121 respectively. On both hosts Zabbix Agent was running. C:\zabbix\zabbix_agentd.conf allowed only 172.26.0.101 via Server. Both agent logs explicitly showed the test poller 10.18.26.28 rejected. Diagnosis only; no agent or server settings changed.

The user identified weekend VM recreation via AWX as a persistence constraint. In the local automation-test-yandex role, step_7 copies ChangeZabbixConfig.vbs after recreation; it updates Hostname and restarts the agent, but leaves Server untouched. The role also targets sql-test6. Prefer a scoped step_7 change for the two confirmed affected hosts and verify fresh item collection after recreation.

The operator deferred the agent configuration change to the future task they will create for restoring weekend VM recreation via AWX. Tracked in the [central backlog](../../../../TODO.md#zabbix).

## SQL passive poller MR prepared 2026-12-06

User approved branch DevOps-897-allow-zabbix-poller from origin/master in automation-test-yandex and explicitly extended scope to sql-test6 alongside sql-test and sql-test1. Prepared a step_7-only change against 2a4d3db. It adds 10.18.26.28 to the active Server list before the existing restart, preserving list members. Syntax and diff checks and 14 local Ansible condition/render cases passed; no live Windows change. Prepared Ready title “DevOps-897 Allow the Zabbix poller on MSSQL test hosts” and commit “allow the zabbix poller on mssql test hosts”. Saved patch, body, proposal and snapshot in ~/ai-data/gitlab-workflow/DevOps-897/automation-test-yandex/zabbix-poller. Publication pending.

The user suggested configuring the common allowlist on the base VM. Revised local proposal moves the same tested block to step_2 before Windows updates and reboot. Step_4 captures the image and step_6 uses it for all three stands. The original step_7 hostname and restart remain intact. This supersedes the earlier step_7 proposal. New patch and approval snapshot are under zabbix-poller-base beside the prior proposal. Revised title: DevOps-897 Allow the Zabbix poller in the MSSQL base image. No publication or runtime action.

User approved publication of the revised step_2 patch. Snapshot and full staged and committed diffs matched. Commit 64e65c58e2b30a173396718b29941609efa41b0e pushed, [MR136](https://gitlab.youdo.sg/sysadmins/automation-test-yandex/-/merge_requests/136) created Ready and verified for master. Merge, AWX sync and runtime verification remain separate.

User confirmed merge. Git ancestry and the step_2 poller change were verified on master 366aa0b. AWX project 8 sync 330 succeeded and its revision matched master. No step_2 job launched in this action.

User requested launching step_2 only. AWX job 331 used project revision 366aa0b and completed the allowlist change on vk-ms1-sql-base (runner_on_ok, changed=true) before starting update-windows. Passive collection on the three recreated stands is still pending.

AWX 331 ultimately succeeded with one ignored Windows Update error. Five selected updates, zero installed by the task, two download failures (KB5048671 and KB5131083, 0x80073712). The mandatory reboot passed. The guest also recorded a Defender KB2267602 installation. Direct WinRM readback verified Server=172.26.0.101,10.18.26.28. Step 3 was not launched.

## SQL passive monitoring after recreation 2026-12-07

Step 7 job 347 completed. Direct reads on all three new VMs confirmed running Zabbix agents, correct individual FQDNs and Server=172.26.0.101,10.18.26.28. Zabbix API reported hosts 10438/10439 monitored with unavailable IP-based interfaces at 10.18.26.17 and .121, and 10441 disabled at .9. Current VM IPs are .124, .125 and .123 respectively. No Zabbix settings were modified. Server-side passive collection remains pending.

## SQL passive monitoring restored 2026-12-07

User approved updating both monitored hosts and including sql-test6. Updated the existing primary agent interfaces 26, 27 and 29 to 10.18.26.124, .125 and .123 respectively and enabled host 10441. Readback confirmed all three monitored with these IPs. All three interfaces became available, and history.get returned fresh passive values collected after the updates: system.uptime on sql-test, agent.hostname on sql-test1 and agent.ping=1 on sql-test6. All three existing hosts already had Windows by Zabbix agent and MS SQL 2012 templates.

## DNS suitability after recreation 2026-12-07

Ansible assigns stable Neutron port dns_name values. Direct queries from the IPsec gateway to the private VK DNS 10.18.20.65 found current SQL addresses .124, .125, .123 with TTL 86400. Recursive BIND 10.18.20.3 still returned retired addresses .17, .121, .9 with remaining TTLs 48231, 48889, 63889 seconds; local resolution agreed. The actual poller resolver was not checked because its SSH host key was not pinned for the attempted hostname. DNS-based interfaces are viable once stale-cache duration is addressed and resolution from the poller confirmed. No settings changed.

## SQL DNS cache flush 2026-12-07

User approved flushing the three SQL names on 10.18.20.3. Verified each expected IP at upstream 10.18.20.65, issued rndc flushname on the forwarding server, and checked its responses for all three names. BIND now returns .124, .125 and .123. Local getent still returned the three old addresses; poller resolver readback unavailable via a verified SSH host key. Zabbix interface settings were not changed.

Root SSH to 10.18.26.28 succeeded with strict host-key checking after the user updated access. From the poller, getent resolved vk-ms1-sql-test, test1 and test6 in mcs.local to 10.18.26.124, .125 and .123 respectively. No Zabbix interface changes as part of this verification.

User approved switching the three agent interfaces to DNS. Rechecked resolution on poller 10.18.26.28, updated interfaces 26, 27 and 29 with their vk-ms1-sql-test, test1 and test6 FQDNs in mcs.local and useip=0, and verified saved settings. At 02:21 MSK on December 7 all three interfaces were available and new passive history values had arrived after the change (CPU on test, uptime on test1 and test6). The upstream one-day DNS TTL remains relevant for subsequent recreations.

## SQL guest clock warning 2026-12-07

All three hosts reported system.localtime about 10,799–10,800 seconds ahead; passive trigger threshold 60 seconds. At 23:21:59 UTC December 6 on both controller and NTP-synchronized poller, guest UTC was 02:21:59–02:22:00 December 7. All three guests use Russian Standard Time; W32Time stopped/manual, configured peer time.windows.com,0x9, w32tm reported service not started (0x80070426). Origin of the initial three-hour offset was not established. Read-only diagnosis.

## Windows Time pilot on sql-test, 2026-12-07

User authorized starting W32Time on one server and checking the result. On sql-test only (10.18.26.124), Start-Service succeeded; startup type remains Manual and configured NTP peer remains time.windows.com,0x9. The initial NTP comparison showed roughly 10,800 seconds ahead. Within 85 seconds Windows UTC matched the reference to within one second, and fresh Zabbix system.localtime moved from +10800 to 0 seconds. No manual resync or configuration change was issued.
User deferred expansion pending tester feedback on sql-test. If the pilot causes no problems, revisit sql-test1, sql-test6 and Ansible base VM configuration. No deadline or automatic rollout was requested.

## Windows Time on sql-test6 and sql-test1, 2026-12-07

User requested the same service start on both guests. After the WinRM start command, a direct passive agent read from the poller confirmed W32Time running on both. Initial clock offsets were +10800 s on sql-test6 (10.18.26.123) and +10799 s on sql-test1 (10.18.26.125). The next sample showed 0 s on both. The base VM role remains deferred.

## SQL CPU trigger hysteresis, 2026-12-09

The user confirmed that the load on `sql-test1` came from running tests and approved changing the shared `MS SQL 2012` template so the rule is identical across its SQL hosts. [Event 10266](http://zabbix-test.youdo.corp/tr_events.php?triggerid=20927&eventid=10266) was the eighth PROBLEM in the 00:19–02:09 MSK sample window. Replaying the 10-sample average with 90% PROBLEM and 75% OK produced one PROBLEM and one recovery for that window.

On `zabbix-test.youdo.corp`, `trigger.update` changed template trigger `20851` (`Processor % Processor Time`) to `avg(/MS SQL 2012/system.cpu.util[],#10)>90` with `recovery_mode=1` and `avg(/MS SQL 2012/system.cpu.util[],#10)<=75`. Before the update the trigger used `>70` with expression-based recovery. Read-back confirmed the new expressions and the enabled, error-free state for the template and its three inherited triggers: `sql-test` (`20882`), `sql-test1` (`20927`), and `sql-test6` (`21009`). All three hosts were already OK before the update. A new high-load test cycle was outside this change.

## Current flapping, 2026-12-11

The rolling seven-day [Loop channel](https://youdo.loop.ru/youdo/channels/alert-infra-test) sample ended at about 17:01 MSK. Of 183 posts, 182 linked to Zabbix test events. On `nomad-agent-test-05`, memory accounted for 32 PROBLEM/OK pairs, root disk warning for 31 pairs, and root disk critical for four pairs. These 134 posts were 74% of Zabbix deliveries. The Zabbix API confirmed the same event IDs and recovery times. Since the December 9 CPU update, sql-test1 generated one additional pair on December 10 and zero on December 11 as of the cutoff.

- Memory trigger `39626` opens at `min(vm.memory.utilization,5m)>90` and recovers when that condition clears. A replay using actual event starts and minute history merged the 32 events into four episodes with recovery after five consecutive minutes below 88%. Agent 06 still had three episodes in this replay. Trigger `18135` is part of the shared `Linux by Zabbix agent` template, so scope a pilot to test Nomad before applying it.
- Disk warning `39819` requires more than 80% used and either less than 10 GiB free or `timeleft(...,1h,100)<1d`. The forecast was required for 21 of 31 openings, and 27 recoveries occurred with utilization still above 80%. All four critical openings required the forecast. On December 11 several warnings also crossed the measured 10 GiB boundary. Root utilization reached 94.16% during the week. Keep the low-space critical signal and assess sustained thresholds with separate recovery and treatment of the forecast. Disk warnings and criticals derive from filesystem discovery prototypes.
- Read-only SSH confirmed root usage at 86% (13 GiB available) and 8.9 GiB available memory out of 62 GiB at approximately 17:04 MSK. Java and SQL Server were among the largest individual resident processes at that moment. This snapshot cannot attribute the historical memory peaks to a specific allocation. The containerd root occupied 68 GiB (54 GiB overlay snapshots and 14 GiB content store). Snapshot 12372 contained a 6.75 GiB `YouDoLogsExceptions.mdf`. Process mountinfo and the Docker Nomad job label tied it to running `mssql-test11`. The [December 6 cleanup](2026-12-06-nomad-test-agent05-exceptions-cleanup.md) had reduced that database file to 256 MiB. Current table occupancy and the reason for regrowth remain unverified.

Investigation complete. No Zabbix or host configuration changes. Proposed follow-up is tracked under [Zabbix in TODO](../../../../TODO.md#zabbix).

## Task metrics: 2026-12-11-zabbix-loop-flapping

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-11-zabbix-loop-flapping",
  "created": "2026-12-11T17:05:42.855308+03:00",
  "first_result": "unknown",
  "final_result": "unknown",
  "state": "closed",
  "kind": "investigation",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": 0,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Loop event IDs, read-only Zabbix event and history queries, and SSH observations in Current flapping, 2026-12-11.",
  "updated": "2026-12-11T17:05:42.855366+03:00"
}
```

## Nomad test memory hysteresis rollout, 2026-12-11

The user requested and explicitly approved local replacement triggers on all nine `nomad-agent-test-01` through `nomad-agent-test-09` records in Zabbix test. The requested 30-minute windows supersede the five-minute pilot proposal. The new expressions are `min(/<host>/vm.memory.utilization,30m)>90` for PROBLEM and `max(/<host>/vm.memory.utilization,30m)<88` for the additional recovery condition. The shared Linux templates keep their existing expressions. Each trigger retains the inherited severity and dependency on the host's available-memory trigger.

Created triggers `41172`–`41180` in host order while disabled, then switched the old and new statuses in one `trigger.update`. Read-back confirmed all nine new triggers enabled and error-free with recovery mode 1, both expressions as requested, and all nine inherited host triggers disabled. Hosts 01–07 were monitored and had fresh samples at 17:11–17:12 MSK. Hosts 08–09 remained disabled. The new triggers were OK at verification, so a live PROBLEM/OK delivery pair has yet to occur.

The user also approved a one-time purge and shrink on mssql-test11. SQL and filesystem verification are in the [cleanup record](2026-12-06-nomad-test-agent05-exceptions-cleanup.md#december-11-mssql-test11-cleanup). The disk warning recovery proposal remains open in [TODO](../../../../TODO.md#zabbix).

## Sentry post routed by n8n, 2026-12-11

The single Sentry post in `alert-infra-test` after the December 3 change was posted at 15:36:32.574 MSK on December 11. Its attachment identifies `ssr-node` and [Sentry issue 74562](https://sentry.youdo.com/organizations/sentry/issues/74562/events/80a8e8665cf248ce8f6598bdbce24282/). The issue belongs to production. [Loop post](https://youdo.loop.ru/youdo/pl/haxwaafympfhjqt3fz7zifx1ky).

The current Sentry database and taskworker return `slack:channel = #errors-c2c`, as configured on December 3. The active [Sentry to Loop workflow](https://n8n.youdo.com/workflow/ECIg1wE6HbVHlFz1) independently sets the outgoing payload channel. In its published version `20fcc2d3-728c-41b4-a8a8-4309ed8fe201`, `Format for Loop` sets `channel: channels[project]` and maps `ssr-node` to `alert-infra-test`. The n8n delivery table recorded success there at 15:36:32.668 MSK, 94 ms after post creation. The same incoming webhook also delivered jivo-bot posts to `errors-c2c`.

This supersedes the earlier channel-routing attribution. The legacy Sentry project option does not control this workflow. Investigation used reads only. The proposed n8n route correction is tracked under [Sentry in TODO](../../../../TODO.md#sentry).

## Task metrics: 2026-12-11-sentry-loop-routing

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-11-sentry-loop-routing",
  "created": "2026-12-11T17:20:23.046344+03:00",
  "first_result": "unknown",
  "final_result": "pass",
  "state": "closed",
  "kind": "investigation",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": 0,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Matched Loop and n8n delivery timestamps and inspected the published workflow channel map.",
  "updated": "2026-12-11T17:20:23.046473+03:00"
}
```

## Disk alerts on December 21, checked December 22

Read Loop posts and test Zabbix trigger.get, event.get and history.get. December 15–21 MSK included 119 posts, 77 for root disk on nomad-agent-test-05 and two for its memory. On December 21, 38 of 39 posts match disk transitions on agents 05 (22), 06 (12) and 01 (4). The [last recovery](https://youdo.loop.ru/youdo/pl/u1kwtzs8jjggikq5ictyd7hzwr) followed event 15702. Warning 39819 opened and closed two seconds apart at 23:27:33–35. Critical 39818 opened at 23:26:33 with 91.94% used and about 7.18 GiB free, requiring the forecast condition. It cleared a minute later at 87.19%. One of 1440 minute samples reached 100% at 10:30:33. Current usage was 87.22% shortly after midnight. No attribution to a particular workload. The December 11 memory change remains active. Existing disk review in TODO remains proposed. No external changes.

## Task metrics: 20261222-loop-disk

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "20261222-loop-disk",
  "created": "2026-12-22T00:06:11.261307+03:00",
  "first_result": "pass",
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
  "evidence": "Verified 18 local triggers and disabled discovered pairs on nine hosts. Live delivery not exercised.",
  "updated": "2026-12-22T00:19:56.605313+03:00"
}
```

## Disk threshold replay, December 22

For the existing disk proposal, replayed December 19–21 MSK with 4320 used-space samples per host and current root capacity (89.04 GiB) on agents 01, 05 and 06. Start with both alerts clear. Without the hourly forecast, warning below 10 GiB for five samples and recovery above 12 for ten samples gave one episode on 05 from December 19 19:36 to December 21 17:07. Immediate critical below 5 GiB with recovery above 7 for ten samples gave one from December 20 17:09 to December 21 12:52. No transitions on 01 or 06. This gives two recoveries on December 21 versus 38 observed transitions. Ten samples for warning delayed detection five minutes without reducing transitions. Forecast removal sacrifices early notice of rapid growth. Simulation only, no action or delivery replay. No approval or external change.

## Root disk rollout 2026-12-22

The user approved the replayed settings for all nine test Nomad agents without changing shared templates. This supersedes the pending disk proposal. Created disabled local critical triggers 41189–41197 and warning triggers 41198–41206 in host order. Retained existing priorities, manual close and each warning's dependency on its critical trigger. Used total minus used as in the original checks. Warning requires the last five minute samples below 10 GiB free, critical fires immediately below 5 GiB. Recovery requires ten samples above 12 or 7 GiB respectively. Count guards require five samples within six minutes and ten within eleven to tolerate collection jitter. No timeleft forecast. Rapid growth can now reach a threshold before any forecast notice.

At 00:19 MSK one trigger.update switched all 36 statuses. Read-back confirmed expressions, dependencies and states. Previous discovered pairs in host order (critical/warning) were 39728/39729, 39607/39608, 39724/39725, 39867/39868, 39818/39819, 39888/39889, 39813/39814, 39877/39878 and 39900/39901. They remain disabled. No discovery prototypes or host statuses changed. Recheck local overrides if discovery recreates the filesystem.

Host 07 has an existing agent outage since December 16 at 13:02 MSK (event 13365, `No route to host`). Hosts 08–09 remain disabled. Host 05's disk growth cause remains unknown. The user subsequently confirmed on December 22 that VM 07 had been removed and they disabled its monitoring. This cancels the connectivity check. Only the disk growth proposal for 05 remains open in this investigation.

## Agent 05 disk investigation 2026-12-22

Read-only SSH, Nomad API and Zabbix history confirmed deployment pressure on top of a high baseline. On December 21 at 10:29:35 MSK only 2.76 GiB remained. Nomad GC had no terminal allocations. Docker pulled finance and escrow for build 146173 at 10:30:04–08. At 10:30:11 logging failed with `No space left on device`. At 10:30:12 six service images failed extraction (users, youdo, tasks, messaging, seo, moderation). Zabbix sampled 100% at 10:30:33 and 1.91 GiB free two seconds later.

Nomad stopped MSSQL allocation 89d010d5 at 12:42:49 and free space rose from 3.80 to 11.93 GiB. The new mssql-test11 allocation on 04 was created in the same second. The old allocation is gone from the API, so the stand mapping is likely and historical file sizes are unknown. Later pulls for 146263 and 146366 coincided with dips to 6.55–6.89 GiB and recovery to about 11.4 GiB.

At inspection 11.31 GiB remained out of 89.04 GiB. Containerd occupied 69 GiB (53 GiB overlay snapshots and 16 GiB content). Docker reported all 125 images and 164 containers active, zero reclaimable bytes. Remaining MSSQL jobs were test3, test5 and test12. The largest exception MDF occupied about 0.5 GiB. This resolves the disk investigation. Capacity expansion or load redistribution would provide deployment headroom. No cleanup or infrastructure changes.

## Task metrics: 20261222-nomad05-disk

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "20261222-nomad05-disk",
  "created": "2026-12-22T00:23:35.450674+03:00",
  "first_result": "pass",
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
  "evidence": "Matched Zabbix samples to Docker extraction failures and Nomad allocation cleanup. Verified active image counts.",
  "updated": "2026-12-22T00:23:35.450736+03:00"
}
```
