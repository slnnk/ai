---
system: git
status: verified
checked: 2026-12-29
tags: [agents, learning]
---
# Agent learning: preserve-unrelated-checkout-changes

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-10-19T17:58:36.513462+00:00",
  "decisions": [],
  "evaluations": [
    {
      "at": "2026-11-11T17:45:50.357601+00:00",
      "cause": "Existing task log records stopping a conflicting branch switch, obtaining approval for a revised base, preserving 16 unrelated paths and using the existing checkout. Historical instruction-read evidence is unavailable.",
      "event_id": "retrospective-devops916-checkout-preservation-20261110",
      "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "unknown",
      "source": "/home/slnnk/ai/current/knowledge/log/2026-11-10-nomad-test-devops-916-call-masking-config.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-11T19:36:59.299563+00:00",
      "cause": "",
      "event_id": "2026-11-11-sync-jenkins-publication",
      "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "Sync Jenkins publication: complete staged and committed diff contained exactly seven approved Jenkins paths; all nine runner worktree hashes matched before branch switch and after publication, index empty. Evidence current/knowledge/log/2026-11-11-automation-services-local-changes-audit.md section Sync Jenkins publication approved and completed.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-12T12:05:47.694572+00:00",
      "cause": "",
      "event_id": "devops-918-env-mr-publication-20261112",
      "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/current/knowledge/log/2026-11-12-ai-qa-devops-918-vk-helm-deployment-plan.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-13T19:40:17.103703+00:00",
      "cause": "",
      "event_id": "2026-11-13-dline-de-jackett-deployment-first-attempt",
      "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/personal/knowledge/log/2026-11-13-home-network-dline-de-jackett-deployment.md#final-outcome-and-home-server-decision",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-13T20:21:19.933470+00:00",
      "cause": "",
      "event_id": "2026-11-13-dns-role-first-applicable-attempt",
      "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/personal/knowledge/log/2026-11-13-home-network-ansible-dns-role.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-15T17:06:36.327900+00:00",
      "cause": "",
      "event_id": "home-mediamanager-20261115",
      "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-11-15-home-network-mediamanager.md#task-and-approvals",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-18T16:41:34.155211+00:00",
      "cause": "",
      "event_id": "DevOps-926-checkout",
      "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/current/knowledge/log/2026-11-18-automation-services-devops-926-nginx-aasa.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-08T23:02:46.348846+00:00",
      "cause": "",
      "event_id": "2026-12-09-devops-939-automation-services-preserve-unrelated",
      "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-939 work log and MR !1411: used the existing automation-services checkout; lb-certificate.yml retained its checksum through branch switch and publication; committed only the three inventory changes.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-09T11:41:45.731505+00:00",
      "cause": "Used the existing clean checkout from the approved base and confirmed only the one approved HCL file changed.",
      "event_id": "2026-12-09-call-masking-nomad-local-patch",
      "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-09-selectel-devops-940-call-masking-db.md#release-101-nomad-port-failure",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-10T13:11:06.193821+00:00",
      "cause": "",
      "event_id": "2026-12-10-devops-941-monolith-publication",
      "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-10-nexus-request-limit-93956044.md#devops-941-publication",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-14T14:57:55.586859+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "devops-944-youdoapp-checkout",
      "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-944 used clean existing YouDoApp checkout with no stash or reset. Sole staged change matched approved and committed diff. Final worktree clean.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-17T12:52:28.785911+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-17-devops-946-preserve-lb-certificate",
      "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/current/knowledge/log/2026-12-17-automation-services-devops-946-nginx-aasa.md#context-and-actions",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-17T20:44:41.173667+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-17-devops-931-singleton-template-existing-checkout",
      "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/current/knowledge/log/2026-12-03-dev-deployment-devops-931-consumer-cutover.md#central-vk-singleton-ci-mr-published-2026-12-17",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-21T22:25:37.314946+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-22-devops-885-logreader-preserve-unrelated-checkout-changes",
      "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-885 work log LogReader CI and MR. MR !42 d79b14b verified against the prepared Russian description and 37-line approved patch. Branch created after announcement, unstaged deletion of devops/autotest.hcl preserved.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-24T21:05:17.202331+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-25-devops-950-infra-tf-preserve-unrelated-checkout-changes",
      "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-23-dev-deployment-devops-950-business-web-oom.md#vk-test-only-revision",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-29T13:57:25.707780+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "DevOps-951-test-preserve-unrelated-checkout-changes",
      "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-29-nomad-test-devops-951-neurovision.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    }
  ],
  "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
  "key": "preserve-unrelated-checkout-changes",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-10-19T17:58:36.513462+00:00",
      "cause": "",
      "event_id": "policy-import-20261019-preserve-unrelated-checkout-changes",
      "expected": "Work in the existing repository; create a worktree only on explicit request and never discard unrelated changes.",
      "source": "User-provided AGENTS.md, 2026-10-19, Git section.",
      "summary": "Use the existing checkout and preserve unrelated local changes."
    }
  ],
  "repo": "",
  "revision": 1,
  "scope": "global",
  "summary": "Use the existing checkout and preserve unrelated local changes.",
  "system": "git",
  "target": "/home/slnnk/ai/AGENTS.md",
  "task_id": "",
  "updated": "2026-12-29T13:57:25.707780+00:00",
  "version": 1
}
```
