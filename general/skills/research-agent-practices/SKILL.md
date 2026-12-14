---
name: research-agent-practices
description: Discover how linked repositories, articles, skills, rules or tools change agent behavior. Use to identify unfamiliar practices, assess their local value or decide what to test before adoption.
---

# Research agent practices

Take one or more URLs and any optional project or problem from the request. Read the shared [research procedure](../../prompts/research-agent-practices.md) and apply it to those inputs. A URL alone after the skill name is sufficient.

1. **Explore the source on its own terms.** For a URL alone, start with a broad review. Map the source's main capabilities and distinctive mechanisms before filtering by local needs. In a repository, compare the README with the architecture or package map. Look for capabilities missing from the overview. For a narrow question, follow the requested behavior and its dependencies.
2. **Verify how the mechanisms work.** Trace important and unfamiliar capabilities from trigger to outcome through the implementation and available tests. Identify who initiates each action, what requires approval and what persists. Flag gaps between claims and evidence.
3. **Assess local fit.** Compare verified practices with the local knowledge base, cases and prior decisions. Consider a transferable idea even when the product itself is unsuitable. Check client support before proposing an integration. Recommend adoption only for a demonstrated need. Reuse relevant proposals and experiments and respect decisions to stop.

Before answering, reconcile the initial map with the findings. Investigate overlooked capabilities that could change the conclusions. Disclose material gaps and briefly explain distinctive ideas even when local value remains hypothetical.

For each recommended action, name what would change, where it fits, and what evidence supports it. If a pilot would settle a material uncertainty, give the baseline, a representative local case, the success criterion, and the decision the result would inform. For quality comparisons include the [baseline difficulty check](../agent-learning/references/operations.md#baseline-difficulty-check) in the design. Distinguish upstream claims, local observations, and expected benefits. The invocation authorizes research and recommendations. Installation, execution of source code, a pilot, and changes to rules or external systems need a separate request.
