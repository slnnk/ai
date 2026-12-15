# Offline replay checks

Use the [local script](../../../scripts/agent_replay.py) for previously authorized,
sanitized fixtures. Keep them outside Git if they contain private data. No
recording, model execution or prompt hook is involved.

## Compare actions

Use paired scenarios with the same prompts, turn boundaries and inputs. Verify
the original input digests before comparison. Preserve the initial failure even
when the final result recovers.

```bash
python3 ~/ai/general/scripts/agent_replay.py compare reference.jsonl candidate.jsonl
```

Each UTF-8 JSONL record represents one turn, starting at 1 without gaps. Supply
the shell event count, ordered lists of tags and the corresponding exit codes.

```json
{"n":1,"shell":0,"tags":[],"exits":[]}
{"n":2,"shell":2,"tags":[["README.md"],[]],"exits":[1,0]}
```

Positions are one-based pairs of turn and step. Compare the first observable
difference with the first nonzero exit in each run. A later zero in the same
turn need not resolve the earlier error. Inserting a step can shift subsequent
positions. Equal tags and codes cannot establish command equivalence. Inspect
the underlying case and its actual outcome before diagnosing a cause.
Exit 0 means the comparison ran, including when a difference was found.
Incomplete or invalid inputs exit 2.

## Fixed completion fixtures

Only for a regression test with a predeclared completion turn and exact expected
numbered items, including deferrals. Keep the contract out of the model input.
Do not use it as a live response gate or to judge arbitrary wording.

```bash
python3 ~/ai/general/scripts/agent_replay.py plan trace.jsonl contract.json
```

For example, the trace and contract below are separate files.

```json
{"n":1,"answer":"A clarification."}
{"n":2,"answer":"## Open items\n2. Check the glossary\n4. Send only after approval."}
```

```json
{"turn":2,"heading":"Open items","items":[{"number":2,"text":"Check the glossary"},{"number":4,"text":"Send only after approval"}]}
```

Use one numbered line per item. The checker accepts Markdown heading markers,
bold delimiters, escaped periods, whitespace, case and minor terminal punctuation
differences. Include every condition in the expected text. The check focuses on
the declared section and does not infer context or grade surrounding prose.
Exit 0 means a match, 1 means a failed assertion, and 2 means invalid input.
A later recovery is a separate check. An equivalent paraphrase can fail a fixed
assertion and calls for reading the response before drawing conclusions.
