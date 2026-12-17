---
system: agents
status: verified
checked: 2026-12-16
tags: [practice-discovery, weekly, screening]
---
# Second early weekly review of agent practices for December 16

practice-review weekly 2026-12-16-2

## Task

The user requested a second early weekly review on December 16, followed by
support for multiple early reviews on the same day. Preserve the existing
weekly and monthly calendar and the earlier review's evidence and decisions.

## Context

The first request called for the weekly search script. The agent selected and
ran the discovery scan. The user clarified that they wanted an additional
review of the queue, so the scan alone did not fulfill the request. The scan
finished at 00:41 Moscow time with 28 sources checked, no errors, 10 new and
five changed versions. No further scan was needed.

The [first December 16 review](2026-12-16-agents-practice-review-weekly-early.md)
already covered fixture clocks, serialized inputs, evidence retention,
per-request token peaks and judge panels. The [daily analysis](2026-12-16-agents-daily-metrics-review.md)
found no uncaught recurring need for these practice candidates. This review
uses the fresh versions and reserve after that review. It does not reopen
earlier decisions.

## Actions

Screened each of the 15 fresh IDs and considered the 161 previously retained
entries. Read primary source materials for each fresh item, using the public
GitHub API for the two issue pages unavailable through web search. Read the
relevant implementation or test where cited. Selected five fresh records and
seven reserve records for more detailed study. The eight slots for demonstrated
needs remain empty. There are eight explorations and four unexpected ideas.

Register the review with `practice_monitor.py complete weekly --early
--report-id 2026-12-16-2` and the selected, retained and excluded IDs. The
regular December 21 review can reuse these findings after matching the source
revision and checking that the local need and evidence still apply. The
monitor records decisions for this version only. If a changed version returns
to the queue, verify the changed source and screen the new ID.

## Findings

### Screening

