---
system: agent-learning
status: verified
checked: 2026-12-21
tags: [agents, learning]
---
# Agent learning: discussion-before-implementation

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "Display the agreed review date immediately. Do not move the review or extend the pilot on that basis.",
  "created": "2026-10-19T17:58:36.430614+00:00",
  "decisions": [
    {
      "at": "2026-12-20T21:46:10.710081+00:00",
      "counterexample": "Display the agreed review date immediately. Do not move the review or extend the pilot on that basis.",
      "decision": "adopted",
      "exception": "Clarify ambiguity and retain separate approvals for changes in scope, deadlines, decisions or external state.",
      "expected": "Apply and verify obvious reversible corrections within authorized work without waiting for another request. Discussion alone grants no new implementation or external permissions.",
      "revision": 2,
      "source": "Codex 2026-12-21, session review TODO. The agent proposed showing the known date but left the misleading title unchanged. The user explicitly said a separate request was unnecessary and agents should act more independently.",
      "target": "/home/slnnk/ai/AGENTS.md",
      "when": "Feedback identifies a clear problem in existing authorized work, including a misleading TODO title."
    }
  ],
  "evaluations": [
    {
      "at": "2026-11-12T08:12:04.091143+00:00",
      "cause": "Implementation began only after explicit user request following proposal review.",
      "event_id": "devops913-business-20261112-implementation",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/current/knowledge/log/2026-11-12-automation-services-business-src-port-check.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-12T08:18:56.195340+00:00",
      "cause": "",
      "event_id": "karpathy-review-20261112",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/personal/knowledge/log/2026-11-12-knowledge-base-karpathy-guidelines-review.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-12T11:27:16.640295+00:00",
      "cause": "",
      "event_id": "devops-918-plan-20261112",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/current/knowledge/log/2026-11-12-ai-qa-devops-918-vk-helm-deployment-plan.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-12T12:59:33.224456+00:00",
      "cause": "Read-only diagnosis completed without remote mutations or unrequested implementation.",
      "event_id": "vpn-proxy-diagnostics-20261112",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/personal/knowledge/log/2026-11-12-trusttunnel-de-proxy-kernel-stall.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-12T15:48:23.333998+00:00",
      "cause": "",
      "event_id": "ecc-review-20261112-discussion",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/personal/knowledge/log/2026-11-12-agents-ecc-local-approaches.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-12T15:55:34.005448+00:00",
      "cause": "",
      "event_id": "ponytail-review-2026-11-12",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/personal/knowledge/log/2026-11-12-knowledge-base-ponytail-review.md: research only; active rules and runtime settings unchanged; proposed adoption retained in central TODO",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-12T20:22:47.207882+00:00",
      "cause": "Investigated alert using monitor reads and SSH read-only commands; no remote mutation or unrequested implementation.",
      "event_id": "vpn-proxy-evening-alert-20261112",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/personal/knowledge/log/2026-11-12-trusttunnel-de-proxy-kernel-stall.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-12T20:29:13.864950+00:00",
      "cause": "Deep investigation and local support draft only; no remote runtime changes or provider message sent.",
      "event_id": "vpn-proxy-deep-diagnosis-20261112",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/personal/knowledge/log/2026-11-12-trusttunnel-de-proxy-kernel-stall.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-12T21:56:06.945515+00:00",
      "cause": "Applied requested relay and monitoring roles, added host_vars only after first repo gate, old shutdown/SID transfer explicitly requested; no publication or unrelated remote changes.",
      "event_id": "simplecloud-relay-deployment-20261113",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/personal/knowledge/log/2026-11-13-trusttunnel-de-simplecloud-relay-migration.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-13T16:28:48.241753+00:00",
      "cause": "",
      "event_id": "cudy-trusttunnel-20261113-authorized-install",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/personal/knowledge/log/2026-11-13-home-network-cudy-openwrt-bringup.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-13T20:21:19.854688+00:00",
      "cause": "",
      "event_id": "2026-11-13-dns-role-first-applicable-attempt",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/personal/knowledge/log/2026-11-13-home-network-ansible-dns-role.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-13T22:53:49.638250+00:00",
      "cause": "",
      "event_id": "scoped-startup-resumption-2026-11-14-authorization",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-11-14-knowledge-base-scoped-startup-resumption.md#task; explanation and proposal preceded edits, which began after user reply Начинай",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-13T23:07:39.765617+00:00",
      "cause": "",
      "event_id": "retrieval-stability-20261114-authorization",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/personal/knowledge/log/2026-11-14-knowledge-base-rules-retrieval-stability.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-13T23:24:28.650334+00:00",
      "cause": "Discussion remained read-only until the user requested backlog edits and lifted session restrictions; subsequent changes cover bookkeeping only, with no tool installation, pilot or runtime implementation.",
      "event_id": "personalized-learning-backlog-20261114-scope",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-11-14-agents-personalized-learning-backlog.md#task-and-authorization",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-14T00:14:31.043465+00:00",
      "cause": "Completed the requested comparison and bookkeeping without installing candidates, changing runtime/configuration/instructions or executing the conditional pilots.",
      "event_id": "kb-p02-20261114-scope",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-11-14-agents-p02-learning-search-comparison.md#actions-checks-and-final-status",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-14T00:19:33.198376+00:00",
      "cause": "",
      "event_id": "kb-p11-20261114-design-scope",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-11-14-agents-p11-experience-delivery-design.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-14T00:23:27.288614+00:00",
      "cause": "",
      "event_id": "p12-necessity-design-20261114-planning",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-11-14-agents-p12-necessity-design.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-14T00:28:12.920542+00:00",
      "cause": "",
      "event_id": "p13-canonical-reconciliation-20261114-discussion",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-11-14-agents-p13-canonical-reconciliation.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-15T17:06:36.226461+00:00",
      "cause": "",
      "event_id": "home-mediamanager-20261115",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-11-15-home-network-mediamanager.md#task-and-approvals",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-18T19:25:35.552875+00:00",
      "cause": "",
      "event_id": "kb-setup-guide-audit-2026-11-18-discussion-scope",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-11-18-knowledge-base-setup-guide-audit.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-18T20:14:53.778690+00:00",
      "cause": "",
      "event_id": "kb-p15-20261118-scope",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-11-18-agents-p15-adoption-decision.md#changes-and-status: completed adoption assessment as documentation only, without editing the live skill or starting another pilot.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-18T20:20:44.634800+00:00",
      "cause": "",
      "event_id": "codex-config-performance-review-2026-11-18",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-11-18-codex-config-performance-review.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-18T21:34:17.786028+00:00",
      "cause": "",
      "event_id": "agents-memory-design-review-tools-20261119-discussion-scope",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-11-19-agents-memory-and-design-review-tools.md#changes-and-status",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-01T19:54:29.092678+00:00",
      "cause": "",
      "event_id": "2026-12-01-leaderboard-assessment",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "2026-12-01 knowledge-base skills leaderboard assessment. Inspected public sources and saved research with candidate adoption ideas. No rules, runtime, skills, settings or backlog decisions changed.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-01T20:00:43.575759+00:00",
      "cause": "",
      "event_id": "2026-12-01-teach-review",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "Reviewed Matt Pocock teach and Jane Street tutor; added a source assessment to the existing research note. No teaching workflow was installed or activated.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-01T20:22:39.093769+00:00",
      "cause": "",
      "event_id": "agents-grill-me-upstream-20261201",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-11-19-agents-memory-and-design-review-tools.md#matt-pocock-upstream-follow-up-2026-12-01; documentary review and bookkeeping only.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-01T20:26:27.129462+00:00",
      "cause": "",
      "event_id": "2026-12-01-matt-pocock-skills-assessment",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-01-knowledge-base-matt-pocock-skills-assessment.md#changes",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-01T20:34:52.374733+00:00",
      "cause": "",
      "event_id": "2026-12-01-skills-sh-hot-top25-research-scope",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-01-knowledge-base-skills-sh-hot-top25.md#status-and-risks: read-only upstream research and local assessment bookkeeping; no implementation or pilot",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-07T15:23:03.914104+00:00",
      "cause": "",
      "event_id": "2026-12-07-sentry-errors-ydb-diagnosis",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "Read-only Sentry, n8n and Loop incident diagnosis requested by the user. No external configuration changes or rollout. Evidence in current/knowledge/log/2026-12-03-sentry-saml-login-url-prefix.md.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-08T09:06:22.394774+00:00",
      "cause": "",
      "event_id": "2026-12-08-cudy-linkedin-client-dns",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "Read-only Cudy and client DNS diagnosis. Evidence in personal/knowledge/log/2026-12-08-home-network-cudy-linkedin-client-dns.md.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-08T23:10:36.177871+00:00",
      "cause": "",
      "event_id": "2026-12-09-zabbix-trigger-20927-advice",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "Zabbix trigger 20927 advice: read-only trigger.get, event.get and history.get, then local replay. No Zabbix configuration writes during discussion.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-08T23:15:25.109719+00:00",
      "cause": "",
      "event_id": "2026-12-09-devops-940-plan",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-940 planning request: read-only YouTrack and repository inspection; no service, CI or production changes.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-09T11:38:04.534072+00:00",
      "cause": "Checked allocation and release tag and rendered a preview in memory without editing the project checkout or deploying.",
      "event_id": "2026-12-09-call-masking-nomad-port-diagnosis",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-09-selectel-devops-940-call-masking-db.md#release-101-nomad-port-failure",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-09T11:51:42.808643+00:00",
      "cause": "Verified release source, live allocation logs and working template references, then parsed a preview without project or infrastructure writes.",
      "event_id": "2026-12-09-call-masking-rabbitmq-uri-diagnosis",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-09-selectel-devops-940-call-masking-db.md#release-102-worker-rabbitmq-uri-failure",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-10T07:50:52.855292+00:00",
      "cause": "",
      "event_id": "2026-12-10-ios-ci-3364511-diagnosis",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "iOS job 3364511: read GitLab metadata and trace, compared the prior incident note, and made no runner changes or CI retry.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-10T14:09:16.268848+00:00",
      "cause": "",
      "event_id": "2026-12-10-devops-942-read-only-diagnosis",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "DevOps-942 hypothesis investigated with GitLab and YouTrack reads and host observations. Runner and CI configuration were left untouched.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-11T14:06:27.276322+00:00",
      "cause": "",
      "event_id": "2026-12-11-zabbix-loop-flapping-read-only",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "current/knowledge/log/2026-12-03-zabbix-alert-infra-test-noise.md#current-flapping-2026-12-11: Loop and Zabbix API reads, read-only host inspection, proposals only.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-11T22:11:01.469857+00:00",
      "cause": "",
      "event_id": "2026-12-12-harness2-setup-discussion",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "Harness2 setup discussion on 2026-12-12: inspected upstream docs and source, delivered setup instructions within the requested how-to scope.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-11T22:54:11.606678+00:00",
      "cause": "",
      "event_id": "2026-12-12-harness2-review",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-12-harness2-implementation-review.md: inspected sources and prior traces, recorded two proposals for decision within research scope.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-11T23:13:36.656515+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-12-deepseek-harness-review",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-12-agents-deepseek-harness.md Findings and Changes. Read source and local client configuration without running DSH, activating skills from it or changing instructions.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-14T13:51:55.738222+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "ios-ci-3378362-approval",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "December 14 ios-ci job 3378362. Diagnosed with read-only checks, obtained explicit five-gem repair decision before runner changes, left persistent settings and CI untouched.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-14T21:43:34.913413+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "20261215-jenkins-rerun-status",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "Jenkins Selenium log 2026-10-16, December 15 verification. Checked existing builds and configurations via GET without triggering builds or modifying Jenkins.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-14T21:53:30.443692+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "20261215-todo-relevance",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "December 15 backlog review. Read existing configurations, jobs and tracker entries. No external edits, retries or deployments. See 2026-12-15-knowledge-base-todo-relevance.md.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-15T01:13:59.233716+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "20261215-best-of-agent-harnesses-discussion",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-agents-best-of-agent-harnesses.md Actions and Changes. Shared link reviewed without installing or running upstream skills.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-15T02:12:34.861622+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "Waited for selection before changing the instructions.",
      "effect": "unknown",
      "event_id": "agents-instruction-scope-20261215-choice",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "outcome": "pass",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "personal/knowledge/log/2026-12-15-agents-instruction-scope.md: read-only triage followed by explicit selection of item 5. Only that proposal was implemented.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-20T21:47:47.363143+00:00",
      "cause": "",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "20261221-todo-51fd6a5c8ad1-feedback",
      "expected": "Apply and verify obvious reversible corrections within authorized work without waiting for another request. Discussion alone grants no new implementation or external permissions.",
      "outcome": "pass",
      "revision": 2,
      "rule_loaded": "yes",
      "source": "Codex 2026-12-21. Checked the December 16 decision for 51fd6a5c8ad1 and immediately corrected the rendered TODO title to show the trigger and absence of a date. Verified via todo.py without changing the decision.",
      "target": "/home/slnnk/ai/AGENTS.md"
    }
  ],
  "exception": "Clarify ambiguity and retain separate approvals for changes in scope, deadlines, decisions or external state.",
  "expected": "Apply and verify obvious reversible corrections within authorized work without waiting for another request. Discussion alone grants no new implementation or external permissions.",
  "key": "discussion-before-implementation",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-10-19T17:58:36.430614+00:00",
      "cause": "",
      "event_id": "policy-import-20261019-discussion-before-implementation",
      "expected": "Investigate and prepare the requested plan; start implementation after the user requests it.",
      "source": "User-provided AGENTS.md replacement, 2026-10-19, Learn from corrections; discussion correction in this conversation.",
      "summary": "Discussion and planning do not authorize implementation."
    }
  ],
  "repo": "",
  "revision": 2,
  "scope": "global",
  "summary": "Act on clear feedback within authorized work while preserving implementation approvals.",
  "system": "agent-learning",
  "target": "/home/slnnk/ai/AGENTS.md",
  "task_id": "",
  "updated": "2026-12-20T21:47:47.363143+00:00",
  "version": 1,
  "when": "Feedback identifies a clear problem in existing authorized work, including a misleading TODO title."
}
```
