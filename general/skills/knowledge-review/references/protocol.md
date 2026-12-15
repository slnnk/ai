# Agent architecture review protocol

## Shared scope

Both reviews assess the design of the agent system. Use current
configuration, documentation and observable interfaces to establish what is
active. Cover each area individually and examine how the areas interact.

| Area | What to map |
| --- | --- |
| 1. Structure | Top-level organization, layers, component boundaries and ownership |
| 2. Instructions | Sources, precedence, scope, triggers and how instructions reach the agent |
| 3. Scripts | Implementation, duplication, callers, inputs, outputs and operational dependencies |
| 4. Skills | Content, overlap, discovery, activation, ownership and links to resources or scripts |
| 5. Prompts | Clarity, quality, reuse, ownership, loading and context budget |
| 6. Knowledge | Storage, indexes, retrieval, search and boundaries between knowledge layers |
| 7. Hooks and automation | Triggers, schedules, background jobs, coordination, state, retries and fallbacks |
| 8. Learning | Decision ownership, evidence records, feedback mechanisms and evaluation design |
| 9. Agents | Division of work, handoffs, reviewer roles and resumption |
| 10. MCP, plugins and tools | Discovery, invocation, dependencies and where external capabilities enter |
| 11. Cross-links and data flows | Sources, consumers, handoff formats, interfaces and data ownership |
| 12. Efficiency | Token and context use, latency, actions, execution cost and maintenance effort |
| 13. Permissions, secrets and security | Authorization boundaries, secret locations, isolation and disclosure controls |

For each area record its objectives, active entry points, owners, constraints,
checks, dependencies and known costs. Distinguish deployed mechanisms from
proposals. Trace representative end-to-end flows across areas and note where
an interface shares state, changes authority, or transfers data across a
boundary. State omissions and uncovered areas.

Compare the system with current practices, available tools and alternatives
using primary documentation, implementation or published research. Record
URLs, publication or update dates when available, access date, relevant
versions and the claim each source supports. Explain differences in model,
harness or environment that limit transfer. Keep private details out of
external queries.

Compare effectiveness, control and privacy, context and execution cost,
maintenance burden, compatibility and migration risk under consistent
constraints. Separate measured effects, estimates and unknowns. Keep
incidents, past errors, corrections, individual compliance checks, factual
staleness and operational knowledge-base maintenance outside the review
inputs. These workflows continue separately.

## Monthly scope

Examine what changed in the past month, including developments in relevant
tools and public practices. Record the date window and compare current
components and interfaces with the previous applicable architecture
baseline. When a comparable baseline is missing, record the current state
and mark its evolution unknown.

Cover all shared areas and trace what recent changes affect across the
system. Compare credible incremental alternatives that fit current
constraints. Identify what to keep, adjust, replace or add, explaining why
the change is worth making in the near term. Record unchanged areas and
gaps without repeating history.

## Quarterly scope

Evaluate the whole current architecture and its direction. Compare feasible
alternatives and design the system from scratch under the same objectives,
authority boundaries and constraints. Explain which components, boundaries
and interfaces the alternative design would retain or replace, and what
migration would require. Identify long-term choices even when no work is
recommended now.

## Codex second opinion

This Codex route applies to both the monthly and quarterly review. The main
agent starts one fresh Codex subagent with `fork_turns="none"` for a critical
second opinion. Provide a sanitized map of the current architecture,
comparison criteria, feasible alternatives and selected public source
evidence inline. For a monthly review include the material changes in the
period. For a quarterly review include the design from scratch. Ask the
reviewer to challenge unsupported claims, overlooked alternatives, systemic
effects, trade-offs and priorities.

Exclude secrets, private URLs, company material and identifying metadata.
Ask the reviewer to use only supplied evidence, make no tool calls and
delegate no work. The current design is part of the task. Fresh conversation
limits inherited turns, and runtime instructions and tools can still be
present. Record that limitation and any use of outside evidence. Keep the
critical review pending if the required reviewer is unavailable or uses
tools or outside evidence. Neither review uses a separate API.

Preserve the original critique verbatim. Record the exact task message,
date, reviewer identity, reported model if available, hashes and limits in
a private receipt.

## Findings and follow-ups

Record the period, architecture map, dated sources, comparison, original
critique and final recommendations. Explain how each material challenge
from the critique changed the conclusions or remains unresolved.

Use **KEEP**, **CHANGE**, **REPLACE** or **ADD** for decisions. For each
prioritized recommendation give its location, supporting evidence,
expected benefit, costs, risks, trade-offs, confidence and a proportionate
way to verify the result. Explain why the leading alternative was rejected.
Keep actionable follow-ups separate from the review and retain their actual
approval status. Review approval does not authorize implementation,
experiments, installation, deployment or external disclosure.

## Clean-room packet

This heading is retained for historical links to the former knowledge review
procedure. The standalone packet helper remains available for explicitly
authorized work outside these architecture reviews.

## Quarterly Codex reviewers

The former quarterly-only reviewer route has been replaced by the shared
[Codex second opinion](#codex-second-opinion).

## Internal response and rule tests

Historical blind reports and their internal responses remain in the dated
review records. Operational note staleness checks and agent-learning
evaluation procedures continue separately from the architecture audit.
