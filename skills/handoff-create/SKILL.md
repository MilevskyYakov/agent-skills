---
name: handoff-create
description: "Передача задачи: документ или свежая сессия Hermes."
license: "Mixed; see provenance"
metadata:
  pack:
    schema: 1
    version: 1.3.0
    status: ready
    activation:
      auto: none
      direct: true
      slash: [handoff-task]
      dependency: true
    modes: []
    provenance:
      issue: "#542"
      owner_source: handoff_create+mattpocock-handoff+claude-handoff
---

# handoff-create

Создаёт evidence-first handoff для продолжения работы другим исполнителем.

## Routing

При явном `/handoff-task` используй [передачу Hermes](references/hermes-transfer.md): подготовить контекст и запустить одного свежего исполнителя в прежних границах. «Только подготовь, не запускай» завершает работу документом без запуска. Проверенные остановка старых писателей, native session ID/readback и управление процессом обязательны; неизвестный исход не разрешает повтор. Новая сессия продолжает обсуждение как обсуждение. Live-проверки этой ветки и runtime cutover имеют отдельные gates; наличие entry в Git не доказывает их выполнение. Встроенный `/handoff <platform>` не меняется.

Для обычного документа, partner/durable передачи и dependency-вызова используй [существующий workflow](provenance/handoff_create/SOURCE_SKILL.md); сам вызов helper не разрешает нового исполнителя.

Для продолжения сессии используй [session template](provenance/handoff_create/templates/session-handoff-template.md); для явно запрошенного долговечного документа — [durable template](provenance/handoff_create/templates/handoff-template.md). Пути относительны package, в корне `templates/` нет. Не загружай оба шаблона без необходимости.

Handoff сохраняет решения, полномочия и проверенную версию, не означает done и не разрешает новые действия над задачей. Разрешение на запуск исходит только из явного `/handoff-task` или отдельного поручения, не из документа. Compaction восстанавливает контекст и продолжает разрешённую задачу; явная пауза или реальный gate останавливают её. Детали — [continuation contract](provenance/handoff_create/SOURCE_SKILL.md#continuation-contract).

## Contract

Соблюдай `references/CONSTITUTION.md`, prerequisites, safety, write-scope и verification. Capability не меняет основной intent; no-match не угадывается.
