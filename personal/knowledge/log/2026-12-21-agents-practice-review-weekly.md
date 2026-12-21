---
system: agents
status: verified
checked: 2026-12-21
tags: [agents, adk]
---
# Weekly practice review and Google ADK course

practice-review weekly 2026-12-21

## Task

Review the [Google ADK workshop](https://codelabs.developers.google.com/adkcourse/instructions?hl=ru) and complete the scheduled practice review. The [December 19 question](2026-12-19-agents-daily-metrics-review.md#actions) concerns proof of completion after the [shortlist omission](2026-12-18-agents-practice-review-weekly-early-2.md#context).

## Context

The [December 20 implementation](2026-12-20-agents-evaluation-checks.md#findings) supersedes the earlier pending discussion. The [local check](../../../general/scripts/agent_preflight.py) replays valid, missing and failed calls through the supplied evaluator. A changed scorer that accepts the missing call fails preflight. The [daily analysis](2026-12-21-agents-daily-metrics-review.md) supplies no new recurring failure. Previous evidence includes the [browser study](2026-12-18-agents-practice-review-weekly-early-1.md) and [focus fallback](2026-12-20-agents-practice-review-weekly-early-1.md).

## Findings

### Google ADK

The [README](https://github.com/cuppibla/adk_tutorial/blob/c57a9f3a06a085873a2bf3835f65029ab73c9224/README.md) describes travel planning. The seven lessons also cover control flow, state and tool access. The [dependency file](https://github.com/cuppibla/adk_tutorial/blob/c57a9f3a06a085873a2bf3835f65029ab73c9224/requirements.txt) selects ADK 1.15.1 on Python 3.9 and higher. The example uses a floating Gemini model name.

- [Search](https://github.com/cuppibla/adk_tutorial/blob/c57a9f3a06a085873a2bf3835f65029ab73c9224/a_single_agent/day_trip.py) supplies current suggestions with a generic fallback. [Sequential](https://github.com/cuppibla/adk_tutorial/blob/c57a9f3a06a085873a2bf3835f65029ab73c9224/b1_sequential_agent/agents.py) passes a destination by key. [Parallel](https://github.com/cuppibla/adk_tutorial/blob/c57a9f3a06a085873a2bf3835f65029ab73c9224/b2_parallel_agent/agents.py) uses distinct keys before synthesis. The manual variant trusts bold text.
- The [loop](https://github.com/cuppibla/adk_tutorial/blob/c57a9f3a06a085873a2bf3835f65029ab73c9224/b3_loop_agent/agents.py) asks a critic to judge a 45-minute constraint. A refiner can overwrite the plan with the success phrase. Another model must call the exit tool. The [test](https://github.com/google/adk-python/blob/v1.15.1/tests/unittests/agents/test_loop_agent.py#L132) simulates escalation, without validating travel time. The third refinement can leave the loop without another critique.
- [Routing](https://github.com/cuppibla/adk_tutorial/blob/c57a9f3a06a085873a2bf3835f65029ab73c9224/d_routing_agent/agents.py#L101) prioritizes budget over iteration and diversity. The prompt names `budget_planner_agent` but the [registration](https://github.com/cuppibla/adk_tutorial/blob/c57a9f3a06a085873a2bf3835f65029ab73c9224/c_custom_agent/agents.py#L151) uses `BudgetAwarePlannerAgent`. [Exact lookup](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/agents/base_agent.py#L388) would fail on the former. The model may still use the real name. The price parser falls back to $25 on malformed text and the restaurant costs a fixed $35.
- The [architect](https://github.com/cuppibla/adk_tutorial/blob/c57a9f3a06a085873a2bf3835f65029ab73c9224/e_agent_as_tool/agents.py) calls a scout and validator while retaining the final answer. The [mock test](https://github.com/google/adk-python/blob/v1.15.1/tests/unittests/tools/test_agent_tool.py#L147) checks a callback changing parent state. For local delegation retain explicit evidence review and the existing permission boundary.
- The [CLI](https://github.com/cuppibla/adk_tutorial/blob/c57a9f3a06a085873a2bf3835f65029ab73c9224/f_agent_with_memory/main.py#L13) reopens the same SQLite session. [Recall and save](https://github.com/cuppibla/adk_tutorial/blob/c57a9f3a06a085873a2bf3835f65029ab73c9224/f_agent_with_memory/agents.py#L68) depend on model instructions. The unprefixed key stays local to the session. The [two-session test](https://github.com/google/adk-python/blob/v1.15.1/tests/unittests/sessions/test_session_service.py#L220) distinguishes user, application and temporary values. Model inference still uses Gemini. The [confirmation test](https://github.com/google/adk-python/blob/v1.15.1/tests/unittests/tools/test_function_tool.py#L352) simulates requests, refusal and consent for an explicitly configured tool.
- The [Toolbox client](https://github.com/cuppibla/adk_tutorial/blob/c57a9f3a06a085873a2bf3835f65029ab73c9224/g_agents_mcp/trip_agent.py#L12) loads one named set. Its [runner](https://github.com/cuppibla/adk_tutorial/blob/c57a9f3a06a085873a2bf3835f65029ab73c9224/g_agents_mcp/main.py#L18) uses transient sessions. Three SELECT statements limit exposed operations. Database privileges and negotiated transport remain unverified.
- The [trajectory tests](https://github.com/google/adk-python/blob/v1.15.1/tests/unittests/evaluation/test_trajectory_evaluator.py#L154) include ignoring expected output and accepting two empty lists. The [event converter tests](https://github.com/google/adk-python/blob/v1.15.1/tests/unittests/evaluation/test_evaluation_generator.py#L146) cover multiple authors. Preserve separate checks for a successful result, the expected artifact and the latest run. A legitimate no-tool answer must remain possible.

### Screening

Five scan runs from December 17 through 21. The Google source failed December 18. The arXiv retry recovered. Of 29 distinct fresh versions, eight were studied, three retained and 18 skipped. Of 44 retained versions, 19 were studied. The remaining 25 stay in reserve. The 23 external studies examine separate workflow, persistence and evaluation mechanisms from the requested workshop and its SDK. Counts by category are 20 needs, 19 developments and 11 surprises. Unused needs slots went to the other categories.

- `eb77e3b13455` [Source](https://github.com/deepseek-ai/3fs) skip unrelated platform, media or compute infrastructure.
- `8ef202eee0e2` [Source](https://github.com/deepseek-ai/deepjit) skip unrelated platform, media or compute infrastructure.
- `9b8a377c39d2` [Source](https://github.com/doorlessai/explainer-video) skip unrelated platform, media or compute infrastructure.
- `454552e1cb1e` [Source](https://github.com/misakago/langcore-live2d-studio) skip unrelated platform, media or compute infrastructure.
- `2d8fcda582e6` [Source](https://github.com/nexu-io/opengame) skip unrelated platform, media or compute infrastructure.
- `48ca4309911f` [Source](https://github.com/nexu-io/opentv) skip unrelated platform, media or compute infrastructure.
- `f213589244f0` [Source](https://github.com/openai/codex/issues/69677) skip unspecified complaint.
- `c90363a6ca22` [Source](https://github.com/openai/codex/issues/69678) skip unrelated product quota.
- `713e0ab49ef1` [Source](https://github.com/openai/codex/issues/69679) skip unrelated platform, media or compute infrastructure.
- `dd93e8bc0133` [Source](https://github.com/openai/codex/issues/69681) studied below.
- `4694bcff06ef` [Source](https://github.com/openai/codex/issues/69682) skip Apple Terminal selection issue.
- `6e809e104161` [Source](https://github.com/openai/codex/issues/69683) skip unrelated platform, media or compute infrastructure.
- `adee8b1d6d42` [Source](https://github.com/openai/codex/issues/69684) skip Android app runtime issue.
- `3f122d2582a3` [Source](https://github.com/openai/codex/issues/69686) skip unrelated platform, media or compute infrastructure.
- `2641d23d0ccf` [Source](https://github.com/tielixir/blender-anything) skip unrelated platform, media or compute infrastructure.
- `87fc96421e4a` [Source](https://github.com/vercel-labs/agent-browser) studied below.
- `2a426bfd50b5` [Source](https://github.com/vercel-labs/agent-desktop) studied below.
- `c5e89754a41d` [Source](https://github.com/vercel-labs/ui) studied below.
- `f30ab822e294` [Source](https://github.com/vercel-labs/vgpu) skip unrelated platform, media or compute infrastructure.
- `f824ef853d9b` [Source](https://github.com/vercel-labs/zerolang) retain for compiler workflow evidence.
- `0fb34e63c8d8` [Source](https://news.ycombinator.com/item?id=50971829) studied below.
- `238c16312562` [Source](https://news.ycombinator.com/item?id=50973935) studied below.
- `54df08a0da16` [Source](https://news.ycombinator.com/item?id=50976261) retain because article body was truncated.
- `257ec4d58175` [Source](https://news.ycombinator.com/item?id=50976660) studied below.
- `a64013457360` [Source](https://news.ycombinator.com/item?id=50977093) studied below.
- `896b494ed02b` [Source](https://news.ycombinator.com/item?id=50978303) retain because landing page lacks execution details.
- `ef556094c969` [Source](https://news.ycombinator.com/item?id=50981091) skip offensive vulnerability discovery.
- `35be841da54e` [Source](https://vercel.com/changelog/kling-4-5-preview-now-available-on-ai-gateway) skip unrelated platform, media or compute infrastructure.
- `5e0fa0a4582b` [Source](https://vercel.com/changelog/muse-glimmer-1-5-now-available-on-ai-gateway) skip unrelated platform, media or compute infrastructure.

### Studies

| ID | Category | Mechanism and source | Local assessment |
|---|---|---|---|
| `dd93e8bc0133` | surprise | [Workspace pinning](https://github.com/openai/codex/issues/69681). A request would bind each scheduled run to its original quota. | rejected. No shipped feature demonstrated. Keep the measured allowance selector. |
| `87fc96421e4a` | explore | [Browser references](https://github.com/vercel-labs/agent-browser). A page snapshot yields element IDs for actions and a new observation. | rejected. The December 18 study already covers this loop. No new browser failure. |
| `2a426bfd50b5` | explore | [Desktop targeting](https://github.com/vercel-labs/agent-desktop). The CLI documents blocking input when the recipient is uncertain. | deferred. Revisit if a desktop task requires reliable window targeting. |
| `c5e89754a41d` | surprise | [Focus recovery](https://github.com/vercel-labs/ui). The example passes an input fallback when the active control disappears. | rejected. Already reviewed December 20. No local UI component needs it. |
| `0fb34e63c8d8` | surprise | [Leftspin](https://github.com/odtboun/app-harness). Hosted tool calls can wait for client results and use an idempotency key. | deferred. Revisit for a retryable mobile job. A key alone cannot prove an external write succeeded. |
| `238c16312562` | explore | [Xibe](https://github.com/xibe-ai/xibe). The terminal offers selectable permission profiles and OS sandboxing. | rejected. The Sol socket failure involved the outer sandbox. A new client would not establish access. |
| `257ec4d58175` | explore | [Template smoke test](https://wedgworth.dev/how-we-build-software-with-coding-agents/). A disposable generated app must build and exercise health and a background job. | deferred. Revisit when a maintained local scaffold has a runnable consumer. |
| `a64013457360` | surprise | [Supreme Lead](https://github.com/Techcatchers/Supreme-Lead). A starter project runs build and checks after customization. | rejected. A full application template adds services unrelated to the KB scripts. |
| `2f1568f74a0c` | explore | [Managed A2A](https://developers.googleblog.com/beyond-the-chat-window-calling-gemini-enterprise-agents-with-a2a). The client splits immediate messages from tasks with IDs and status. | deferred. Revisit only for a managed remote agent. The existing worker is local to the client. |
| `411eaf6d403f` | explore | [Promotion checks](https://developers.googleblog.com/self-evolving-ai-in-practice-six-emerging-enterprise-patterns). The article combines unseen holdouts and repeated runs before promotion. | rejected. Existing baseline and transfer controls already cover the applicable idea. |
| `1834578b2c4d` | explore | [Recursive delegation](https://brtkwr.com/posts/2026-12-11-the-orchestrator-pattern-i-use-for-coding-agents/). A coordinator assigns branches and tracks merge dependencies in a hierarchy. | rejected. Conflicts with the one-executor limit and the observed overhead for short jobs. |
| `2dd0922528eb` | need | [Import boundary](https://rex.mindmeld360.com/blog/stop-writing-rules-for-coding-agents). A restricted import rule directs publishers through an outbox worker. | rejected. There is no matching publisher path here. Receipt checks already guard the observed failure. |
| `8704b012a083` | need | [Stop hook](https://oldmanrahul.com/2026/12/18/who-decides-your-agent-is-done/). A failed test returns an exit code and diagnostic tail to keep the agent working. | rejected. Unconditional reruns would also run on research requests. The current checks are task specific. |
| `2ed0b4894de1` | explore | [SpannerCG](https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner). Indexed caller paths narrow the source slice supplied to a model. | rejected. A hosted graph adds maintenance without evidence of a local lookup failure. |
| `83f08c33ea5b` | surprise | [Package lookup](https://github.com/lucas-gonzales-dev/pkgpls). A failed command triggers release-specific package and origin lookup before a retry. | deferred. Revisit for repeated missing packages. The observed socket error has a different cause. |
| `49edc154eea7` | surprise | [Guise](https://guise.nightmode.dev/). Directory bindings choose CLI profiles and status reports the active account. | rejected. No demonstrated account mix-up warrants automatic profile switching. |
| `2a06b6f97641` | explore | [Context tiers](https://skills.sh/davila7/claude-code-templates/context-window-management). The skill prioritizes important material when summarizing long contexts. | rejected. No measurable trigger or local loss case supports another instruction. |
| `9f8916d8afb4` | need | [Google CLI grades](https://skills.sh/google/agents-cli/google-agents-cli-eval). The CLI guide separates ungated runs from passing thresholds and maps results by case index. | rejected. Current replay uses named outcomes. A new grading CLI would duplicate that check. |
| `9191046f6b03` | need | [Outcome rubric](https://skills.sh/neolabhq/context-engineering-kit/agent-evaluation). Multiple valid tool paths can satisfy one scoring rubric. | rejected. The existing checks already focus on required actions. Skip a second rubric. |
| `ff4f5f317c24` | explore | [Outfitter handoff](https://skills.sh/outfitter-dev/agents/context-management). Before compaction the agent saves task outcomes and remaining steps. | rejected. Existing task notes and resumption hooks already preserve these fields. |
| `50238b30ce90` | explore | [Amplihack](https://skills.sh/rysweet/amplihack/context-management). A usage threshold prompts a snapshot for selective restoration. | rejected. The client already has a compaction hook. Fixed thresholds have no measured advantage here. |
| `2ea59110af4b` | need | [Verifier controls](https://skills.sh/sickn33/agentic-awesome-skills/agent-evaluation). Known pass, fail and verifier error fixtures precede a comparison. | rejected. December 20 replay already distinguishes valid, missing and failed calls. Verifier outages remain a separate condition. |
| `991f9b500e87` | explore | [Context archive](https://skills.sh/sickn33/agentic-awesome-skills/context-management-context-save). The design separates source evidence from inference and records retention limits. | rejected. The KB already does this. The design supplies no working storage adapter. |
| `13edbe0b33f6` | need | [Preset outputs](https://skills.sh/thinkingaiagenticengine/ae-cli/ae-evaluation). A platform workflow grades saved outputs separately from running an agent. | rejected. Local replay covers saved cases without sending traces to a service. |
| `38eede19cc4d` | surprise | [CLI skill loader](https://skills.sh/vercel-labs/agent-browser/agent-browser). The small skill delegates command details to the installed CLI. | rejected. A CLI dependency would obstruct offline access to our instructions. |
| `996afa91f125` | surprise | [Headless policy](https://skills.sh/vercel-labs/agent-desktop/agent-desktop). The skill stops on a denied operation and requires separate consent for a visible desktop. | rejected. Existing GUI approval applies. No desktop automation requested. |
| `da2c61085a77` | surprise | [Linux readback](https://skills.sh/vercel-labs/agent-desktop/agent-desktop-linux). The skill checks a field after writing and refreshes stale accessibility references. | deferred. Revisit when Linux GUI verification is needed. A successful command alone can miss unchanged content. |
| `external-1` | need | [Tool trajectory](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/evaluation/trajectory_evaluator.py#L121). Counts, names, order and arguments determine equality. Two empty lists match. | rejected. This cannot validate a failed result. Keep the three recorded outcomes. |
| `external-2` | need | [Call pairing](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/evaluation/eval_case.py#L206). The result lookup uses call ID and returns None for a missing response. | deferred. Revisit if local traces interleave same-name calls. A missing reply differs from an absent call. |
| `external-3` | need | [Event grouping](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/evaluation/evaluation_generator.py#L255). Within an invocation the last final content wins and intermediate events are kept separately. | rejected. Final text can omit earlier failures. Keep the original receipts. |
| `external-4` | need | [Request correlation](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/evaluation/request_intercepter_plugin.py#L59). A UUID in response metadata links back to a cached model request. | rejected. Full request retention costs privacy. Existing comparisons use input digests. |
| `external-5` | need | [Text overlap](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/evaluation/final_response_match_v1.py#L107). ROUGE-1 compares words against a reference. | rejected. Similar text can report the wrong test count. Keep numeric checks. |
| `external-6` | need | [Judge aggregation](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/evaluation/final_response_match_v2.py#L196). Valid verdict samples decide the label and an all-invalid set preserves a failed sample. | rejected. Model votes add cost to deterministic receipt checks. |
| `external-7` | need | [Rubric breakdown](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/evaluation/rubric_based_final_response_quality_v1.py#L392). The parser keeps individual scores alongside the aggregate. | deferred. Revisit for free-form quality comparisons with independently scored criteria. |
| `external-8` | need | [Separate scoring](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/evaluation/local_eval_service.py#L92). Case selection and inference precede evaluation of the resulting data. | rejected. Local replay already separates recorded outputs from scoring. |
| `external-9` | need | [Result history](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/evaluation/local_eval_set_results_manager.py#L42). An application directory stores named JSON results for later lookup. | rejected. Saved history alone cannot verify the latest attempt. Keep the successor check. |
| `external-10` | need | [Metric registry](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/evaluation/metric_evaluator_registry.py#L40). Requesting an unknown metric raises a lookup error. | rejected. A registry adds complexity for three fixed expected outcomes. |
| `external-11` | need | [Call confirmation](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/tools/function_tool.py#L128). A boolean or predicate can request approval before invoking the function. Rejection returns an error. | rejected. Keep client authorization. The course never switches this on for preference writes. |
| `external-12` | need | [Loop termination](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/agents/loop_agent.py#L73). A child escalation or the iteration ceiling stops work. | rejected. Neither condition proves success. Keep separate acceptance checks. |
| `external-13` | need | [Transfer resolution](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/flows/llm_flows/base_llm_flow.py#L656). An unknown agent name raises an error during lookup. | rejected. The tutorial has a mismatched budget name. Local routing uses the explicit executor identifier. |
| `external-14` | need | [Named outputs](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/agents/llm_agent.py#L501). Only matching final author output is eligible for the configured state key. | rejected. A named result alone cannot authenticate a test run. |
| `external-15` | explore | [Nested state](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/tools/agent_tool.py#L138). An in-memory runner copies state and forwards child changes to the parent. | rejected. Keep the existing evidence handoff. No need for writable shared state. |
| `external-16` | explore | [Ordered stages](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/agents/sequential_agent.py#L55). Each child runs in order. The tutorial passes a destination through state. | rejected. Existing scripts can pass a typed value without another model. |
| `external-17` | explore | [Branch events](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/agents/parallel_agent.py#L144). Separate branches feed a queue before synthesis. | rejected. This adds workers outside the current execution policy. |
| `external-18` | explore | [State scope](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/sessions/database_session_service.py#L663). User and application prefixes select shared values. Ordinary keys stay in the session. | rejected. A resumed session cannot replace scoped knowledge. |
| `external-19` | explore | [Memory search](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/memory/in_memory_memory_service.py#L59). Explicit session ingestion indexes text by user and app for word lookup. | rejected. The course does not invoke this service. Existing KB search survives a restart. |
| `external-20` | explore | [Call ceiling](https://github.com/google/adk-python/blob/v1.15.1/src/google/adk/agents/run_config.py#L103). A configurable count limits model calls. Nonpositive values disable the limit. | rejected. A call count cannot substitute for measured weekly allowance. |
| `external-21` | surprise | [Manual routing](https://github.com/cuppibla/adk_tutorial/blob/c57a9f3a06a085873a2bf3835f65029ab73c9224/b4_manual_sequential_flow/main.py#L73). A regex extracts bold text for a second session and skips on a missing match. | rejected. Avoid Markdown as a transport format for verified results. |
| `external-22` | surprise | [Estimated costs](https://github.com/cuppibla/adk_tutorial/blob/c57a9f3a06a085873a2bf3835f65029ab73c9224/c_custom_agent/agents.py#L99). Python filters items against a budget using parsed prices and fallback amounts. | rejected. Invented defaults would invalidate an evidence check. |
| `external-23` | explore | [Query catalog](https://github.com/cuppibla/adk_tutorial/blob/c57a9f3a06a085873a2bf3835f65029ab73c9224/mcp_tool_box/trip_tools.yaml#L10). A toolset exposes three parameterized destination queries. | deferred. Revisit for a repeated fixed database lookup. The course supplies no database permission proof. |

## Actions

Compared the source with the existing local replay and routing rules. Keep the current checks. No change or pilot is proposed. Record the review with `practice_monitor.py complete weekly`. The [weekly task](../../../TODO.md#knowledge-base) owns decisions.

## Limits

Source inspection only. No external code or tests ran. The tutorial tree contains no automated tests. SDK fixtures cannot establish Gemini behavior. Product pages, issue requests and skill instructions describe intended behavior only. Some catalog previews timed out. The corresponding skill sources were read from their repositories. No local integration or speed claim was tested.

## Recommendations

- rejected `dd93e8bc0133` Workspace pinning. No shipped feature demonstrated. Keep the measured allowance selector.
- rejected `87fc96421e4a` Browser references. The December 18 study already covers this loop. No new browser failure.
- deferred `2a426bfd50b5` Desktop targeting. Revisit if a desktop task requires reliable window targeting.
- rejected `c5e89754a41d` Focus recovery. Already reviewed December 20. No local UI component needs it.
- deferred `0fb34e63c8d8` Leftspin. Revisit for a retryable mobile job. A key alone cannot prove an external write succeeded.
- rejected `238c16312562` Xibe. The Sol socket failure involved the outer sandbox. A new client would not establish access.
- deferred `257ec4d58175` Template smoke test. Revisit when a maintained local scaffold has a runnable consumer.
- rejected `a64013457360` Supreme Lead. A full application template adds services unrelated to the KB scripts.
- deferred `2f1568f74a0c` Managed A2A. Revisit only for a managed remote agent. The existing worker is local to the client.
- rejected `411eaf6d403f` Promotion checks. Existing baseline and transfer controls already cover the applicable idea.
- rejected `1834578b2c4d` Recursive delegation. Conflicts with the one-executor limit and the observed overhead for short jobs.
- rejected `2dd0922528eb` Import boundary. There is no matching publisher path here. Receipt checks already guard the observed failure.
- rejected `8704b012a083` Stop hook. Unconditional reruns would also run on research requests. The current checks are task specific.
- rejected `2ed0b4894de1` SpannerCG. A hosted graph adds maintenance without evidence of a local lookup failure.
- deferred `83f08c33ea5b` Package lookup. Revisit for repeated missing packages. The observed socket error has a different cause.
- rejected `49edc154eea7` Guise. No demonstrated account mix-up warrants automatic profile switching.
- rejected `2a06b6f97641` Context tiers. No measurable trigger or local loss case supports another instruction.
- rejected `9f8916d8afb4` Google CLI grades. Current replay uses named outcomes. A new grading CLI would duplicate that check.
- rejected `9191046f6b03` Outcome rubric. The existing checks already focus on required actions. Skip a second rubric.
- rejected `ff4f5f317c24` Outfitter handoff. Existing task notes and resumption hooks already preserve these fields.
- rejected `50238b30ce90` Amplihack. The client already has a compaction hook. Fixed thresholds have no measured advantage here.
- rejected `2ea59110af4b` Verifier controls. December 20 replay already distinguishes valid, missing and failed calls. Verifier outages remain a separate condition.
- rejected `991f9b500e87` Context archive. The KB already does this. The design supplies no working storage adapter.
- rejected `13edbe0b33f6` Preset outputs. Local replay covers saved cases without sending traces to a service.
- rejected `38eede19cc4d` CLI skill loader. A CLI dependency would obstruct offline access to our instructions.
- rejected `996afa91f125` Headless policy. Existing GUI approval applies. No desktop automation requested.
- deferred `da2c61085a77` Linux readback. Revisit when Linux GUI verification is needed. A successful command alone can miss unchanged content.
- rejected `external-1` Tool trajectory. This cannot validate a failed result. Keep the three recorded outcomes.
- deferred `external-2` Call pairing. Revisit if local traces interleave same-name calls. A missing reply differs from an absent call.
- rejected `external-3` Event grouping. Final text can omit earlier failures. Keep the original receipts.
- rejected `external-4` Request correlation. Full request retention costs privacy. Existing comparisons use input digests.
- rejected `external-5` Text overlap. Similar text can report the wrong test count. Keep numeric checks.
- rejected `external-6` Judge aggregation. Model votes add cost to deterministic receipt checks.
- deferred `external-7` Rubric breakdown. Revisit for free-form quality comparisons with independently scored criteria.
- rejected `external-8` Separate scoring. Local replay already separates recorded outputs from scoring.
- rejected `external-9` Result history. Saved history alone cannot verify the latest attempt. Keep the successor check.
- rejected `external-10` Metric registry. A registry adds complexity for three fixed expected outcomes.
- rejected `external-11` Call confirmation. Keep client authorization. The course never switches this on for preference writes.
- rejected `external-12` Loop termination. Neither condition proves success. Keep separate acceptance checks.
- rejected `external-13` Transfer resolution. The tutorial has a mismatched budget name. Local routing uses the explicit executor identifier.
- rejected `external-14` Named outputs. A named result alone cannot authenticate a test run.
- rejected `external-15` Nested state. Keep the existing evidence handoff. No need for writable shared state.
- rejected `external-16` Ordered stages. Existing scripts can pass a typed value without another model.
- rejected `external-17` Branch events. This adds workers outside the current execution policy.
- rejected `external-18` State scope. A resumed session cannot replace scoped knowledge.
- rejected `external-19` Memory search. The course does not invoke this service. Existing KB search survives a restart.
- rejected `external-20` Call ceiling. A call count cannot substitute for measured weekly allowance.
- rejected `external-21` Manual routing. Avoid Markdown as a transport format for verified results.
- rejected `external-22` Estimated costs. Invented defaults would invalidate an evidence check.
- deferred `external-23` Query catalog. Revisit for a repeated fixed database lookup. The course supplies no database permission proof.

## Task metrics: agents-practice-review-2026-12-21

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "agents-practice-review-2026-12-21",
  "created": "2026-12-21T00:34:05.932751+03:00",
  "first_result": "unknown",
  "final_result": "pass",
  "state": "closed",
  "kind": "research",
  "model": "unknown",
  "session_id": "unknown",
  "corrections": null,
  "unnecessary_actions": null,
  "critical_events": null,
  "tokens": null,
  "active_seconds": null,
  "evidence": "Seven workshop lessons, SDK fixtures, 29 fresh versions, 50 studies",
  "updated": "2026-12-21T00:36:26.453498+03:00",
  "operations": {
    "research-agent-practices": "2026-12-21T00:36:26.453446+03:00",
    "weekly-practice-review": "2026-12-21T00:36:26.453485+03:00"
  }
}
```
