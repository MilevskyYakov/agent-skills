# Agent-executed issue/spec grilling

Use this when the user brings a rough list of manually found product/app problems and wants them turned into tasks for an agent.

## Pattern

1. First align the final artifact shape before drilling into individual bugs:
   - recommended default: one shared mini-spec first, then detailed GitHub Issues / agent tasks;
   - explain that this preserves cross-flow logic before task slicing.
2. Confirm that the executor is an agent, not a human developer, then make each future task explicit about:
   - what is broken or missing;
   - what the user should see in the app;
   - what the agent should change;
   - what must not change;
   - edge cases;
   - acceptance criteria;
   - required verification and actual evidence.
3. Grill one problem at a time. Do not jump from a rough list into full issue drafting.
4. For each problem, capture accepted wording immediately in short bullets before asking the next decision question.
5. When a requirement touches existing product behavior, ask whether it is a new scenario or a replacement/convenience for an existing scenario.
   - Example: drag-and-drop may be only a replacement for “Choose file”, not an automatic processing flow.
6. Prefer realistic first versions while preserving the ideal as a later task:
   - state the ideal;
   - name why it is complex;
   - propose a controllable first version;
   - ask for confirmation.
7. For every task intended for an agent, include verification requirements:
   - happy path;
   - forced failure/error path when relevant;
   - regression check that existing buttons/flows still work;
   - if automation is hard, require a manual smoke-test with factual results.

## Useful question frame

```text
Моя гипотеза: ...
Почему спрашиваю: ...
Вопрос: ...
Рекомендованный ответ: ...
```

## Pitfalls

- Do not silently turn the user’s rough list into tickets before extracting the desired behavior.
- Do not recommend a simplified MVP if the user says the result must be detailed enough for an agent; instead separate “ideal later” from “controllable first version”.
- Do not treat UI convenience as a new workflow unless the user confirms it changes the workflow.
- Do not omit verification; agent-executed issues need concrete acceptance tests and smoke-test evidence.
