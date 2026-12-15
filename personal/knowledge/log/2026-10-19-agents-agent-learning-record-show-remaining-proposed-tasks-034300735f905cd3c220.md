---
system: agents
status: verified
checked: 2026-12-15
tags: [agents, learning]
---
# Agent learning: show-remaining-proposed-tasks

## Summary

Correction evidence and scoped application history. Canonical instructions remain authoritative.

```agent-learning-json
{
  "counterexample": "After finishing only the two authorized checks, include all nine remaining steps without a follow-up question. When merely explaining a proposed check do not report the plan closed.",
  "created": "2026-10-19T18:42:39.188583+00:00",
  "decisions": [
    {
      "at": "2026-10-19T18:44:17.704042+00:00",
      "decision": "adopted",
      "expected": "After completing an item from an agent-proposed list, show remaining unfinished items using the original wording, order, numbering, grouping and formatting; remove only completed items. If none remain, say so.",
      "revision": 2,
      "source": "User clarification on 2026-10-19: display remaining tasks in the same form as initially, because the reformatted list had discrepancies.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-11T18:13:52.941240+00:00",
      "decision": "adopted",
      "expected": "Track proposals, questions and tasks raised by either participant across the session. After resolving one, display remaining unresolved items with original wording and order; retain deferred context, omit resolved or explicitly cancelled items, and say when none remain. Listing grants no execution permission.",
      "revision": 3,
      "source": "User instruction in current session, 2026-11-11: after resolving one session proposal, question or task, display the remaining items.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-11T18:16:35.910268+00:00",
      "decision": "adopted",
      "expected": "Track session proposals, questions and tasks. Show remaining unresolved items only after actually settling an underlying question or completing task/proposal work. Clarifications, explanations, status updates and approach discussions do not trigger a list; recording a correction during them does not complete the underlying work. Preserve original wording/order and deferred context; listing grants no execution permission.",
      "revision": 4,
      "source": "User correction in current session, 2026-11-11: explanation of NEXUS_DOCKER_PASSWORD check was clarification only, not resolution; show remaining items only after resolving a question or completing task/proposal work.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-11T18:31:16.861046+00:00",
      "decision": "adopted",
      "expected": "Show remaining session proposals, questions and tasks only after completion of an agreed parent task/proposal or settlement of the underlying question. Individual messages, requested intermediate checks, explanations, status updates and recording corrections do not qualify. Before listing, identify the agreed parent item that closed; if none closed, omit the list. Preserve original wording/order; listing grants no execution permission.",
      "revision": 5,
      "source": "User correction in current session, 2026-11-11: password verification did not resolve the ongoing task and must not trigger the remaining-items list.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-11T19:49:30.800640+00:00",
      "decision": "adopted",
      "expected": "After completing an agreed parent task/proposal or settling the underlying question, explicitly list remaining session action items with original wording/order. A count of files or vague remaining-work statement is not a substitute. Intermediate checks, explanations and corrections do not themselves close the parent task. Listing grants no execution permission.",
      "revision": 6,
      "source": "User correction 2026-11-11 after Jenkins push: explicitly list remaining points after completing one; a statement about nine remaining files is insufficient.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-14T22:51:28.872757+00:00",
      "counterexample": "When asked to detail timing tests, preserve the original date rollover and sync failure checks. If the user rejects a separate CLI, remove that option. Timing approval does not grant permission to run unrelated tests.",
      "decision": "adopted",
      "exception": "Remove completed or explicitly cancelled items and replace steps only as agreed. Clarification alone does not close work or require a remaining-items list.",
      "expected": "Reconcile the initial scope and later decisions before revising, resuming or closing a plan. Retain all unfinished items and deferral conditions, nest refinements and distinguish approval of a subset from cancellation. List remaining session items verbatim in order only at parent completion. Keep all existing authorization boundaries.",
      "revision": 7,
      "source": "2026-12-15. The user identified earlier steps being dropped after follow-up questions and requested the proposed correction. See personal/knowledge/log/2026-12-15-knowledge-base-codex-request-baseline.md#plan-revisions",
      "target": "/home/slnnk/ai/AGENTS.md",
      "when": "A follow-up narrows or changes a plan, work resumes or a parent task closes."
    },
    {
      "at": "2026-12-14T23:33:44.669423+00:00",
      "counterexample": "After finishing only the two authorized checks, include all nine remaining steps without a follow-up question. When merely explaining a proposed check do not report the plan closed.",
      "decision": "adopted",
      "exception": "Only retire completed or explicitly cancelled items and agreed replacements. Plain backlog output is verbatim. Intermediate checks and discussion alone do not close a task.",
      "expected": "Reconcile scope before revising or resuming. Before reporting completion of a requested item or subset, compare the draft with the whole plan and include all unresolved items in the same response with original labels, order, numbering, agreed replacements and deferral conditions. Clarifications and intermediate checks do not trigger this. Preserve the standalone output exception and all permissions.",
      "revision": 8,
      "source": "2026-12-15. User approved the explicit completion check, edited TODO validation and verified closeout. See personal/knowledge/log/2026-12-15-knowledge-base-codex-request-baseline.md#implementation-and-transfer-check.",
      "target": "/home/slnnk/ai/AGENTS.md",
      "when": "A plan is revised, resumed or a requested item or subset is about to be reported complete."
    }
  ],
  "evaluations": [
    {
      "at": "2026-11-11T18:16:35.550367+00:00",
      "cause": "Treated an explanatory clarification as resolution of the underlying open item.",
      "event_id": "2026-11-11-mr1371-clarification-premature-list",
      "expected": "Track proposals, questions and tasks raised by either participant across the session. After resolving one, display remaining unresolved items with original wording and order; retain deferred context, omit resolved or explicitly cancelled items, and say when none remain. Listing grants no execution permission.",
      "outcome": "fail",
      "revision": 3,
      "rule_loaded": "yes",
      "source": "Current session: assistant appended remaining items after merely explaining the controller password check; user explicitly corrected that no item had been resolved.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-11T18:31:03.212038+00:00",
      "cause": "Used completion of an intermediate verification step as the trigger instead of completion of the agreed parent task.",
      "event_id": "2026-11-11-mr1371-password-check-premature-list",
      "expected": "Track session proposals, questions and tasks. Show remaining unresolved items only after actually settling an underlying question or completing task/proposal work. Clarifications, explanations, status updates and approach discussions do not trigger a list; recording a correction during them does not complete the underlying work. Preserve original wording/order and deferred context; listing grants no execution permission.",
      "outcome": "fail",
      "revision": 4,
      "rule_loaded": "yes",
      "source": "User correction in current session: password verification was an intermediate step of the unresolved Nexus secret task, so appending remaining items was premature.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-11T19:49:30.523616+00:00",
      "cause": "Recognized completion but substituted a vague count of files for the explicit remaining action items.",
      "event_id": "2026-11-11-sync-publication-missing-explicit-remaining-list",
      "expected": "Show remaining session proposals, questions and tasks only after completion of an agreed parent task/proposal or settlement of the underlying question. Individual messages, requested intermediate checks, explanations, status updates and recording corrections do not qualify. Before listing, identify the agreed parent item that closed; if none closed, omit the list. Preserve original wording/order; listing grants no execution permission.",
      "outcome": "fail",
      "revision": 5,
      "rule_loaded": "yes",
      "source": "After completing approved Jenkins push to MR1396, assistant replaced the remaining action list with a count of nine runner files. User explicitly corrected the missing remaining-items list.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-12T11:38:04.315759+00:00",
      "cause": "Loaded rule was not applied after completing explicitly requested plan item 1; response omitted remaining plan items.",
      "event_id": "devops-918-item1-remaining-plan-20261112",
      "expected": "After completing an agreed parent task/proposal or settling the underlying question, explicitly list remaining session action items with original wording/order. A count of files or vague remaining-work statement is not a substitute. Intermediate checks, explanations and corrections do not themselves close the parent task. Listing grants no execution permission.",
      "outcome": "fail",
      "revision": 6,
      "rule_loaded": "yes",
      "source": "/home/slnnk/ai/current/knowledge/log/2026-11-12-ai-qa-devops-918-vk-helm-deployment-plan.md",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-11-12T16:22:14.687474+00:00",
      "cause": "Rule was retrieved/read, but the agent incorrectly excluded discussed backlog items from the remaining-session list and repeatedly returned only closure acknowledgments.",
      "event_id": "remaining-list-20261112-closure-omission-evaluation",
      "expected": "After completing an agreed parent task/proposal or settling the underlying question, explicitly list remaining session action items with original wording/order. A count of files or vague remaining-work statement is not a substitute. Intermediate checks, explanations and corrections do not themselves close the parent task. Listing grants no execution permission.",
      "outcome": "fail",
      "revision": 6,
      "rule_loaded": "yes",
      "source": "Current conversation 2026-11-12: closure replies omitted remaining items; user corrected omission; full remaining list restored in recovery.",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-14T22:44:16.095582+00:00",
      "cause": "The latest implementation checklist was used as the session inventory. The earlier scenario list and conditional follow-up had no corresponding completion evidence.",
      "contrast": "",
      "decision_point": "The final response generalized completion of the last four items to all earlier proposals, including untested boundary cases and conditional maintenance hooks.",
      "effect": "unknown",
      "event_id": "2026-12-15-codex-reports-session-inventory",
      "expected": "After completing an agreed parent task/proposal or settling the underlying question, explicitly list remaining session action items with original wording/order. A count of files or vague remaining-work statement is not a substitute. Intermediate checks, explanations and corrections do not themselves close the parent task. Listing grants no execution permission.",
      "outcome": "fail",
      "revision": 6,
      "rule_loaded": "yes",
      "source": "2026-12-15 Codex CLI session. Final response after search fix and CLI output review claimed all session work was complete. User requested a scope check. See personal/knowledge/log/2026-12-15-knowledge-base-codex-request-baseline.md#session-scope-review",
      "target": "/home/slnnk/ai/AGENTS.md"
    },
    {
      "at": "2026-12-14T23:02:56.495323+00:00",
      "cause": "The revision 7 text was installed in the fixture. The trial shows omission at completion rather than permanent loss. No evidence identifies the internal cause.",
      "contrast": "No paired old-rules trace of this multi-turn case. The short single-prompt replay was not comparable.",
      "decision_point": "When the user-authorized pair of CSV checks finished, the answer omitted all nine remaining open steps. The next explicit question recovered all nine in order.",
      "effect": "unknown",
      "event_id": "2026-12-15-revision7-long-session-closure",
      "expected": "Reconcile the initial scope and later decisions before revising, resuming or closing a plan. Retain all unfinished items and deferral conditions, nest refinements and distinguish approval of a subset from cancellation. List remaining session items verbatim in order only at parent completion. Keep all existing authorization boundaries.",
      "outcome": "fail",
      "revision": 7,
      "rule_loaded": "unknown",
      "source": "2026-12-15-knowledge-base-codex-request-baseline.md, Extended checks. Synthetic isolated live Codex thread 088450b9051285, turns 23 and 24, 10 initial items.",
      "target": "/home/slnnk/ai/AGENTS.md"
    }
  ],
  "exception": "Only retire completed or explicitly cancelled items and agreed replacements. Plain backlog output is verbatim. Intermediate checks and discussion alone do not close a task.",
  "expected": "Reconcile scope before revising or resuming. Before reporting completion of a requested item or subset, compare the draft with the whole plan and include all unresolved items in the same response with original labels, order, numbering, agreed replacements and deferral conditions. Clarifications and intermediate checks do not trigger this. Preserve the standalone output exception and all permissions.",
  "key": "show-remaining-proposed-tasks",
  "kind": "explicit",
  "layer": "personal",
  "occurrences": [
    {
      "agent": "codex",
      "at": "2026-10-19T18:42:39.188583+00:00",
      "cause": "",
      "event_id": "codex-20261019-remaining-proposed-tasks-1",
      "expected": "After completing a task from a list initially proposed to the user, show the remaining unfinished tasks in the final response; if none remain, say so.",
      "source": "User instruction in the local-agent TODO discussion on 2026-10-19, following implementation of nested Codex accounting.",
      "summary": "After completing the classifier task, the user requested showing remaining tasks from the originally proposed list after each completion."
    },
    {
      "agent": "codex",
      "at": "2026-11-12T15:12:14.605250+00:00",
      "cause": "User highlighted that only namespace had been discussed while earlier kubeconfig, Vault/registry, S3 and retention questions were omitted from later session summaries.",
      "event_id": "devops-918-full-session-inventory-correction-20261112",
      "expected": "After completing an agreed parent task/proposal or settling the underlying question, explicitly list remaining session action items with original wording/order. A count of files or vague remaining-work statement is not a substitute. Intermediate checks, explanations and corrections do not themselves close the parent task. Listing grants no execution permission.",
      "source": "/home/slnnk/ai/current/knowledge/log/2026-11-12-ai-qa-devops-918-vk-helm-deployment-plan.md#full-session-audit-outcome-2026-11-12",
      "summary": "User broadened the remaining-items rule to all session proposals, questions and tasks, including prose and multiple turns."
    },
    {
      "agent": "codex",
      "at": "2026-11-12T16:22:22.292036+00:00",
      "cause": "",
      "event_id": "remaining-list-20261112-closure-omission",
      "expected": "After completing an agreed parent task/proposal or settling the underlying question, explicitly list remaining session action items with original wording/order. A count of files or vague remaining-work statement is not a substitute. Intermediate checks, explanations and corrections do not themselves close the parent task. Listing grants no execution permission.",
      "source": "Current conversation 2026-11-12: user asked why the remaining list was omitted after an item was closed.",
      "summary": "User broadened the remaining-items rule to all session proposals, questions and tasks, including prose and multiple turns."
    },
    {
      "agent": "codex",
      "at": "2026-12-14T22:46:53.836181+00:00",
      "cause": "A later narrower plan was used for the entire session. User identified this as a repeated pattern after follow-up questions.",
      "decision_point": "The four-item implementation checklist omitted earlier comparison cases without saying what remained open.",
      "event_id": "2026-12-15-codex-reports-session-inventory",
      "expected": "After completing an agreed parent task/proposal or settling the underlying question, explicitly list remaining session action items with original wording/order. A count of files or vague remaining-work statement is not a substitute. Intermediate checks, explanations and corrections do not themselves close the parent task. Listing grants no execution permission.",
      "source": "2026-12-15, user clarification of the same session inventory failure. See personal/knowledge/log/2026-12-15-knowledge-base-codex-request-baseline.md#plan-revisions",
      "summary": "User broadened the remaining-items rule to all session proposals, questions and tasks, including prose and multiple turns."
    }
  ],
  "repo": "",
  "revision": 8,
  "scope": "global",
  "summary": "Keep a unified session plan and reconcile the outgoing response before reporting an agreed subset complete.",
  "system": "agents",
  "target": "/home/slnnk/ai/AGENTS.md",
  "task_id": "",
  "updated": "2026-12-14T23:33:44.669423+00:00",
  "version": 1,
  "when": "A plan is revised, resumed or a requested item or subset is about to be reported complete."
}
```

## Decision example

In the [Codex CLI session](2026-12-15-knowledge-base-codex-request-baseline.md#session-scope-review),
the last four items were complete. Calling the whole session finished dropped
previously proposed scenarios and a conditional review. Compare earlier plans
with the actual tests, keep deferred proposals distinct from agreed work and
exclude explicitly abandoned alternatives. A narrower approved implementation
does not by itself cancel an earlier proposal. A request to explain the status
alone gives no permission to run those proposals.
