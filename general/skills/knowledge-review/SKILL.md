---
name: knowledge-review
description: Run the monthly incremental or quarterly strategic agent architecture review after the user requests it or agrees to a calendar offer.
---

# Review agent architecture

Relay the calendar offer and wait for agreement. When both reviews are due,
offer one session and keep the two scopes, conclusions and period records
distinct.

Use the [shared architecture protocol](references/protocol.md#shared-scope)
for both reviews. Cover the 13 areas individually and trace how they work
together. Verify current practices, tools and alternatives against dated
primary sources. Use a [fresh Codex subagent](references/protocol.md#codex-second-opinion)
for a critical second opinion and preserve its original response.

- [Monthly review](references/protocol.md#monthly-scope) assesses the past
  month's developments and prioritizes incremental changes to the current
  architecture.
- [Quarterly review](references/protocol.md#quarterly-scope) compares the
  current design with feasible alternatives and a design from scratch under
  the same constraints.

Keep incidents, corrections, individual compliance checks, factual staleness
and operational knowledge-base maintenance in their separate workflows.
Close each period's TODO after recording its comparison, critique and
recommendations. No separate API is part of either review. Approval to review
does not authorize implementation, experiments or external disclosure.
