---
name: research-agent-practices
description: Assess linked articles, repositories, skills, rules, or tools for improving how agents use local instructions and the knowledge base. Use when asked whether to adopt an agent practice or what to test before adopting it.
---

# Research agent practices

Take one or more URLs and any optional project or problem from the request. Read the shared [research procedure](../../prompts/research-agent-practices.md) and apply it to those inputs. A URL alone after the skill name is sufficient.

Inspect the implementation behind a source's claims when it affects the recommendation. In a repository, start with the README and follow the relevant code, skill instructions, configuration, or test evidence. Check whether the mechanism works in the user's agent client before proposing an integration.

Use the local knowledge base to find the current baseline, relevant cases, and decisions already made. Recommend only the parts that address a local problem. One practice may fit an existing rule immediately, another may warrant a conditional pilot, and a third may already be covered. Use an existing experiment or proposal when it covers the same question and respect prior decisions to stop.

For each recommended action, name what would change, where it fits, and what evidence supports it. If a pilot would settle a material uncertainty, give the baseline, a representative local case, the success criterion, and the decision the result would inform. Distinguish upstream claims, local observations, and expected benefits. The invocation authorizes research and recommendations. Installation, execution of source code, a pilot, and changes to rules or external systems need a separate request.
