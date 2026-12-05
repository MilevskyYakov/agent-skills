# Issue-backed product documentation chain recovery

Use this when the user corrects the agent for independently writing product/planning artifacts from existing notes instead of interviewing him.

## Durable lesson

For the user's product documentation chains, the agent is not the product visionary. The agent's job is to:

1. Read existing source-of-truth files and GitHub issues first.
2. Reuse unambiguous current decisions; ask about conflicts, stale evidence, and genuine gaps rather than filling them with invented intent.
3. Ask one unresolved material product decision at a time.
4. Include a recommended answer so the user is not carrying all the thinking load.
5. Keep accepted answers in the conversation as the source for the artifact.
6. Propose the final model when sufficient. File/GitHub writes and commits require explicit action permission, not acknowledgement alone.

## If the agent already wrote too much

Describe the artifact as provisional in the conversation. Do not defend it or restart settled decisions. Propose the smallest recovery; reopen/change the Issue or rewrite the artifact only after explicit recovery authorization.

## Umbrella issue chains

If chain-wide recovery is explicitly authorized, propagate the rule across the approved parent/child scope, not unrelated Issues:

- add a clear "ask the user first" section to the parent/umbrella issue;
- add the same rule to all current child issues in the pass;
- for already-completed child artifacts produced in the wrong mode, mark them provisional/reopen/follow up before relying on them;
- keep future child issues in interview-first mode.

## Recommended issue rule text

```md
## Обязательное правило работы с пользователем

Этот issue нельзя выполнять в режиме “агент сам прочитал контекст и написал готовый артефакт”. Для этой проходки пользователь является визионером продукта, а агент — интервьюером и оформителем.

Перед записью финального артефакта агент обязан:

1. Перечитать цель issue, входные материалы, обязательные разделы и связь с зонтиком.
2. Восстановить контекст и принять однозначные актуальные решения без переспроса.
3. Пройти только нерешённые существенные продуктовые вопросы, по одному за раз.
4. В каждом вопросе давать: `Моя гипотеза`, `Почему спрашиваю`, `Вопрос`, `Рекомендованный ответ`.
5. Дождаться ответа/коррекции пользователя и только потом переходить к следующему решению.
6. Не сужать продукт до MVP/prototype/concierge/manual flow без явного решения пользователя; scope tradeoffs обсуждать позже как зависимости и риски.
7. Самому предложить итоговую модель, когда ясны результат, объём, ограничения и критерии готовности. Запись файлов/GitHub и коммит требуют явной команды; «Ок» подтверждает ответ, но не разрешает запись.

Актуальные однозначные решения не требуют повторного интервью. Уточняются конфликт, устаревание или реальная развилка; достаточность контекста не даёт разрешения на запись.
```

## Good next-question rhythm

After each accepted answer, retain it in the conversation and ask the next question only if a material gap remains. Issue comments require explicit publication permission. Stop with the final synthesis when the model is sufficient.
