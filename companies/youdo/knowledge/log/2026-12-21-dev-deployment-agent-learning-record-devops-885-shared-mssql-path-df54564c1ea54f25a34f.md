---
system: dev-deployment
status: verified
checked: 2026-12-25
tags: [agents, learning]
---
# Agent learning: devops-885-shared-mssql-path

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-12-21T22:16:35.967558+00:00",
  "decisions": [],
  "evaluations": [
    {
      "at": "2026-12-24T23:00:19.206128+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-25-devops-885-shared-mssql-services",
      "expected": "Reference dev/mssql for LogReader database access and reuse this Vault path for other C2C SQL consumers. Keep application login credentials separate.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-885 Fns !112 and DocValidation !155 use dev/mssql for Exceptional. Helm rendered six consumers with separate application credentials.",
      "target": null
    }
  ],
  "expected": "Reference dev/mssql for LogReader database access and reuse this Vault path for other C2C SQL consumers. Keep application login credentials separate.",
  "key": "devops-885-shared-mssql-path",
  "kind": "task",
  "layer": "current",
  "occurrences": [
    {
      "agent": "unknown",
      "at": "2026-12-21T22:16:35.967558+00:00",
      "cause": "",
      "decision_point": "",
      "event_id": "2026-12-22-devops-885-mssql-path",
      "expected": "Reference dev/mssql for LogReader database access and reuse this Vault path for other C2C SQL consumers. Keep application login credentials separate.",
      "source": "DevOps-885 LogReader dev.yml discussion, 2026-12-22. User retained the /keys mount and requested a shared dev/mssql path.",
      "summary": "The user chose dev/mssql for shared MSSQL configuration in the dynamic C2C environment."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "current",
  "summary": "The user chose dev/mssql for shared MSSQL configuration in the dynamic C2C environment.",
  "system": "dev-deployment",
  "target": null,
  "task_id": "DevOps-885",
  "updated": "2026-12-24T23:00:19.206128+00:00",
  "version": 1
}
```
