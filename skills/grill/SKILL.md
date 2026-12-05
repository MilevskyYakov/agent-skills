---
name: grill
description: "Разбор решения по одному вопросу: /grill."
license: "Mixed; see provenance"
metadata:
  pack:
    schema: 1
    version: 1.3.0
    status: ready
    activation:
      auto: none
      direct: true
      slash: [grill]
      dependency: true
    modes: []
    provenance:
      issue: "#86"
      owner_source: grilling
---

# grill

Проводит consultation-first разбор по одному вопросу до ясного решения и следующего действия.

## Routing

Основной workflow: `provenance/grilling/SOURCE_SKILL.md`.

На «не понял» внутри текущего разбора используйте раздел `When the question did not land` этого workflow: восстановите картину и вернитесь к тому же решению, без нового интервью или исполнения. Для проверки этой ветки, не обычного интервью: [сценарии](references/understanding-recovery-scenarios.md). Источник адаптации и MIT notice: [wait-what](provenance/wait-what/README.md).

## Contract

Соблюдай `references/CONSTITUTION.md`, prerequisites, safety, write-scope и verification. Capability не меняет основной intent; no-match не угадывается.
