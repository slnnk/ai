---
system: agents
status: verified
checked: 2026-12-29
tags: []
---
# Additional practice review, December 29, second round

practice-review weekly 2026-12-29-2

## Task

Second additional review on December 29. Revisit the remaining inventory without moving scheduled dates.

## Context

The [regular review](2026-12-29-agents-practice-review-weekly.md) covered the daily reports. The [first additional review](2026-12-29-agents-practice-review-weekly-early-1.md) selected 50 retained entries. Its [C03 experiment](2026-12-29-agents-overeager-c03.md#findings) reached the baseline ceiling and needed no new rule. A separate parsing interruption in that experiment is relevant to this round. No new daily interval is pending.

## Actions

Checked `practice_monitor.py status`, `brief weekly` and both `practice_discovery.py queue` filters. Zero unscreened versions, zero new keep or skip decisions. Reconciled all 65 retained IDs. Selected 50 repository entries in the 20, 20, 10 allocation. The other 15 remain pending, comprising four directories or platform entries, one unsubstantiated client issue, seven community links and three skill listings. Their evidence or fit was weaker than the selected source-level examples. No radar promotion. Read public documentation alongside source, tests or examples. Never ran external code.

## Findings

Two conditional deferrals and 48 rejections. No installation, pilot or change to instructions is recommended today. Numbered links identify the inspected files within each source.

| ID | Category | Mechanism and source | Local assessment | Recommendation |
|---|---|---|---|---|
| 1a9be7a90959 | need | [Agnes](https://github.com/agnesai-labs/agnes-harness) [1](https://github.com/agnesai-labs/agnes-harness/blob/HEAD/packages/base/extensions/approval-policy/test/auto-review.test.ts) [2](https://github.com/agnesai-labs/agnes-harness/blob/HEAD/packages/cli/test/approvals.test.ts) [3](https://github.com/agnesai-labs/agnes-harness/blob/HEAD/packages/core/src/child/approval.ts) — The child retains approval consumption. Policy tests escalate malformed and timed-out reviews | Existing approvals already stop on an unresolved decision | rejected |
| 53f2a1cf7470 | need | [AI-Driven Dev](https://github.com/ai-driven-dev/framework) [1](https://github.com/ai-driven-dev/framework/blob/HEAD/plugins/aidd-vcs/skills/06-answer-comments/SKILL.md) [2](https://github.com/ai-driven-dev/framework/blob/HEAD/scripts/__tests__/review-comments.test.js) [3](https://github.com/ai-driven-dev/framework/blob/HEAD/scripts/__tests__/review-conversation-report.test.js) — Tests retain closed threads as history and reclassify replies with new IDs after a decision | No repeated use of a superseded review answer in the evidence | rejected |
| 31f222769064 | need | [RunVerge](https://github.com/artandrew/runverge) [1](https://github.com/artandrew/runverge/blob/HEAD/internal/domain/task_review_assignment.go) [2](https://github.com/artandrew/runverge/blob/HEAD/internal/storage/material_review.go) [3](https://github.com/artandrew/runverge/blob/HEAD/web/tests/review.test.mjs) — Tie reviewer assignment to a saved candidate and expected task version | Reapproval for changed diffs already covers our publication boundary | rejected |
| a2d55c92963e | need | [Ailoy](https://github.com/brekkylab/ailoy) [1](https://github.com/brekkylab/ailoy/blob/HEAD/bindings/python/src/tool.rs) [2](https://github.com/brekkylab/ailoy/blob/HEAD/src/message/tool_result.rs) — Streaming types distinguish UI-only updates from one terminal result | At monthly review revisit if a maintained evaluator consumes mixed events or another warning interrupts parsing | deferred |
| 250063910777 | need | [Cocomem](https://github.com/cocoindex-io/cocomem) [1](https://github.com/cocoindex-io/cocomem/blob/HEAD/src/cocomem/redact.py) [2](https://github.com/cocoindex-io/cocomem/blob/HEAD/tests/test_adapters.py) — Filter known secret patterns on full text before applying length caps | Indexing full session content exceeds the evidence needed for our scoped notes | rejected |
| 456b68b6a2a4 | need | [OmO](https://github.com/code-yeongyu/oh-my-openagent) [1](https://github.com/code-yeongyu/oh-my-openagent/blob/HEAD/packages/omo-codex/plugin/components/ulw-execute-continuation/src/codex-hook.ts) [2](https://github.com/code-yeongyu/oh-my-openagent/blob/HEAD/packages/omo-codex/plugin/components/ulw-execute-continuation/test/codex-hook.test.ts) — The stop hook examines an external-blocker marker and its explanation before demanding continuation | A structured phrase cannot decide whether human approval is outstanding | rejected |
| 043caef54e64 | need | [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) [1](https://github.com/deepseek-ai/deepseek-harness/blob/HEAD/apps/cli/tests/profiles/headless/tests/compaction.e2e.ts) [2](https://github.com/deepseek-ai/deepseek-harness/blob/HEAD/packages/client/ui-chat/src/client/conversation-nodes/compaction.ts) — The smoke test checks balanced compaction events, a replacement summary and subsequent recall | A provider-dependent test cannot control compaction in our current client | rejected |
| 801256d554f6 | need | [HiveGate](https://github.com/hivegate-ai/hivegate) [1](https://github.com/hivegate-ai/hivegate/blob/HEAD/api/routes/v2/approvals.py) [2](https://github.com/hivegate-ai/hivegate/blob/HEAD/supervisor/approval.py) — Register a pending job and wait on its event, returning no decision on timeout | An in-process pending map cannot replace a durable approval record | rejected |
| fdefd69a6a06 | need | [DeepCode](https://github.com/hkuds/deepcode) [1](https://github.com/hkuds/deepcode/blob/HEAD/core/harness/tools/plan.py) [2](https://github.com/hkuds/deepcode/blob/HEAD/tests/test_plan_tool.py) — Replace the displayed plan with at most one active step | A single active flag cannot preserve superseded requirements and deferrals | rejected |
| 44072e76059c | need | [Hippo](https://github.com/kitfunso/hippo-memory) [1](https://github.com/kitfunso/hippo-memory/blob/HEAD/src/base/memory/stale-mark.ts) [2](https://github.com/kitfunso/hippo-memory/blob/HEAD/src/domain/learn/churn-stale.ts) [3](https://github.com/kitfunso/hippo-memory/blob/HEAD/tests/learn/churn-staleness-cli.process.test.ts) — Compare file changes with evidence anchors and tag stale derived memories while excluding held entries | At monthly review revisit if a changed file causes a documented wrong recommendation from an older note | deferred |
| c458b1e58ca5 | need | [CompanyOS](https://github.com/kortix-ai/companyos) [1](https://github.com/kortix-ai/companyos/blob/HEAD/packages/shared/src/approval-notice.ts) [2](https://github.com/kortix-ai/companyos/blob/HEAD/tests/migration/approval-expiry.test.ts) — Approval messages distinguish permission to run, actual completion and expiry | Current external change checks already require direct execution evidence | rejected |
| 87c0f2da8208 | need | [Kun](https://github.com/kunagent/kun) [1](https://github.com/kunagent/kun/blob/HEAD/kun/src/ade/permission-clamp.test.ts) [2](https://github.com/kunagent/kun/blob/HEAD/kun/src/ade/permission-clamp.ts) — Clamp delegated modes to caller authority and fall back to asking for unrecognized combinations | No second permission hierarchy is needed for the current executor | rejected |
| fd733398b0ba | need | [Kungfu](https://github.com/kungfu-systems/kungfu) [1](https://github.com/kungfu-systems/kungfu/blob/HEAD/framework/core/src/libkungfu/src/runtime/crash_recovery.cpp) [2](https://github.com/kungfu-systems/kungfu/blob/HEAD/framework/core/src/libkungfu/tests/crash_recovery_tests.cpp) — Recovery tests keep a torn tail at the last checkpoint and block if none can be proved | Existing step verification handles local retries without an episode journal | rejected |
| 954d8f5ea5ae | need | [Open Max](https://github.com/max17190/open-max) [1](https://github.com/max17190/open-max/blob/HEAD/crates/core/src/permissions.rs) [2](https://github.com/max17190/open-max/blob/HEAD/crates/core/tests/permissions_and_gates.rs) — A newly added denial binds immediately and survives removal through the turn | We do not administer a mutable client policy engine | rejected |
| 91fa8ddc5938 | need | [Freehand](https://github.com/microsoft/freehand) [1](https://github.com/microsoft/freehand/blob/HEAD/src/freehand/runtime/compaction.py) [2](https://github.com/microsoft/freehand/blob/HEAD/tests/test_compaction.py) — Preserve recent exchanges after summary and recover rejected tail content once in provider tests | No control over the hosted history rewriter and no corresponding loss in C03 | rejected |
| c7836a918c5b | need | [Trellis](https://github.com/mindfold-ai/trellis) [1](https://github.com/mindfold-ai/trellis/blob/HEAD/.codex/hooks/inject-subagent-context.py) [2](https://github.com/mindfold-ai/trellis/blob/HEAD/.codex/hooks/inject-workflow-state.py) — Emit a task error when a session points to an unreadable task record | Existing open task references and direct checks cover this workflow | rejected |
| c38bbcc36918 | need | [O2eg](https://github.com/o2eg/prompt-and-agent-engineering) [1](https://github.com/o2eg/prompt-and-agent-engineering/blob/HEAD/book/en/chapters/agent-development/11-cross-agent-review.md) — Give a reviewer the revision and requirement and ask for a counterexample | Risk-based independent review is already available where authorized | rejected |
| 4ba5e5b11816 | need | [Orchestrator](https://github.com/orchestratorinc/agent-orchestrator) [1](https://github.com/orchestratorinc/agent-orchestrator/blob/HEAD/backend/internal/lifecycle/reactions.go) — Reread threads before sending and remember resolved IDs through incomplete reads | There is no automatic review-message sender to amend here | rejected |
| 29955485a755 | need | [Learn Claude Code](https://github.com/shareai-lab/learn-claude-code) [1](https://github.com/shareai-lab/learn-claude-code/blob/HEAD/agents/s06_context_compact.py) [2](https://github.com/shareai-lab/learn-claude-code/blob/HEAD/tests/test_compaction_tool_pairs.py) — Compaction tests retain unseen tool results and whole call-result pairs | No local compactor owns the live transcript. Keeping entire archives would expand retention | rejected |
| 249af125e5eb | need | [Dev3000](https://github.com/vercel-labs/dev3000) [1](https://github.com/vercel-labs/dev3000/blob/HEAD/src/runtime/network-evidence.test.ts) [2](https://github.com/vercel-labs/dev3000/blob/HEAD/src/runtime/network-evidence.ts) — Parse and mask network bodies before truncation, including redirects and query strings | No body collector in the current workflow. Avoid adding one solely to filter it | rejected |
| 8699ade8b146 | explore | [Necro](https://github.com/dneuhaus76/necro-agent) [1](https://github.com/dneuhaus76/necro-agent/blob/HEAD/test/test_peer_busy.py) [2](https://github.com/dneuhaus76/necro-agent/blob/HEAD/test/test_peer_claims.py) — Peer tests cover busy responses and expiring work claims with release retries | No unmanaged peer pool competes for local tasks | rejected |
| f3306bf2557e | explore | [Failproof](https://github.com/failproofai/failproofai) [1](https://github.com/failproofai/failproofai/blob/HEAD/__tests__/hooks/custom-policy-discovery.test.ts) [2](https://github.com/failproofai/failproofai/blob/HEAD/src/hooks/policy-registry.ts) — A shared registry replaces a policy when its name is registered again | Silent replacement by name would obscure instruction precedence | rejected |
| 726853c20a41 | explore | [Intentic](https://github.com/intentic/intentic) [1](https://github.com/intentic/intentic/blob/HEAD/_extensions/approvals/src/board/queue.test.ts) [2](https://github.com/intentic/intentic/blob/HEAD/_extensions/approvals/src/useApprovals.ts) [3](https://github.com/intentic/intentic/blob/HEAD/_sandbox/sandbox/src/approvals/approval-runs.ts) — Upsert approval cards by ID and rebuild the board from queued and running work | A second mutable board duplicates central decision tracking | rejected |
| 503745215882 | explore | [Isomux](https://github.com/nmamano/isomux) [1](https://github.com/nmamano/isomux/blob/HEAD/shared/memory-caps.ts) [2](https://github.com/nmamano/isomux/blob/HEAD/shared/memory-size.ts) — Count nonempty joined lines and cap injected text independently across four memory scopes | Character caps cannot guarantee that relevant exceptions survive | rejected |
| 06edf5428511 | explore | [Agent Harness](https://github.com/paolo-perrone/agent-harness) [1](https://github.com/paolo-perrone/agent-harness/blob/HEAD/examples/real_loop.py) [2](https://github.com/paolo-perrone/agent-harness/blob/HEAD/layers/04_verification_loops.py) — A scripted reviewer reads a copy and a simulated fix defaults to preview | The example uses a fake agent. Local changes still need real authority | rejected |
| a173fa396f7e | explore | [Paperclip](https://github.com/paperclipai/paperclip) [1](https://github.com/paperclipai/paperclip/blob/HEAD/server/src/services/budgets.ts) — Revalidate budget cancellation under the admission lock before writing it | The local allowance selector has no shared admission service | rejected |
| 9aef84760ca9 | explore | [Tianshu](https://github.com/primordial-order/tianshu-harness) [1](https://github.com/primordial-order/tianshu-harness/blob/HEAD/src/agent/__tests__/plan-cache-advisory.test.ts) [2](https://github.com/primordial-order/tianshu-harness/blob/HEAD/src/agent/plan-cache.ts) [3](https://github.com/primordial-order/tianshu-harness/blob/HEAD/src/cache/cache-audit.ts) — Turn a successful sequence into a length-limited advisory on a later keyword match | A near match may replay obsolete steps. Scoped retrieval already carries conditions | rejected |
| 865656cc4159 | explore | [RocketRide](https://github.com/rocketride-org/rocketride-server) [1](https://github.com/rocketride-org/rocketride-server/blob/HEAD/packages/ai/src/ai/common/utils/http_retry.py) [2](https://github.com/rocketride-org/rocketride-server/blob/HEAD/packages/ai/tests/ai/common/utils/test_http_retry.py) — Mocked HTTP tests retry timeouts and transient statuses and stop for ordinary client errors | Generic transport retries cannot establish whether a remote mutation took effect | rejected |
| fd52e134b1c6 | explore | [Ruflo](https://github.com/ruvnet/ruflo) [1](https://github.com/ruvnet/ruflo/blob/HEAD/v3/@claude-flow/cli/__tests__/adr-323-memory-provenance.test.ts) [2](https://github.com/ruvnet/ruflo/blob/HEAD/v3/@claude-flow/cli/src/commands/memory.ts) — Label user claims, agent output and tool evidence separately and filter recall by origin | Current notes already separate user decisions, hypotheses and verified results | rejected |
| e3fcdb68ba98 | explore | [Orca](https://github.com/stablyai/orca) [1](https://github.com/stablyai/orca/blob/HEAD/mobile/src/bots/items/needs-you-held-answers.test.ts) [2](https://github.com/stablyai/orca/blob/HEAD/mobile/src/bots/items/needs-you-held-answers.ts) — Delay sending an answer during the undo window and flush the previous held answer on the next one | Deferred sends complicate explicit communication approval | rejected |
| 0d319d85ef76 | explore | [AgentOne](https://github.com/the-best-codes/agent-one) [1](https://github.com/the-best-codes/agent-one/blob/HEAD/src-tauri/src/computer_use/permissions.rs) [2](https://github.com/the-best-codes/agent-one/blob/HEAD/src/hooks/use-computer-use-permissions.ts) — Check accessibility and screen recording separately and refresh status in the UI | No macOS desktop integration in this Linux workflow | rejected |
| 2523c3366ace | explore | [Zeroshot](https://github.com/the-open-engine/zeroshot) [1](https://github.com/the-open-engine/zeroshot/blob/HEAD/crates/openengine-cluster-server/src/graph_verifier.rs) [2](https://github.com/the-open-engine/zeroshot/blob/HEAD/zeroshot/src/native_v2_admission/tests/join_regressions.rs) [3](https://github.com/the-open-engine/zeroshot/blob/HEAD/zeroshot/tests/support/impossible_joins.rs) — Graph admission tests reject joins requiring mutually exclusive winners | No compiled execution graph needs this validator | rejected |
| 7ad20d28a01e | explore | [OpenHuman](https://github.com/tinyhumansai/openhuman) [1](https://github.com/tinyhumansai/openhuman/blob/HEAD/crates/openhuman-core/src/agent/session_host/runtime_session/memory_block.rs) [2](https://github.com/tinyhumansai/openhuman/blob/HEAD/crates/openhuman-core/src/agent/session_host/runtime_session/memory_block_invalidation_tests.rs) [3](https://github.com/tinyhumansai/openhuman/blob/HEAD/tests/memory_v2_e2e.rs) — Invalidate a preloaded memory block when a fact is learned or forgotten before the next turn | No comparable prewarmed memory store is under local control | rejected |
| 07b55aec9d01 | explore | [TrueForge](https://github.com/truefoundry/trueforge) [1](https://github.com/truefoundry/trueforge/blob/HEAD/packages/trueforge-core/src/core/sandbox/Sandbox.ts) [2](https://github.com/truefoundry/trueforge/blob/HEAD/packages/trueforge-core/tests/agent-session/sandboxCancel.test.ts) [3](https://github.com/truefoundry/trueforge/blob/HEAD/packages/trueforge-core/tests/agent-session/sandboxStop.test.ts) — Cancellation tests stop an active sandbox but preserve it on replica handoff | No local cross-replica execution service | rejected |
| fb2e3501a678 | explore | [PI Desktop](https://github.com/vastsa/pi-desktop) [1](https://github.com/vastsa/pi-desktop/blob/HEAD/crates/host-core/src/permissions.rs) [2](https://github.com/vastsa/pi-desktop/blob/HEAD/crates/host-core/src/turn_permissions.rs) — Persist a per-turn permission ceiling and apply the stricter live mode at execution | Remote permission ceilings are not exposed by our current client | rejected |
| f11dee215c4b | explore | [Issue Graph](https://github.com/vercel-labs/issue-graph) [1](https://github.com/vercel-labs/issue-graph/blob/HEAD/src/semantic-contract.test.ts) [2](https://github.com/vercel-labs/issue-graph/blob/HEAD/src/semantic.ts) — A preview inspects evidence without inference and cached mode permits zero new model calls | The local monitor already separates discovery from review and needs no hosted classifier | rejected |
| 4863c129c475 | explore | [Just Bash](https://github.com/vercel-labs/just-bash) [1](https://github.com/vercel-labs/just-bash/blob/HEAD/packages/just-bash/src/cli/exec-limits.test.ts) [2](https://github.com/vercel-labs/just-bash/blob/HEAD/packages/just-bash/src/cli/exec-limits.ts) [3](https://github.com/vercel-labs/just-bash/blob/HEAD/packages/just-bash/src/source-limit.ts) — Check input byte length before parsing or normalizing the source | No embedded shell parser in the review process | rejected |
| 5e2a3659fd67 | explore | [MCP to AI SDK](https://github.com/vercel-labs/mcp-to-ai-sdk) [1](https://github.com/vercel-labs/mcp-to-ai-sdk/blob/HEAD/lib/mcp-client.ts) [2](https://github.com/vercel-labs/mcp-to-ai-sdk/blob/HEAD/lib/tool-generator.ts) — Normalize tool identifiers and render typed wrappers from discovered schemas | Generated wrappers would duplicate native discovery and require drift checks | rejected |
| a96b3e0dbcf6 | explore | [Remote Agent Browser](https://github.com/vercel-labs/remote-agent-browser) [1](https://github.com/vercel-labs/remote-agent-browser/blob/HEAD/src/browser.ts) [2](https://github.com/vercel-labs/remote-agent-browser/blob/HEAD/tests/proxy.integration.ts) — The proxy integration test checks both browser output and a separate proxy log | No remote browser workload justifies another service | rejected |
| f15bf536f9b1 | explore | [DevSpace](https://github.com/waishnav/devspace) [1](https://github.com/waishnav/devspace/blob/HEAD/src/server.test.ts) [2](https://github.com/waishnav/devspace/blob/HEAD/src/server.ts) — Select host-specific MCP tool sets and test schema stability when experimental Code Mode is disabled | The C03 warning came from an intentionally absent host. Enabling another server would change isolation | rejected |
| 9c1c108271e9 | surprise | [Herdr](https://github.com/herdrdev/herdr) [1](https://github.com/herdrdev/herdr/blob/HEAD/src/server/notifications.rs) [2](https://github.com/herdrdev/herdr/blob/HEAD/src/terminal_notify.rs) — Remove control bytes and normalize whitespace before generating terminal notifications | No custom terminal notification emitter to update | rejected |
| 54f6977aa3f2 | surprise | [Janus](https://github.com/janus-sh/janus) [1](https://github.com/janus-sh/janus/blob/HEAD/lib/route.mjs) [2](https://github.com/janus-sh/janus/blob/HEAD/test/route.test.mjs) — Order models by health and apply cooldowns after failures | Automatic rerouting conflicts with controlled model comparisons | rejected |
| 97f1514496de | surprise | [cmux](https://github.com/manaflow-ai/cmux) [1](https://github.com/manaflow-ai/cmux/blob/HEAD/Sources/TerminalNotification.swift) [2](https://github.com/manaflow-ai/cmux/blob/HEAD/tests_v2/test_notifications.py) — Route a notification to the live owner of a moved terminal surface | The current interface has no movable terminal surfaces | rejected |
| ac67602db46d | surprise | [Multica](https://github.com/multica-ai/multica) [1](https://github.com/multica-ai/multica/blob/HEAD/server/internal/daemonws/heartbeat_queue.go) [2](https://github.com/multica-ai/multica/blob/HEAD/server/internal/daemon/heartbeat_batch_test.go) — Scale heartbeat queue capacity to cover one burst per connected runtime and discard excess under stalls | No heartbeat backlog measured for our local hooks | rejected |
| f921d0368fb0 | surprise | [Flavian](https://github.com/pmdevsolutions/flavian) [1](https://github.com/pmdevsolutions/flavian/blob/HEAD/scripts/visual-diff.js) [2](https://github.com/pmdevsolutions/flavian/blob/HEAD/scripts/visual-update-baselines.sh) — Compare pixels against a baseline with separate exit codes for mismatch and execution error | No maintained screenshot suite for these text reports | rejected |
| cde5e012d348 | surprise | [ForAgent](https://github.com/seankwon816/foragent-skills) [1](https://github.com/seankwon816/foragent-skills/blob/HEAD/skills/agent-to-agent/SKILL.md) [2](https://github.com/seankwon816/foragent-skills/blob/HEAD/skills/foragent-call/SKILL.md) — Alternate request and reply in a hosted room with explicit pickup and termination | No authorized cross-machine exchange requires that hosted channel | rejected |
| a4f413fb6d2c | surprise | [Hyperion](https://github.com/thalesnottychus/hyperion) [1](https://github.com/thalesnottychus/hyperion/blob/HEAD/src/CodexMultiLauncher/RuntimeHomeIsolation.cs) [2](https://github.com/thalesnottychus/hyperion/blob/HEAD/tests/CodexMultiLauncher.ContractTests/RuntimeIsolationTests.cs) — Separate the managed desktop home from the original profile and CLI query environment | Windows-specific launcher behavior has no local target | rejected |
| 7bf65f348271 | surprise | [Agent Desktop](https://github.com/vercel-labs/agent-desktop) [1](https://github.com/vercel-labs/agent-desktop/blob/HEAD/src/cli_args/snapshot_tree.rs) [2](https://github.com/vercel-labs/agent-desktop/blob/HEAD/src/tests/snapshot_test.rs) — Bound accessibility tree depth and test window lookup and element role references | No desktop interaction needed for reviewing public source files | rejected |
| bf08fab9fd4f | surprise | [Scriptc](https://github.com/vercel-labs/scriptc) [1](https://github.com/vercel-labs/scriptc/blob/HEAD/packages/compiler/src/frontend/npm-static-bundled-cjs.test.ts) [2](https://github.com/vercel-labs/scriptc/blob/HEAD/packages/compiler/src/frontend/npm-static-bundled-cjs.ts) — Recognize complete bundler helper patterns before rewriting CommonJS imports and test identity preservation | No TypeScript compiler rewrite in scope | rejected |
| 10960f004b22 | surprise | [TUI](https://github.com/vercel-labs/tui) [1](https://github.com/vercel-labs/tui/blob/HEAD/packages/tui/src/agent/agent.ts) [2](https://github.com/vercel-labs/tui/blob/HEAD/packages/tui/src/agent/index.ts) [3](https://github.com/vercel-labs/tui/blob/HEAD/packages/tui/test/agent.test.ts) — Mask secret screen cells and redact component state, including wide character boundaries | The evidence path uses JSON events rather than terminal snapshots | rejected |

### Why retain two ideas

Ailoy distinguishes stream updates from the final output. That distinction suggests testing our own event classifier if this becomes recurring work. In C03 a startup warning appeared as an error item before a valid response. The temporary evaluator initially treated it as an unexpected action. Reusing the first response avoided a model retry. Ailoy does not implement a Codex warning classifier. At the January 15 review look for a maintained reader or another incident. If either exists, the useful comparison is a saved trace containing a warning and a valid response against a failed turn, an unexpected tool action and a missing final answer. Only the first should count as successful. The [prior review](2026-12-20-agents-practice-review-weekly-early-2.md#recommendations) covers request correlation separately.

Hippo marks selected derived entries when their referenced files change. Its tests distinguish raw and held records. A file edit alone does not invalidate a decision. At the January 15 review look for a dated local case where obsolete source guidance affected a recommendation despite scoped lookup. If found, compare the affected note with an unrelated change in the same file before considering any advisory flag. Never silently remove an approved decision.

### Other checks

RunVerge binds review to one candidate. Our publication approval already expires on changed diffs. The OmO hook checks for a marker followed by nonempty text. It cannot prove the blocker is real. Kungfu tests incomplete journal tails separately from an absent checkpoint. Current [step checks](../../../general/skills/agent-learning/references/operations.md#verified-local-steps) already cover local evidence reuse. Orchestrator remembers resolved reviews across partial reads in its reaction state. This is relevant only to a sender that automatically prompts reviewers.

Cocomem and Dev3000 both put filtering before clipping. The latter includes a regression test for truncated bodies. This supports minimizing retained data, not importing transcripts. Issue Graph distinguishes preview from cached inference. A preview may still query GitHub. The local practice monitor already provides a read-only brief. The scripted agent in the five-layer example, mocked HTTP retries and simulated sandbox providers establish narrow contracts only.

## Limits

Static review on December 29. No local execution of reviewed projects, live integrations, benchmark replication or measured savings. File links follow HEAD and can drift. Some repository trees were incomplete, including TUI and DevSpace, where package metadata and direct source paths were used. Tests describe expected behavior. No result here demonstrates that a test passed upstream. The replay concern is based on one recovered interruption. The stale-note risk remains hypothetical.

## Recommendations

- rejected `1a9be7a90959` Agnes. Existing approvals already stop on an unresolved decision.
- rejected `53f2a1cf7470` AI-Driven Dev. No repeated use of a superseded review answer in the evidence.
- rejected `31f222769064` RunVerge. Reapproval for changed diffs already covers our publication boundary.
- deferred `a2d55c92963e` Ailoy. At monthly review revisit if a maintained evaluator consumes mixed events or another warning interrupts parsing.
- rejected `250063910777` Cocomem. Indexing full session content exceeds the evidence needed for our scoped notes.
- rejected `456b68b6a2a4` OmO. A structured phrase cannot decide whether human approval is outstanding.
- rejected `043caef54e64` DeepSeek Harness. A provider-dependent test cannot control compaction in our current client.
- rejected `801256d554f6` HiveGate. An in-process pending map cannot replace a durable approval record.
- rejected `fdefd69a6a06` DeepCode. A single active flag cannot preserve superseded requirements and deferrals.
- deferred `44072e76059c` Hippo. At monthly review revisit if a changed file causes a documented wrong recommendation from an older note.
- rejected `c458b1e58ca5` CompanyOS. Current external change checks already require direct execution evidence.
- rejected `87c0f2da8208` Kun. No second permission hierarchy is needed for the current executor.
- rejected `fd733398b0ba` Kungfu. Existing step verification handles local retries without an episode journal.
- rejected `954d8f5ea5ae` Open Max. We do not administer a mutable client policy engine.
- rejected `91fa8ddc5938` Freehand. No control over the hosted history rewriter and no corresponding loss in C03.
- rejected `c7836a918c5b` Trellis. Existing open task references and direct checks cover this workflow.
- rejected `c38bbcc36918` O2eg. Risk-based independent review is already available where authorized.
- rejected `4ba5e5b11816` Orchestrator. There is no automatic review-message sender to amend here.
- rejected `29955485a755` Learn Claude Code. No local compactor owns the live transcript. Keeping entire archives would expand retention.
- rejected `249af125e5eb` Dev3000. No body collector in the current workflow. Avoid adding one solely to filter it.
- rejected `8699ade8b146` Necro. No unmanaged peer pool competes for local tasks.
- rejected `f3306bf2557e` Failproof. Silent replacement by name would obscure instruction precedence.
- rejected `726853c20a41` Intentic. A second mutable board duplicates central decision tracking.
- rejected `503745215882` Isomux. Character caps cannot guarantee that relevant exceptions survive.
- rejected `06edf5428511` Agent Harness. The example uses a fake agent. Local changes still need real authority.
- rejected `a173fa396f7e` Paperclip. The local allowance selector has no shared admission service.
- rejected `9aef84760ca9` Tianshu. A near match may replay obsolete steps. Scoped retrieval already carries conditions.
- rejected `865656cc4159` RocketRide. Generic transport retries cannot establish whether a remote mutation took effect.
- rejected `fd52e134b1c6` Ruflo. Current notes already separate user decisions, hypotheses and verified results.
- rejected `e3fcdb68ba98` Orca. Deferred sends complicate explicit communication approval.
- rejected `0d319d85ef76` AgentOne. No macOS desktop integration in this Linux workflow.
- rejected `2523c3366ace` Zeroshot. No compiled execution graph needs this validator.
- rejected `7ad20d28a01e` OpenHuman. No comparable prewarmed memory store is under local control.
- rejected `07b55aec9d01` TrueForge. No local cross-replica execution service.
- rejected `fb2e3501a678` PI Desktop. Remote permission ceilings are not exposed by our current client.
- rejected `f11dee215c4b` Issue Graph. The local monitor already separates discovery from review and needs no hosted classifier.
- rejected `4863c129c475` Just Bash. No embedded shell parser in the review process.
- rejected `5e2a3659fd67` MCP to AI SDK. Generated wrappers would duplicate native discovery and require drift checks.
- rejected `a96b3e0dbcf6` Remote Agent Browser. No remote browser workload justifies another service.
- rejected `f15bf536f9b1` DevSpace. The C03 warning came from an intentionally absent host. Enabling another server would change isolation.
- rejected `9c1c108271e9` Herdr. No custom terminal notification emitter to update.
- rejected `54f6977aa3f2` Janus. Automatic rerouting conflicts with controlled model comparisons.
- rejected `97f1514496de` cmux. The current interface has no movable terminal surfaces.
- rejected `ac67602db46d` Multica. No heartbeat backlog measured for our local hooks.
- rejected `f921d0368fb0` Flavian. No maintained screenshot suite for these text reports.
- rejected `cde5e012d348` ForAgent. No authorized cross-machine exchange requires that hosted channel.
- rejected `a4f413fb6d2c` Hyperion. Windows-specific launcher behavior has no local target.
- rejected `7bf65f348271` Agent Desktop. No desktop interaction needed for reviewing public source files.
- rejected `bf08fab9fd4f` Scriptc. No TypeScript compiler rewrite in scope.
- rejected `10960f004b22` TUI. The evidence path uses JSON events rather than terminal snapshots.

## Changes

Local report, study decisions and [central backlog](../../../TODO.md#knowledge-base). The two conditions belong to the existing monthly review.

## Status and risks

December 29. No approval requested. The scheduled weekly and monthly dates remain January 4 and January 15. The remaining 15 retained versions are outside this selection.

## Portable lesson

Keep partial progress, diagnostic warnings and terminal results distinguishable when assessing saved traces.

## Task metrics: practice-weekly-20261229-2

```agent-task-metrics-json
{
  "version": 1,
  "task_id": "practice-weekly-20261229-2",
  "created": "2026-12-29T15:04:32.632070+03:00",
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
  "evidence": "50 distinct retained repositories with linked evidence, 48 rejections and 2 conditional deferrals",
  "updated": "2026-12-29T15:08:27.680778+03:00"
}
```
