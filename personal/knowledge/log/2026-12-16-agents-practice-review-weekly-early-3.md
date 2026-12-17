---
system: agents
status: verified
checked: 2026-12-16
tags: []
---
# Third early weekly review of agent practices for December 16

practice-review weekly 2026-12-16-3

## Task

The user clarified that the requested out-of-cycle run should produce a fresh list of practices to review. The initial collection finished successfully. The clarification expanded the result from a collection receipt to a dated practice report with a decision task.

## Context

The [December 15 daily metrics review](2026-12-16-agents-daily-metrics-review.md) was already complete. It found no unresolved recurring problem that justified a new search topic for this report. The regular weekly and monthly reviews remain due December 21 and January 15. The [first December 16 report](2026-12-16-agents-practice-review-weekly-early.md) and [second December 16 report](2026-12-16-agents-practice-review-weekly-early-2.md) provided the exclusions and baselines for this batch.

## Actions

Ran `practice_discovery.py scan` once. All 28 public sources completed in 6.17 seconds, yielding 13 new records and two updated records. Compared the weekly brief and the 15 unscreened and 155 retained records with the earlier reports. Read first-party articles, published research, repository code and available test assertions. The daily evidence supplied no confirmed need for this batch, so the 20 studies use 16 exploration places and four unexpected-idea places.

## Findings

### Screening

