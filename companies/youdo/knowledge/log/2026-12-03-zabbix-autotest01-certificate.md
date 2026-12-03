---
system: zabbix
status: verified
checked: 2026-12-03
tags: []
---
# Locate the autotest01 certificate expiry alerts

## Findings

On December 3 the dev Zabbix API returned two monitored hosts for the local nginx certificate check with SNI autotest01.youdo.sg and destination 127.0.0.1:443. On balancer-test01 the 21-day and 7-day trigger IDs are 40913 and 40912, with problem events 3218 and 6324. On balancer-test02 they are 40915 and 40914, with events 3219 and 6325. The thresholds fired November 5 and 19 respectively. All four recovered November 26 at 13:13 Moscow time. Both latest item values show expiry February 24, 2027 at 08:47:39 UTC.

The passive agent item `web.certificate.get[autotest01.youdo.sg,443,127.0.0.1]` runs hourly on each host. The dependent item `cert.not_after[autotest01.youdo.sg]` extracts `$.x509.not_after.timestamp`. Both expiry triggers compare the latest timestamp minus `now()` against their respective thresholds.

## Actions

Read event, trigger, host and item records. To find the old events, select History in Monitoring > Problems, set the November interval and filter by problem name. All four triggers were enabled and OK.

## Task metrics: zabbix-autotest01-cert-20261203

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "zabbix-autotest01-cert-20261203",
  "created": "2026-12-03T17:37:57.681288+03:00",
  "first_result": "unknown",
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
  "evidence": "Verified both host and trigger mappings against live dev Zabbix events and latest items.",
  "updated": "2026-12-03T17:37:57.681378+03:00"
}
```