| Version ID | Public source | Observed revision fingerprint | Disposition |
| --- | --- | --- | --- |
| `c2ddd1ff7991` | [Rust Anything](https://github.com/erkamyaman/rust-anything) | `bf466b432437b11ccfc7e6f48abc3af17b01ebe06f6bf3a6088bbf658efb134a` | Studied. The updated acceptance of specific differences is distinct from the existing parity study. |
| `74976324885c` | [OpenGame](https://github.com/nexu-io/opengame) | `74c254b0a3f9d22fc96ebc851cfbd784ee454e5054aa0cb5f8644220df15295b` | Excluded. Templates, game engine controls, playtests and publishing target a different workflow. |
| `5b9492b82d8b` | [Codex #68323](https://github.com/openai/codex/issues/68323) | `3d2c4cb45f47c7a2c10149c5f59fbbb1fbe4c4ee6cf472d6b5086e999fc155eb` | Retained. Reconnect and lost execution records describe a reproducibility lead for long Desktop sessions. The cause remains open. |
| `03e14b0462c2` | [Codex #68328](https://github.com/openai/codex/issues/68328) | `1552b1e4ef956558a3e84895e14f4322af30b264a0a5d1695a66e0d59e5e994a` | Excluded. The report concerns a specific automation request and does not establish a transferable mechanism. |
| `4a5be2f3c674` | [Codex #68329](https://github.com/openai/codex/issues/68329) | `7a36f9ee2d61e91923ce1485ae09efaf20015585d57d825f0892135f7d4ae374` | Studied. A child connector lookup waited for interaction in the parent TUI. |
| `2c2aa289db9e` | [Codex #68330](https://github.com/openai/codex/issues/68330) | `b9a92cfc30ebb98f4b40e4f0b06b1b7d836b6ea6ca2269eee10947ec0f8c4d18` | Excluded. The Windows Desktop model selector report establishes correlation with a thread type and leaves the cause open. |
| `b71d08b8f6b6` | [Codex #68331](https://github.com/openai/codex/issues/68331) | `65042d923434abb2d66c276c3b12aa37fdfbfd6eeca8db21dbd8606ca5b67701` | Excluded. The unknown share covers daily analytics. The available data cannot attribute the live five-hour quota. The earlier review already covers this distinction. |
| `da1b921faa28` | [Codex #68332](https://github.com/openai/codex/issues/68332) | `bd19a93bbe13303a405d9fce6aebfbd75941c1e066a65ac7434d3d91c7d476b7` | Excluded. Clipped lines in the Windows VS Code diff viewer do not affect the current CLI workflow. |
| `7d5ffc938fd8` | [Codex #68333](https://github.com/openai/codex/issues/68333) | `e3c3599d5366322bb91a573c691d414cb51f79fa85b71d09579d1672f6976588` | Excluded. The Desktop report describes a lost checkpoint after interruption. Existing task receipts already address local recovery. |
| `31d3c6efefed` | [Codex #68334](https://github.com/openai/codex/issues/68334) | `e96f19c36ed8062975070ae20e38e010723a65fb9e98b8759f763780a457ce3e` | Excluded. The report concerns a macOS Computer History recorder left stopped after a reboot. |
| `ab7e892e5938` | [Open Artifacts](https://github.com/openartifactsai/open-artifacts) | `eb91050ba9c3247abfd872f43a67bd78e9732c648b9171702c863f959b757db6` | Studied. Human review comments travel with stable IDs and saved anchors. |
| `0e8b05917b37` | [agent-desktop](https://github.com/vercel-labs/agent-desktop) | `235fa1ec4b7b9f8781877e050be72a8a9bf5d656013f2fbe1aec15580e876d4b` | Studied. It distinguishes action delivery from retry eligibility. |
| `cfe54bd4e6f7` | [fx](https://github.com/vercel-labs/fx) | `f832c2a55aea508b50a04ddb8412a7e00470ff2ecd9b8ec98b38f117cfc0a37a` | Excluded. Alternative interactive agent, with explicit tooling support for diagnostics. No client replacement need was observed. |
| `b97b18ee4d99` | [tui](https://github.com/vercel-labs/tui) | `e4426edf72db0d084b1405a8bd5f3fd886bb04703be33e89a1db710e414500dc` | Studied. In-memory terminal tests expose rendered cells and input handling. |
| `b0817394a894` | [zerolang](https://github.com/vercel-labs/zerolang) | `8634416065f8aeb4df43e8059b544e317c0ce2183273f566d9cd9d612a6d3244` | Excluded. Its validated machine-code revisions and source/native parity serve a toolchain outside the current work. |

These are collector fingerprints. The linked upstream commits identify the
implementation examined and are separate evidence.

| Reserve version ID | Source | Observed revision fingerprint |
| --- | --- | --- |
| `c9c6f972a2b1` | arXiv | `52349ad22b1680da3c79abaebeadb597ea5cae68fbf6af03063630a69e4d8857` |
| `6c6bd28e8c22` | arXiv | `5e11c7ca6a57c421794553749a8db5b10f05511fe0ec66310ed7e136faf03004` |
| `13abfa0ee516` | Vercel Labs | `ba4a7a166703d7ec5358a40823555bfa9c265219cec044d73b0eaa1f00f543da` |
| `00b8d2411d45` | Addy Osmani | `7d22e0fc63796846bc3d68601c801c7739bf660b6cf393ef02c1afcf128e7727` |
| `65652b27cc38` | Agent Harnesses radar | `9aa5e1cf2ecb65caadc01aba6f68eac9b5bca300987a088ede665b481be1dc22` |
| `aa71383faa45` | Vercel Labs | `1014248368f1fecf3e44bd4c499d6ff45b887811616781a0fbc8549ab05ba786` |
| `566baa8a7997` | Agent Harnesses radar | `43364e5cc3971c9a3ab2d22e602650425347b77a5834d23042feec2b6ed55339` |

### Explorations

1. **Visible authentication blockers.** In [Codex #68329](https://github.com/openai/codex/issues/68329),
   a user reported that three read-only GitHub connector calls in a child
   thread stalled until interrupted after 367 seconds. The configured GitHub
   CLI could read the repository through its own authentication. The report
   leaves both the cause and generality unknown. Our
   [progress procedure](../../../general/knowledge/README.md#progress-and-execution-status)
   already asks the agent to identify waiting operations and required user
   actions. If the same problem appears locally, compare current behavior with
   a bounded run that returns the interaction requirement to the parent.
   The useful result would be a timely, explicit blocker with no duplicate
   sign-in prompt and no unauthorized access attempt.
2. **Check delivery before retrying.** [agent-desktop's ref resolver](https://raw.githubusercontent.com/vercel-labs/agent-desktop/e0f9adf237f3027f9799e4cc00e83e481758c799/crates/core/src/refs/resolve_saved_ref.rs)
   resolves the target anew in its live window. Its
   [dispatch tests](https://raw.githubusercontent.com/vercel-labs/agent-desktop/e0f9adf237f3027f9799e4cc00e83e481758c799/src/dispatch/disposition_tests.rs)
   distinguish a known refusal from a timed-out mutation whose delivery is unknown.
   The [error guide](https://agent-browser.dev/desktop/errors-and-recovery)
   requires inspecting the result before retrying an uncertain modification.
   We already [recheck live state](../../../general/knowledge/README.md#task-resumption).
   Consider the explicit delivery distinction if an authorized UI task has an
   ambiguous write result. A test would distinguish a refusal, a confirmed write
   and a timeout by checking that the ambiguous branch reads before acting.
3. **Test terminal behavior without a real terminal.** The
   [tui test API](https://tui-sdk.dev/docs/guides/testing) simulates input and
   reads rendered cells, with an explicit clock for timed UI states. The
   [upstream tests](https://raw.githubusercontent.com/vercel-labs/tui/c534bfcda1c2ef82374ddafdaa7995e5c217c54a/packages/tui/test/test-app.test.ts)
   cover wide characters, interactions, styles and resize. Our KB reports
   use [output and replay assertions](2026-12-15-agents-practice-discovery.md#rollout-verification).
   Revisit cell-level tests when a reproduced rendering or input bug survives
   existing assertions. A useful case would fail on the clipped or misplaced
   content, with a near case at a width that should render normally.
4. **Preserve passing cases while fixing failures.** [PS-Harness section 4](https://arxiv.org/html/2612.22663v1#S4)
   screens prompt revisions on paired failures and passing anchors before its
   separate holdout evaluation. Its results cover benchmark tasks under
   defined budgets. The local
   [pair preflight](2026-12-15-agents-experiment-preflight.md) controls input
   differences and the [learning procedure](../../../general/skills/agent-learning/references/operations.md#baseline-difficulty-check)
   checks counterexamples and baseline room for improvement. Retain the
   distinction between quickly screening a draft and making a generalization
   claim if a future comparison is separately approved.
5. **Account for shell setup separately.** [AgentTax section 4.1.3](https://arxiv.org/html/2612.22614v1#S4.SS1.SSS3)
   tracks shell initialization independently of the payload command in an HPC
   environment. Its reported 8.3 versus 0.1 seconds compare shells under the
   cluster software and account configuration. Our
   [request baseline](2026-12-15-knowledge-base-codex-request-baseline.md)
   counts requests and command events, without that timing attribution. If
   slow starts become observable here, measure an identical no-op and one
   representative authorized helper under the same environment before changing
   startup behavior. Confirm output parity and a reproducible timing benefit.
6. **Exercise write retries against seeded service state.** [Emulate's Slack
   support](https://github.com/vercel-labs/emulate#slack) can resend a recorded
   event to exercise deduplication with the same event ID. The published README
   describes optional strict scopes and service gaps, which affect the fidelity
   of permission testing. Existing monitor tests cover local receipt retries.
   Consider the emulator only for an authorized integration with a supported
   API and an uncovered repeated delivery case. The baseline and comparison
   should check repeat handling against the same seeded state and ensure a
   different event still reaches the handler.
7. **Audit different kinds of configuration separately.** In
   [Audit your Agent files](https://addyosmani.com/blog/audit-your-agent-files/),
   Addy Osmani uses configuration diagnostics, a separate memory review and a
   periodic check of whether instructions still earn their place. This is a
   practitioner's process, with no causal measurement in the article. The local
   [instruction lint](../../../general/knowledge/README.md#agent-instruction-lint)
   and [daily review](2026-12-16-agents-daily-metrics-review.md) already separate
   mechanical validation, coverage and usefulness.
8. **Separate save confirmation from rendered readback.** The
   [Autobot operating contract](https://raw.githubusercontent.com/demeyer1/autobot/8ba6edaf5f13eb1a0efc17458d2578c6e4422b02/AGENTS.md)
   requires separate evidence for destination update, save and rendered
   readback. A distinct validator label is a consistency check. The coordinator
   must establish actual independence. Local
   [external-change approvals](../../../general/knowledge/README.md#external-changes)
   and [review rules](../../../general/knowledge/README.md#review-evidence)
   already govern the applicable cases. The three stage distinctions help
   describe an inconclusive delivery without adopting a new host.

### Unexpected ideas

1. **Bind reviewed exceptions to content.** The
   [Rust Anything gate](https://raw.githubusercontent.com/erkamyaman/rust-anything/82b64aba85c1f400536dd4cb2a73de5821611eff/src/gate.rs)
   stores known difference identities and consumes each reviewed entry once.
   An equal-size substitution still adds an unreviewed difference, and a
   count-only baseline requires review to establish identities. Our
   [existing parity recommendation](2026-12-01-knowledge-base-skills-leaderboard-assessment.md#candidate-changes-with-local-owners)
   covers authorized helper rewrites. The new detail strengthens how to model
   accepted exceptions in such a rewrite. Current
   [publication training](../../../general/knowledge/README.md#supervised-gitmr-training-started-2026-10-08)
   already requires reapproval for material changes.
2. **Keep visual feedback anchored and addressable.** The
   [Open Artifacts comment contract](https://raw.githubusercontent.com/openartifactsai/open-artifacts/420fdb54a183e00dffb9094dc5d7522488703304/artifact-types/docs/reference/comments.md)
   carries a thread ID, quoted context and a block or cell target. The
   [end-to-end test](https://raw.githubusercontent.com/openartifactsai/open-artifacts/420fdb54a183e00dffb9094dc5d7522488703304/e2e/comment-annotations.test.mjs)
   checks that separately stored annotations survive delivery and replies use
   the original thread. The useful practice is to re-read the current anchor
   before an edit and preserve the original feedback. Existing document comments
   and KB source links suffice for current work.
3. **Keep authentication outside a hosted guest.** The
   [Sandbox Credential Binding draft](https://raw.githubusercontent.com/vercel-labs/sandbox-credential-binding/7b0eb5657557f277b3a1cbe7aa45ba403317a8c0/spec/sandbox-credential-binding-v0.1.md)
   describes substituting scoped credentials at a trusted egress layer without
   delivering the credentials to the guest. The
   [conformance tests](https://raw.githubusercontent.com/vercel-labs/sandbox-credential-binding/7b0eb5657557f277b3a1cbe7aa45ba403317a8c0/packages/vercel-sandbox-adapter/test/conformance.test.mjs)
   include expiration. This draft assumes an enforceable outer egress boundary
   and distinguishes permission to connect from permission to authenticate.
   It may be a design reference when an approved hosted runner actually needs
   scoped access. The current local review uses public sources and no credentials.
4. **Keep process and semantic completion evidence.** The
   [YYLO harness](https://raw.githubusercontent.com/yylo-dev/yylo-benchmark/9aae364058963ead03e2780ee3104b346690cbac/src/v2/harness.ts)
   checks a workflow manifest's terminal semantics in addition to the subprocess
   outcome. Its [evaluators](https://raw.githubusercontent.com/yylo-dev/yylo-benchmark/9aae364058963ead03e2780ee3104b346690cbac/src/v2/evaluators.ts)
   retain structured separate assessments, including unknown. Our
   [existing verified-step receipts](2026-12-12-knowledge-base-six-learning-improvements.md#changes)
   also bind evidence to an output and the latest attempt. This gives another
   example for designing a test of a process that exits cleanly while its
   requested result remains incomplete.

## Recommendations

- deferred `4a5be2f3c674` Visible connector authentication blocker. Revisit after a comparable local stall.
- deferred `0e8b05917b37` Action delivery states. Revisit on an authorized UI path with an uncertain write.
- deferred `b97b18ee4d99` Cell-level terminal test. Revisit after a rendering or input defect escapes current assertions.
- rejected `c9c6f972a2b1` Adopt PS-Harness. Existing comparisons already have baseline and regression checks.
- deferred `6c6bd28e8c22` Measure shell setup separately. Revisit after a locally measurable startup delay.
- deferred `13abfa0ee516` Emulate event retries. Revisit for a supported integration with an untested deduplication contract.
- rejected `00b8d2411d45` Add a separate agent-file audit. Existing reviews already cover the useful distinctions.
- rejected `65652b27cc38` Adopt Autobot's completion procedure. Retain its stage distinctions as review evidence when applicable.
- rejected `c2ddd1ff7991` Install Rust Anything. Reuse approval by identity in a relevant authorized parity check.
- rejected `ab7e892e5938` Install Open Artifacts. Retain anchored feedback and reply in existing comment channels.
- deferred `aa71383faa45` Sandbox Credential Binding. Revisit when an approved hosted guest has a concrete need for scoped egress authentication.
- rejected `566baa8a7997` Install YYLO Benchmark. Existing receipts and tests cover the useful process and output distinction.

## Limits

This review did not install or run upstream code, reproduce vendor incidents,
or approve a pilot. Issue reports give observed symptoms, with unresolved causes.
The reserve screening identified relevant candidates and left unselected
versions available. No unsupported need was added to fill the eight vacant
slots.

## Changes

The [practice monitor](../../../general/scripts/practice_monitor.py) accepts
additional weekly reports by local date and sequence, uses that full ID for
study decisions and TODO entries, and retains date-based lookup for existing
reports. It checks the report marker, rejects an already registered ID or
source, and keeps both scheduled periods in place. The
[practice procedure](../../../general/skills/agent-learning/references/practice-reviews.md#complete-a-report)
documents the new command.

The practice, notice-watch, Codex maintenance and sync suites passed 93 tests
in total. Fixtures cover two early reviews on one date, a later scheduled
review on that date, independent decisions, monthly summaries after receipt
expiry, and retry after interrupted state save. The first early test run found
that TODO descriptions reject ISO dates in human-facing titles. The title now
uses the existing localized date format and distinguishes the sequence.

## Status and risks

The report's recommendations belong to its open [backlog entry](../../../TODO.md#knowledge-base).
Further decisions or implementation of any candidate require a separate request.

## Portable lesson

none

## Task metrics: agents-weekly-early-20261216-2

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-weekly-early-20261216-2",
  "created": "2026-12-16T00:53:23.746447+03:00",
  "first_result": "fail",
  "final_result": "pass",
  "state": "closed",
  "kind": "research",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": 1,
  "unnecessary_actions": 1,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Initial manual scan did not deliver the requested weekly review. Screened all 15 fresh versions, compared 12 source mechanisms, and verified support for separate early weekly reports with 93 related tests.",
  "operations": {
    "weekly-practice-review": "2026-12-16T00:53:23.746510+03:00"
  },
  "updated": "2026-12-16T00:53:23.746519+03:00",
  "unnecessary_since": "2026-12-16T00:53:23.746519+03:00"
}
```
