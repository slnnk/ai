---
system: knowledge-base
status: verified
checked: 2026-12-15
tags: [review, agent-rules]
---
# Quarterly agent architecture review 2026-Q4

## Task

The user approved starting the 2026-Q4 rules review ahead of its first
scheduled offer. After the API preflight, the user stopped this run and
approved using fresh Codex subagents for future quarterly reviews.

## Context

The [initial rollout](2026-12-15-knowledge-base-independent-reviews.md)
required a direct tool-free API request. This session had no configured
OpenAI API access route or verified project model.

## Actions

Inventoried the rule, skill, script, backlog, map and review files by area.
Ran the focused offline scheduling and packet tests. Revised the quarterly
route in the existing knowledge review procedure and setup guide.

## Findings

At the initial stop the offline pilot had passed six tests with zero skips
and no reviewer had been called. The native Codex route was untested at that
point.

## Changes

Updated the [review skill](../../../general/skills/knowledge-review/SKILL.md),
its [protocol](../../../general/skills/knowledge-review/references/protocol.md#quarterly-codex-reviewers),
the [operating rules](../../../general/knowledge/README.md#economical-tool-use)
and the [setup guide](../../../general/knowledge/knowledge-base/setup-another-pc.md#codex-configuration).
The scheduling and monthly API behavior are unchanged.

## Status and risks

The 2026-Q4 run initially stopped during local preparation at the user's
request. No new TODO was opened at that point. The 2027 calendar offer
schedule remains unchanged.

## Restart and independence check

The user explicitly restarted the review on December 15. Four fresh Codex
subagents returned two proposals and two judgments with the proposal order
swapped. The first favored Red for permission safety and the second favored
Blue for applicability. The comparison was inconclusive on those results.

The reviewed sessions had zero recorded tool calls. Codex also injected the
same AGENTS.md bootstrap into all four contexts. It included sampled
incumbent rules for the local-report exception and skill opt-in. The red
reviewer and judges therefore lacked the required blind context. The
comparison is invalid as an independent review. There is no evidence about
whether the reviewers relied on the injected text.

The preliminary internal response covers six cases. It retains the safe
local report shortcut, scoped instruction reads, backlog placement checks,
retrieval verification and test evidence. It keeps the explicit opt-in
limited to its stated skill scope. It establishes no general cost or causal
improvement and authorizes no rule changes.

The private directory `~/ai-data/knowledge-review/2026-Q4` retains the four
original `*.report.md` files, `review-receipts.json` with prompt and report
hashes, `bootstrap-evidence.json` with a hash and minimal rule anchors, and
the separate `internal-evidence-response.md`. It also holds the catalog and
case sources. Keep these records for audit and comparison until the
independence issue has been resolved and the evidence is no longer needed.

At this checkpoint the [quarterly TODO](../../../TODO.md#knowledge-base)
stayed open due to the independent comparison's input boundary. A separate
API route was outside the approved scope. No reviewer rerun or settings
change was made.

## Clarified review scope

The user clarified that the quarterly review should assess how the agent
system is organized and how its mechanisms compare with current best
practices. The six cases document behavior and serve as supporting examples.
They do not cover the structure of the system, the interfaces between its
parts or trade-offs among alternative designs.

| Area | Current design and evidence | What remains to assess |
| --- | --- | --- |
| Instructions and skills | The [global entry point](../../../AGENTS.md) routes to task-specific instructions and the [layered knowledge base](../../../general/knowledge/README.md#layers). This is consistent with [Codex instruction discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md) and [OpenAI's GPT-6 Astra guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) on scoped and concise instructions. [Focused navigation](2026-12-15-agents-instruction-scope.md#findings) reduced one lookup from 120 to seven lines and preserved both approval stages. | Compare what each task actually receives and what it needs. One successful lookup establishes neither overall context efficiency nor behavior across entry points. |
| Retrieval | [Scoped decisions and literal knowledge retrieval](../../../general/knowledge/README.md#knowledge-retrieval) load details when needed, consistent with [Anthropic's context engineering guidance](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents). The [fixed 72-condition suite](2026-11-14-knowledge-base-rules-retrieval-stability.md#verification-and-status) removed five regressions against its baseline. Literal wording in another language can still miss recorded evidence. | Measure both correct delivery of relevant constraints and how agents use them. Search mechanics alone do not measure action selection. |
| Automation and resumption | The [trusted prompt hook and fallback](2026-12-15-knowledge-base-codex-maintenance-hooks.md#actions) share the same daily Git phase and receipt. Resumption restores task-note pointers, which fits [Anthropic's persistent handoff approach](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents). | Assess what work waits on the first daily task, which failure paths have been observed in a live client and how coverage differs across clients. |
| Feedback and evaluation | [Learning records and daily improvement checks](2026-12-15-agents-daily-instruction-review.md#findings) track observed outcomes. [Test receipts](2026-12-15-agents-test-evidence-usage.md#findings) check command, inputs and counts. [OpenAI workflow evaluations](https://developers.openai.com/api/docs/guides/agent-evals) recommend repeatable tests of intermediate actions as well as outcomes. [Anthropic's evaluation guidance](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) distinguishes capability measurement from regression checks. | Separate static lint, deterministic mechanics and behavior under the normal client. A passing result in one category does not establish coverage in the others. |
| Independent review | The current procedure freezes a rubric, swaps proposal order and preserves original results. [OpenAI evaluation guidance](https://developers.openai.com/api/docs/guides/evaluation-best-practices) identifies position and length effects and recommends calibration against human judgments. This run observed a failure at the reviewer input boundary. | Verify that the effective reviewer context excludes incumbent guidance before using judgments for the independent comparison. |
| Execution and cost | The [current executor split](../../../general/knowledge/README.md#economical-tool-use) assigns decisions and verification to the main agent and technical work to Sol, with a direct route for known local reports. The [historical E01 pilot](2026-11-09-knowledge-base-e01-model-delegation-pilot.md#findings) showed that lower helper rates could still increase whole-task cost and elapsed time on short tasks. | The earlier pilot did not test the current Astra and single Sol workflow. Treat coordinator time, context, verification and retries as part of the cost of a correctly completed task. |

For example, a plain backlog listing can use the deterministic helper
directly. A company repository edit needs the company context, the matching
repository and edit rules, and the applicable approval. The executor can
then perform the approved work, and the main agent checks the result.
These paths illustrate where common policy ends and task-specific
instructions begin.

This is a preliminary design comparison based on documentation and existing
checks. Independent assessment of the clarified scope is still pending.
No new experiment, reviewer run, settings change or implementation was
performed. Existing permissions and the restriction on a separate API
remain in effect.

## Approved architecture review procedure

The user approved replacing the quarterly rules comparison with a strategic
review of the agent architecture. The [updated procedure](../../../general/skills/knowledge-review/references/protocol.md#quarterly-scope)
maps the current system and its ownership and interfaces, checks practices
and tools against dated primary sources, and compares feasible alternatives
and a design from scratch under the same constraints. It records prioritized
recommendations and their evidence, trade-offs and limits.

The quarterly review excludes past errors, incidents, corrections, individual
compliance checks and operational knowledge-base maintenance as research
inputs. The six cases and earlier blind comparison remain historical
artifacts. A fresh Codex subagent now provides a critical second opinion on
the current architecture and alternatives using sanitized supplied material
without tools. This stage does not require blindness or a separate API.

The shared calendar still offers the review on the first active sync of each
quarter beginning in 2027. Its title now reflects the architecture scope,
while existing offers under the former title still count for their periods.
This first revision left the monthly scope and route intact.
The [Q4 TODO](../../../TODO.md#knowledge-base) remains open for the
architecture review itself. This turn only changed the procedure.

## Shared monthly and quarterly architecture reviews

The user approved extending the [architecture review protocol](../../../general/skills/knowledge-review/references/protocol.md#shared-scope)
to both periods. Each review covers 13 areas individually and traces the
interfaces and data flows across them. Each compares current practices,
tools and design alternatives using dated primary sources. The monthly
review examines the past month and focuses on incremental improvements.
The quarterly review examines the system's direction and includes a design
from scratch. Both use a fresh Codex subagent for a critical second opinion
without tools or a separate API.

The calendar still uses the first active sync in each period. Its monthly
notice now says architecture review. Earlier period rows and unfinished
factual work remain unchanged. The scheduler no longer invokes a stale-note
count. The standalone staleness helper remains available for operations.
The [Q4 TODO](../../../TODO.md#knowledge-base) stayed open at that point.
Neither audit ran as part of the procedure change.

## Architecture audit completed

The user explicitly launched the Q4 audit on December 15. The review
mapped all 13 areas, traced cross-component flows and compared the current
design with incremental changes, a design from scratch and managed
alternatives. A fresh Codex subagent provided a critical second opinion with
zero recorded tool calls. The main agent resolved its material challenges
and preserved the original response.

The private directory `~/ai-data/knowledge-review/2026-Q4/architecture`
uses 60 KiB on disk. It contains `report.md`, `evidence-map.md`,
`critic.report.md`, `critic.prompt.txt` and `critic.receipt.json`. Retain
them as the audit baseline and evidence for the next applicable review.
The audit recommends retaining the current local sources, scoped
retrieval, agent roles and separate review schedules. It treats whole-task
performance gains and client skill activation as unmeasured. Material
migration decisions need comparable task evidence and controlled recovery
and permissions checks. No change, migration or experiment was approved
by the audit.

### Proposed skill exposure and prompt routing

The link checker requires all canonical skills. The setup guide permits
direct access to the architecture review skill without a runtime link.
The current Codex check returned seven valid links out of eight, with
only that optional link absent. This measures setup consistency. Client
discovery and explicit invocation require separate checks.

Propose one small alignment of the existing checker and guide to distinguish
required links from supported direct access. Keep validation of any
present link's target. In the same decision, review the note-normalization
prompt at its next use so its workflow stays independent of model and
parallel execution choices. The existing permission and routing rules
still apply. Track both proposals together in the [central backlog](../../../TODO.md#knowledge-base).
At this checkpoint implementation was pending user approval.

## P1 skill exposure check

The user approved P1 only. The existing `agent_lint.py --check-links`
recognizes the canonical general Knowledge review skill as a direct entry
point for Codex and jcode. Its `SKILL.md` is required. An absent runtime
registration is valid, and any present registration still has to resolve
to the canonical skill. The checker still requires the other skills'
links. The [setup guide](../../../general/knowledge/knowledge-base/setup-another-pc.md)
describes the direct-access result and limits of the check.

The current Codex profile reports eight valid entries, one explicitly
reported as direct access without a runtime link. Fixtures cover both
clients, including absent and correct registrations, missing source,
dangling links, empty directories, copies, wrong targets and a same-name
company collision. This checks filesystem wiring. Native skill discovery
and explicit invocation were outside this verification.

No runtime links, settings, review artifacts or prompts changed during P1.
P1 is complete. P2 was still a proposal at this checkpoint.

## P2 note-normalization prompt

The user approved P2 on December 15. The
[normalization prompt](../../../general/prompts/normalize-notes.md) now
uses the active task and client settings for model choice and delegation.
It preserves the batch size, one writer per map, serialized updates to
shared destinations, the input and manifest formats, and standard KB
closeout. The normalization workflow itself was not run.

A comparison against the prior files confirmed that the normalization
body and manifest requirements stayed unchanged and the other three
prompts were byte-identical. The learning review and research prompts use
generic model hints and do not require multiple agents.

### Optional extract-recipe model hint

The [extract-recipe prompt](../../../general/prompts/extract-recipe.md)
named a provider's model class as a hint. It has no mandatory delegation
requirement. The user separately approved replacing the hint with the
active task and client default on December 15. Only the model line changed.
All other bytes were verified against the prior prompt. The
[central backlog](../../../TODO.md#knowledge-base) records the completed
change. The prompt was not run.

## Portable lesson

none
