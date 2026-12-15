---
system: codex
status: verified
checked: 2026-12-15
tags: [codex, subagents, maintenance]
---
# Codex Sol executor role file and refresh

## Task

The user approved replacing the Sol executor role symlink with a regular file
and keeping that copy synchronized with the repository profile.

## Context

Codex CLI 0.177.4 discovered `sol_executor` but returned
`agent type is currently not available` when spawning it. The Codex log
recorded `os error 40` while applying the role. The runtime role path was a
symlink to the repository profile. The matching
[upstream test](https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/core/src/agent/role_tests.rs)
checks that this version rejects a symlink with that error.

## Actions

Replaced the known symlink atomically with a regular copy, then opted that copy
into refresh with `codex_role_sync.py --install`.

## Findings

The regular file matched the source, opened with `O_NOFOLLOW` and matched
the recorded checksum. A live `spawn_agent` with `agent_type="sol_executor"`
succeeded after replacement. Four focused offline tests covered migration,
idempotence, same-day refresh and preservation of foreign or edited roles.

## Changes

The shared Git phase used by the Codex prompt hook and `ai-sync.sh`
refreshes the opted-in copy after a successful pull or on a same-day Git
skip. Opt-in records the last installed checksum. Refresh aborts if the
local role differs from both the recorded copy and the source.

## Open items

None.

## Portable lesson

[Codex configuration setup](../../../general/knowledge/knowledge-base/setup-another-pc.md#codex-configuration).
