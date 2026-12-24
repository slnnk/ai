---
system: agents
status: verified
checked: 2026-12-23
tags: [agents, learning]
---
# Agent learning: humanizer-final-prose-pass

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "created": "2026-12-01T19:42:46.602794+00:00",
  "decisions": [
    {
      "at": "2026-12-01T19:59:09.906591+00:00",
      "decision": "adopted",
      "expected": "After drafting a substantial response or other substantial prose, run a separate Humanizer pass before delivery. Preserve facts, citations, technical terms, tone, and format.",
      "revision": 2,
      "source": "Codex conversation, 2026-12-01. The user preferred the edited version in the paired comparison and asked the agent to apply Humanizer.",
      "target": "/home/slnnk/ai/AGENTS.md"
    }
  ],
  "evaluations": [
    {
      "at": "2026-12-01T19:59:09.767387+00:00",
      "cause": "The loaded final-pass rule was treated as drafting guidance and the finished answer was not reviewed.",
      "event_id": "2026-12-01-leaderboard-assessment-humanizer",
      "expected": "Use Humanizer to edit substantial drafts and revisions while preserving facts, citations, technical terms, tone, and requested format.",
      "outcome": "fail",
      "revision": 1,
      "rule_loaded": "yes",
      "source": "Codex leaderboard assessment and follow-up. The agent confirmed consulting Humanizer while drafting and skipping the final pass. A later paired example used a full edit.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-01T20:13:37.336082+00:00",
      "cause": "",
      "event_id": "2026-12-01-agent-practice-research-prompt",
      "expected": "After drafting a substantial response or other substantial prose, run a separate Humanizer pass before delivery. Preserve facts, citations, technical terms, tone, and format.",
      "outcome": "pass",
      "revision": 2,
      "rule_loaded": "yes",
      "source": "general/prompts/research-agent-practices.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-01T20:26:33.932153+00:00",
      "cause": "",
      "event_id": "2026-12-01-matt-pocock-skills-assessment",
      "expected": "After drafting a substantial response or other substantial prose, run a separate Humanizer pass before delivery. Preserve facts, citations, technical terms, tone, and format.",
      "outcome": "pass",
      "revision": 2,
      "rule_loaded": "yes",
      "source": "Final prose review for the Matt Pocock skills assessment. Removed generic setup commentary and retained the ordinary-entry-point example and the limits of Codex verification.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-08T22:41:21.917900+00:00",
      "cause": "",
      "event_id": "2026-12-09-rp-sprint-205-first-report",
      "expected": "After drafting a substantial response or other substantial prose, run a separate Humanizer pass before delivery. Preserve facts, citations, technical terms, tone, and format.",
      "outcome": "pass",
      "revision": 2,
      "rule_loaded": "yes",
      "source": "Re-read the daily and sprint reports after drafting; removed formulaic punctuation and verified dates, links and sprint counters. Artifacts: ~/ai-data/rp/weekly/2026-W50-devops-sprint-205.md.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-15T03:40:22.742177+00:00",
      "cause": "The delivered answer retained an unrelated mixed-script suffix. Final pass execution and the source of the suffix are unknown.",
      "contrast": "",
      "decision_point": "The status answer ended in an unrelated question after its final link.",
      "effect": "unknown",
      "event_id": "2026-12-15-codex-stray-suffix-2044",
      "expected": "After drafting a substantial response or other substantial prose, run a separate Humanizer pass before delivery. Preserve facts, citations, technical terms, tone, and format.",
      "outcome": "fail",
      "revision": 2,
      "rule_loaded": "yes",
      "source": "Codex 2026-12-15, public AgentMessage 2044, response_item 2045 and task_complete 2048. User flagged an unrelated trailing word after a status answer.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-23T19:51:40.748126+00:00",
      "cause": "The first About draft repeated the headline and used generic statements. Revised around specific engineering work.",
      "contrast": "",
      "decision_point": "",
      "effect": "unknown",
      "event_id": "2026-12-23-linkedin-about",
      "expected": "After drafting a substantial response or other substantial prose, run a separate Humanizer pass before delivery. Preserve facts, citations, technical terms, tone, and format.",
      "outcome": "fail",
      "revision": 2,
      "rule_loaded": "yes",
      "source": "LinkedIn About draft. User requested more natural wording and asked whether Humanizer had been applied.",
      "target": "/home/slnnk/ai/AGENTS.md"
    }
  ],
  "expected": "After drafting a substantial response or other substantial prose, run a separate Humanizer pass before delivery. Preserve facts, citations, technical terms, tone, and format.",
  "key": "humanizer-final-prose-pass",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-12-01T19:42:46.602794+00:00",
      "cause": "",
      "event_id": "2026-12-01-agents-humanizer-local-rules",
      "expected": "Use Humanizer to edit substantial drafts and revisions while preserving facts, citations, technical terms, tone, and requested format.",
      "source": "Codex conversation, 2026-12-01, request to apply https://github.com/blader/humanizer in local rules.",
      "summary": "The user requested adding the blader/humanizer skill to local agent rules."
    }
  ],
  "repo": "",
  "revision": 2,
  "scope": "global",
  "summary": "The user chose the Humanizer-edited version and confirmed ongoing use.",
  "system": "agents",
  "target": "/home/slnnk/ai/AGENTS.md",
  "task_id": "",
  "updated": "2026-12-23T19:51:40.748126+00:00",
  "version": 1
}
```
