---
system: agents
status: verified
checked: 2026-12-20
tags: [agents, learning]
---
# Agent learning: continuous-discussion-learning

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "If the user only now permits stale data, a background refresh option does not imply the original live read was a mistake. When both an image and a reminder changed, mark the effect confounded.",
  "created": "2026-11-11T17:55:29.575401+00:00",
  "decisions": [
    {
      "at": "2026-12-11T23:15:38.743729+00:00",
      "counterexample": "When both an image and a reminder changed, record the successful task and mark the effect confounded.",
      "decision": "adopted",
      "exception": "Task-only instructions stay within their stated scope. Attribution needs a comparison.",
      "expected": "Capture explicit decisions and corrections within scope, retrieve applicable rules before work and verify later first attempts. Record the observable decision point of an error, test rule boundaries with counterexamples, and evaluate each revision separately from task success.",
      "revision": 2,
      "source": "User requested all six learning improvements on 2026-12-12. See personal/knowledge/log/2026-12-12-knowledge-base-six-learning-improvements.md",
      "target": "/home/slnnk/ai/general/skills/agent-learning/SKILL.md",
      "when": "A substantive discussion supplies a correction, decision or evidence for a rule."
    },
    {
      "at": "2026-12-19T23:08:28.828741+00:00",
      "counterexample": "If the user only now permits stale data, a background refresh option does not imply the original live read was a mistake. When both an image and a reminder changed, mark the effect confounded.",
      "decision": "adopted",
      "exception": "Keep one-off preferences task-scoped. New constraints alone do not prove an earlier miss. Attribution needs a comparison.",
      "expected": "Capture explicit decisions and corrections within scope, retrieve applicable rules before work and verify later first attempts. Record the observable decision point of an error, test rule boundaries with counterexamples, and evaluate each revision separately from task success. Proactively compare user alternatives even when the original worked. Diagnose missed opportunities against prior evidence and guidance, and propose reusable improvements for approval.",
      "revision": 3,
      "source": "User approved proactive analysis of missed solutions after the retrospective on session 01a29069-5925-7f92-8687-69bed7eff789.",
      "target": "/home/slnnk/ai/general/skills/agent-learning/SKILL.md",
      "when": "A substantive discussion supplies a correction, decision, alternative approach or evidence for a rule."
    }
  ],
  "evaluations": [],
  "exception": "Keep one-off preferences task-scoped. New constraints alone do not prove an earlier miss. Attribution needs a comparison.",
  "expected": "Capture explicit decisions and corrections within scope, retrieve applicable rules before work and verify later first attempts. Record the observable decision point of an error, test rule boundaries with counterexamples, and evaluate each revision separately from task success. Proactively compare user alternatives even when the original worked. Diagnose missed opportunities against prior evidence and guidance, and propose reusable improvements for approval.",
  "key": "continuous-discussion-learning",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-11-11T17:55:29.575401+00:00",
      "cause": "",
      "event_id": "discussion-learning-20261111-continuous-discussion-learning",
      "expected": "Capture explicit decisions and corrections, preserve their scope, retrieve/read rules before work, and record evidenced outcomes on subsequent applicable tasks before completion.",
      "source": "User decision 2026-11-11 in current discussion: continuous learning, repository artifacts, YouTrack comments, confirmations retained; review November 20.",
      "summary": "User requested continuous learning from all available substantive discussions."
    }
  ],
  "repo": "",
  "revision": 3,
  "scope": "global",
  "summary": "User requested continuous learning from all available substantive discussions.",
  "system": "agents",
  "target": "/home/slnnk/ai/general/skills/agent-learning/SKILL.md",
  "task_id": "",
  "updated": "2026-12-19T23:08:28.828741+00:00",
  "version": 1,
  "when": "A substantive discussion supplies a correction, decision, alternative approach or evidence for a rule."
}
```