| ID | Source | Disposition and reason |
| --- | --- | --- |
| `81d3f4201a1e` | [Gemini Decision 2](https://deepmind.google/blog/gemini-decision-2-a-frontier-decision-model) | Keep. The announced scoring interface may be relevant to evaluation. The linked vendor page and an alternate first-party link could not be verified using web tools during screening. |
| `8bb1190ce3ae` | [OpenGame](https://github.com/nexu-io/opengame) | Skip. Game creation and engine integration have no matching workflow in this review. |
| `e394ad6f6bc5` | [Codex issue 68339](https://github.com/openai/codex/issues/68339) | Studied. Startup evidence in structured agent runs. |
| `b9d8533fab5e` | [Codex issue 68342](https://github.com/openai/codex/issues/68342) | Keep. A user described a document-formatting interruption. One report establishes the user-visible symptom, with insufficient evidence to determine the cause. |
| `dbdc1ad09b17` | [Codex issue 68343](https://github.com/openai/codex/issues/68343) | Keep. A desktop interruption with no useful diagnostic resembles a previously reviewed blocker. The report lacks enough detail for a distinct study. |
| `6cba35aeb17f` | [Durable Harness](https://github.com/vercel-labs/durable-harness) | Studied. Turn checkpoints under storage failure. |
| `610f3b0dc0b7` | [fx](https://github.com/vercel-labs/fx) | Studied. Time to usable input after session resume. |
| `9ff4c068432e` | [GPU Lexer](https://github.com/vercel-labs/gpu-lexer) | Skip. GPU syntax highlighting does not address an agent workflow. |
| `9ec51f68b880` | [Marketing team template](https://github.com/vercel-labs/marketing-team-eve-template) | Skip. The marketing workflow is outside this review. |
| `04442f534164` | [OpenWiki](https://github.com/vercel-labs/openwiki) | Studied. Evidence-derived page scopes and publication validation. |
| `439d48b96237` | [Platform template](https://github.com/vercel-labs/platform-template) | Skip. Product hosting scaffold with no distinct local practice identified. |
| `510a27e2bc1f` | [Vercel Serena](https://github.com/vercel-labs/serena) | Keep. This native desktop UI project is distinct from the existing code-navigation tool named Serena. The public tree was available through the API, but the web repository view was unavailable and no relevant test was confirmed. |
| `ac805ca96a4a` | [How Coding (and Personal) Agents Use the Internet](https://news.ycombinator.com/item?id=50911383) | Keep. The HN API identifies the linked study, but its primary page was unavailable using web tools. Its collection and sampling claims remain unverified. |
| `8779e9be7df3` | [Vybelog](https://github.com/vybesystem/vybelog) | Keep. A graph of revised and retracted beliefs overlaps the KB's dated decision history. The initial source was found, with state transitions and their tests left for another study. |
| `1aba3ae1620c` | [Vercel Flags](https://vercel.com/blog/how-we-make-vercel-flags-fast) | Skip. Product feature-flag latency does not address the review's workflow. |

Fresh screening accounts for all 15 distinct IDs. Four were studied, six remain in reserve and five were excluded. Sixteen studies came from the previously screened reserve. The 139 other retained versions stay in reserve alongside the six newly retained versions.

### Studies

| ID | Category | Mechanism and source | Local conclusion | Recommendation |
| --- | --- | --- | --- | --- |
| `6cba35aeb17f` | Explore | [Durable Harness checkpoints](https://github.com/vercel-labs/durable-harness/blob/main/packages/durable-harness/src/instrumentation/checkpoints.ts) write self-contained turn snapshots. [Tests](https://github.com/vercel-labs/durable-harness/blob/main/packages/durable-harness/test/agent-runs-checkpoints.test.ts) exercise a stalled writer, a different turn, and later recovery of the newest snapshot. | Local review receipts are small and serialized. A per-turn stream is relevant to a service with independently recoverable concurrent turns. | Defer until there is a concrete concurrent recovery case. |
| `610f3b0dc0b7` | Explore | [fx resume benchmark](https://github.com/vercel-labs/fx/blob/main/benchmarks/resume_key_latency.ts) feeds a recorded session to a PTY and measures when typed input appears. A [test](https://github.com/vercel-labs/fx/blob/main/benchmarks/resume_key_latency.test.ts) checks termination when the key never appears. | The earlier terminal work concerned rendered cells. This measure answers a different question about a long session accepting input after recovery. No local latency defect was established. | Defer until a reproducible interactive resume delay. |
| `04442f534164` | Explore | [OpenWiki](https://github.com/vercel-labs/openwiki/blob/main/agent/lib/indexing/quality-targets.ts) derives scope and size targets from repository evidence. The [publish adapter](https://github.com/vercel-labs/openwiki/blob/main/agent/lib/indexing/publish.ts) rejects missing typed output and empty page sets. | Human-authored maps and the existing KB lint already cover the current workflow. Evidence-derived page scope may help a future document generator. No directly matching test was found. | Reject adopting automatic wiki publication. |
| `e394ad6f6bc5` | Explore | The [Codex CLI report](https://github.com/openai/codex/issues/68339) distinguishes process exit, stdout event stream and stderr. It observed exit 1 with no structured stdout and no retained stderr. | Several inputs changed and the effective permission profile was not observed. The case supports collecting a sanitized startup diagnostic in future investigations, with the current permissions intact. | Defer a startup diagnostic until a comparable local incident. |
| `4ff04ed3bf0b` | Explore | [Agentic Code Quality](https://addyosmani.com/blog/agentic-code-quality/) argues for judging the difficulty and coverage of enforced checks across several kinds of code quality. This is practitioner guidance. | Our existing baseline difficulty and actual checks already ask which failures the evidence can catch. A second checklist would duplicate them. | Reject additional quality rules. |
| `4841cea58727` | Explore | [Brownfield Agentic Engineering](https://addyosmani.com/blog/brownfield-agentic-engineering/) first captures hidden compatibility constraints, then starts with small mechanical migrations and checks that behavior survives. | The existing affected-flow check and supervised Git/MR process cover the boundary. The source offers a useful example when a migration needs a behavior baseline. | Reject another migration procedure. |
| `9f9369c97f57` | Explore | [Human Judgment](https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/) puts human judgment at intent and review of consequential trade-offs, while deterministic checks enforce repeatable constraints. | Role separation and the review gates already put these decisions with people. The article offers no local data showing where a gate can be removed or made stricter. | Reject changes to approval gates. |
| `7fe34790a5d5` | Explore | [Google's rubric calibration example](https://developers.googleblog.com/tuning-evaluation-metrics-to-your-agents-domain/) repeats the unchanged judge rubric, then measures both failure catches and clean passes. The example changes from 1/2 and 17/17 to 2/2 and 17/17. | A known-repeat check and clean controls would help diagnose a future model-graded rubric that misses a verified failure. The cited calibration set is small and no comparable problem is open here. | Defer rubric calibration until a confirmed scoring gap. |
| `6dc584cb66a2` | Explore | [OpenAI's asynchronous input example](https://developers.openai.com/blog/time-awareness-and-async-input-for-personal-agents) uses a reply cutoff and a delivery deadline, with a saved result to deliver when time runs out. | The existing workflow continues independent work during clarification. Separating the two deadlines would add value only on a task with explicit delivery time and optional input. | Defer using two deadlines until that workflow occurs. |
| `d8939898edc0` | Explore | [CocoIndex Code query](https://github.com/cocoindex-io/cocoindex-code/blob/main/src/cocoindex_code/query.py) implements nearest-neighbor and filtered full-scan paths. [Lifecycle tests](https://github.com/cocoindex-io/cocoindex-code/blob/main/tests/test_project_indexing.py) exercise concurrent project index preparation. | Existing exact and symbol search remain the baseline. A semantic index could help when only a behavior description is available and the symbol is unknown, with stale index and embedding configuration as costs. | Defer a search comparison until verified misses on representative local tasks. |
| `f713492268aa` | Explore | [Headroom's overlay](https://github.com/headroomlabs-ai/headroom/blob/main/headroom/cache/prefix_tracker.py) replays the forwarded compressed prefix. [Tests](https://github.com/headroomlabs-ai/headroom/blob/main/tests/test_cache_prefix_overlay.py) assert byte identity and leave non-append changes alone. | A compressor can reduce input size while hurting prefix caching. The local baseline already records cached input. No intermediary compressor is in the reviewed path. | Reject adopting the proxy. Reuse the prefix parity assertion if a compression comparison is approved later. |
| `040e36aca042` | Explore | [Context Mode](https://github.com/mksglu/context-mode/blob/main/src/core/index/shape.ts) selects query-relevant units from large output under a budget. A separate [resume handler](https://github.com/mksglu/context-mode/blob/main/src/core/tools/resume.ts) reads bounded saved journal data. See the [journal fixture](https://github.com/mksglu/context-mode/blob/main/e2e/cases/GP6-journal-resume.e2e.mjs) | Local commands already bound output and reach for exact lines. A journal or shaped digest might help an incident with long structured output where summaries repeatedly omit needed facts. | Defer a direct comparison until that failure is measured. |
| `77bda206320f` | Explore | [Planning with Files framing code](https://github.com/OthmanAdi/planning-with-files/blob/master/.codex/hooks/context_frame.py) bounds and identifies inherited context. Its [Codex isolation tests](https://github.com/OthmanAdi/planning-with-files/blob/master/tests/test_codex_session_isolation.py) exercise explicit session attachment. | The repo has session-level controls, but current KB checkpoints and continuation hooks already use the existing task note. Another planning store would add a second place to reconcile. | Reject installing the planning skill. |
| `eb6e876743b6` | Explore | [TRAIL scoring](https://github.com/patronus-ai/trail-benchmark/blob/main/benchmarking/calculate_scores.py) separates joint trace step and error category matches from location matching and category classification. The [runner](https://github.com/patronus-ai/trail-benchmark/blob/main/benchmarking/run_eval.py) prompts for error location and review criteria. | A combined match is useful when comparing fault localization. The joint denominator is the set of known pairs, so extra reported pairs need separate inspection. No separate upstream test suite was found. | Defer a trace evaluator until reviewing misses at scale becomes an observed problem. |
| `238bcf0b8259` | Explore | [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai/blob/main/examples/scorer.py) defines task and scorer separately. [Score events](https://github.com/UKGovernmentBEIS/inspect_ai/blob/main/src/inspect_ai/log/_score.py) provide auditable edits and have [tests](https://github.com/UKGovernmentBEIS/inspect_ai/blob/main/tests/log/test_score_edit_events.py). | The task/scorer separation already fits the local controlled comparison. An evaluation framework would be useful only when several approved suites need shared logging and rescoring. | Reject adding the framework now. |
| `b9c0926f7b65` | Explore | [Anthropic Managed Agents](https://www.anthropic.com/research/managed-agents) separates an append-only session, a tool-routing loop and execution sandbox. Its managed service can swap the components independently. | A local task log and command environment already have different lifetimes. Running a managed sandbox would add a new service and permission boundary without a validated need. | Reject moving the workflow to Managed Agents. |
| `36f18acd7afd` | Surprise | The [false Lean reports study](https://arxiv.org/abs/2612.02471) varies the report while the proof stays fixed and measures first decisions separately from final proofs. In one batch false errors reduced correct keeps from 40/42 to 2/41. | An inconsistent status field can mislead before recovery. Current records already separate first and final outcomes. Fourteen proof pairs make the result unsuitable for estimating general agent failure rates. | Reject a new general metric. Reuse the paired design if a verified status mismatch occurs. |
| `ecd886b36726` | Surprise | [R3Trace](https://arxiv.org/abs/2612.18709) assigns evidence attribution per document and exposes intermediate evidence. The paper reports better answer and evidence scores on its news QA benchmark. | The current KB review already cites source sections. Per-document attribution could help a large synthesis with competing sources. The public result provides no accuracy estimate for local operational records. | Defer a comparison until attribution repeatedly fails on a multi-document task. |
| `f2d1f0d9644c` | Surprise | [PDD Kit](https://www.microsoft.com/en-us/research/blog/formally-verifying-agent-written-full-stack-web-apps-with-pdd-kit/) turns selected intentions into formal properties and uses tests where the proof does not reach. | A bounded invariant can be useful for scheduling or permission decisions. The current review calendar has regression tests, and no open invariant with inadequate coverage was identified. | Reject framework adoption. Retain the idea for a verified state invariant. |
| `6a936dba0695` | Surprise | [Deja Vu](https://github.com/vshulcz/deja-vu/blob/main/cmd/deja/mcp_context_search.go) exposes bounded local memory results as untrusted context. [Tests](https://github.com/vshulcz/deja-vu/blob/main/cmd/deja/index_allow_partial_test.go) require a warning even when partial success is accepted. | Opting into partial results with explicit diagnostics is useful. Importing broad session transcripts into a new store would expand retained data beyond the existing KB notes. | Reject installation and broad transcript indexing. |

## Recommendations

- deferred `6cba35aeb17f` Per-turn checkpoint streams. Revisit after a concurrent session recovery problem.
- deferred `610f3b0dc0b7` Resume to interactive input. Revisit after a repeatable local resume delay.
- rejected `04442f534164` Publish generated wikis. Existing reviewed maps and lint cover the current workflow.
- deferred `e394ad6f6bc5` Capture a sanitized startup diagnostic. Revisit after a comparable local failure with missing structured output.
- rejected `4ff04ed3bf0b` Add a quality checklist. Existing evidence and baseline difficulty reviews cover the mechanism.
- rejected `4841cea58727` Add a migration procedure. Existing affected-flow checks and supervised review cover the mechanism.
- rejected `9f9369c97f57` Change approval gates. The reviewed source gives no evidence that a local gate should change.
- deferred `7fe34790a5d5` Calibrate a model-graded rubric. Revisit after diagnosing a verified scoring gap.
- deferred `6dc584cb66a2` Use separate reply and delivery deadlines. Revisit for an explicitly timed task with optional input.
- deferred `d8939898edc0` Compare semantic code retrieval. Revisit after representative verified symbol search misses.
- rejected `f713492268aa` Install a compression proxy. Use its prefix parity idea only in a relevant approved comparison.
- deferred `040e36aca042` Query large tool output through a local index. Revisit after missed evidence in repeated runs with the existing bounded commands.
- rejected `77bda206320f` Install a second planning store. Existing task notes carry the required checkpoint.
- deferred `eb6e876743b6` Score fault location and category. Revisit once manual localization review has a measured bottleneck.
- rejected `238bcf0b8259` Install Inspect AI. Existing controlled comparisons cover the current cases.
- rejected `b9c0926f7b65` Move execution to Managed Agents. There is no verified managed execution need.
- rejected `36f18acd7afd` Add a general first-response metric. The current metric already separates first and final outcomes.
- deferred `ecd886b36726` Compare per-document attribution. Revisit after repeated attribution errors on evidence-heavy synthesis.
- rejected `f2d1f0d9644c` Install PDD Kit. No untested critical invariant was identified for the current tasks.
- rejected `6a936dba0695` Index session transcripts with Deja Vu. The added retention serves no established need.

## Changes

This report and its linked decision task are stored in the KB. The practice monitor keeps the screening, the report receipt and pending recommendations. The existing discovery map already describes this workflow.

## Limits

This is a source review. No upstream code or tests were run. Repository tests support the behavior of the assertions read and provide no local performance measurements. Source links to branch files may move. Upstream claims about benchmarks and product behavior are attributed to the respective sources. Inaccessible source findings are recorded in the screening table. All recommendations await the user's decision in the dated Knowledge base TODO. The early report has no effect on the scheduled review intervals.

## Task metrics: agents-practice-review-2026-12-16-3

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-practice-review-2026-12-16-3",
  "created": "2026-12-16T01:22:26.387425+03:00",
  "first_result": "pass",
  "final_result": "pass",
  "state": "closed",
  "kind": "unknown",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "personal/knowledge/log/2026-12-16-agents-practice-review-weekly-early-3.md#findings",
  "updated": "2026-12-16T01:23:02.494152+03:00",
  "operations": {
    "early-practice-review": "2026-12-16T01:23:02.494110+03:00"
  }
}
```
