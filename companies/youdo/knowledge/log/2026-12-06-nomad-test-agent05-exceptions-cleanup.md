---
system: nomad-test
status: verified
checked: 2026-12-06
tags: [mssql, disk, logreader]
---
# MSSQL exception history cleanup on Nomad test agent 05

## Task

The user approved a one-time purge of exception history on test12, test11 and test3 after [Zabbix event 8657](http://zabbix-test.youdo.corp/tr_events.php?triggerid=39818&eventid=8657). The [test14 cleanup](2026-12-03-zabbix-alert-infra-test-noise.md#approved-test14-exception-history-cleanup) provided the precedent.

## Actions and findings

On vk-ms1-nomad-agent-test-05 the three dbo.Exceptions tables occupied 8,552, 3,900 and 3,044 MiB respectively. Verified each running container's Nomad job label, database name and MDF path. Ran `TRUNCATE TABLE dbo.Exceptions` and `DBCC SHRINKFILE (1, 256)` in YouDoLogsExceptions on each stand. The immediate row count was zero in each transaction. SQL metadata and filesystem stat confirmed a 256 MiB data file on every stand.

## Outcome

Root available space increased from 9,205,526,528 to 24,934,825,984 bytes (91% to 74% used). The one-time cleanup is complete.

## December 7 follow-up

At 00:12 MSK root had 22.61 GiB available. The only active Zabbix problem was memory utilization (event 8700). MDF sizes on test12, test11 and test3 were 256, 512 and 512 MiB respectively. Read-only inspection.
