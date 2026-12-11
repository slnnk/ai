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

## December 11 mssql-test11 cleanup

The user approved only the test11 SQL cleanup in this round. The running container's Nomad job label was `mssql-test11`. Before cleanup, SQL reported 444,337 rows in `YouDoLogsExceptions.dbo.Exceptions` and 6,646.47 MiB reserved for its base table. MDF file ID 1 was 6,912 MiB with 6,747.81 MiB used. Truncated the table and ran `DBCC SHRINKFILE (1, 256)`. In-transaction row count was zero. SQL reported a 256 MiB data file with 3.75 MiB used, and filesystem stat independently reported 268,435,456 bytes in snapshot 12372. The file decreased by 6.50 GiB. Root was 80% used with 19,753,603,072 bytes available at verification. This completes the one-time cleanup.

## Task metrics: 2026-12-11-test11-cleanup-nomad-memory-hysteresis

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "2026-12-11-test11-cleanup-nomad-memory-hysteresis",
  "created": "2026-12-11T17:12:36.501265+03:00",
  "first_result": "unknown",
  "final_result": "pass",
  "state": "closed",
  "kind": "implementation",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": 0,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Explicit approval then SQL and filesystem read-back plus nine Zabbix trigger read-backs.",
  "updated": "2026-12-11T17:12:36.501310+03:00"
}
```
