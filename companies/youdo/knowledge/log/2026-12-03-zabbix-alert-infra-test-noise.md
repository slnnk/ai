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
