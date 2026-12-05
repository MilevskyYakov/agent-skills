# Issue-backed product chain interview invariant

Use this reference when the user is creating a chained set of GitHub Issues for product artifacts (product map, user journey, feature map, data map, IA/screens, launch/test/economics plans, PRD-like docs).

## Session lesson

In the a product chain (#12–#26), the agent completed #14 by reading notes and writing a plausible artifact. the user corrected the workflow: he must be the product vision source. Existing notes and prior artifacts are only context for sharper questions.

The historical recovery involved the following actions; this is not standing authorization to repeat them. Current writeback and recovery gates are in `issue-backed-product-artifact-chains.md`:

1. Treat the merged artifact as provisional rather than defending it.
2. Add an explicit `Обязательное правило работы с пользователем` section to the umbrella and all current child issues.
3. Reopen the affected child issue and uncheck it in the umbrella when the chain should not consider it accepted.
4. Capture accepted interview decisions as issue comments.
5. Continue one question at a time before rewriting the artifact.

## Rule to propagate into issues

The issue must say that the agent cannot execute in “read context and write final artifact” mode. Before final writeback, the agent must:

- re-read/restatе the issue goal, required sections, inputs/outputs, and chain position;
- reuse unambiguous current decisions without re-confirmation;
- ask the user only unresolved material product decisions, one at a time;
- include `Моя гипотеза`, `Почему спрашиваю`, `Вопрос`, and `Рекомендованный ответ`;
- wait for the user's correction before moving to the next branch;
- avoid narrowing to MVP/prototype/concierge/manual flow unless the user explicitly chooses that;
- propose the final synthesis when outcome, scope, constraints, and acceptance are clear; write/commit only after an explicit action instruction, not implicit completion or `Ок`.

## Good issue comment pattern (only after explicit publication permission)

```md
Grilling #<issue> — принятое решение <n>:

<Decision summary in durable product language.>

Формулировка пользователя: “<quote or close paraphrase>”.
```

## Recovery checklist

Apply only to the explicitly approved recovery scope. Until then, keep decisions in the conversation and do not reopen Issues, post comments, change checkboxes, or edit files. Reuse settled decisions rather than restarting the interview.

- [ ] Add/update the chain-level rule in the umbrella issue.
- [ ] Add/update the same rule in every current child issue in the chain.
- [ ] Reopen or follow up on any artifact completed before the interview.
- [ ] Mark the umbrella item unchecked if acceptance is no longer true.
- [ ] Add comments explaining the correction and next step.
- [ ] Resume grilling one question at a time.
