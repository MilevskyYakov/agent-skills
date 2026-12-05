---
name: taskfinish
description: "Полное завершение одной задачи: /taskfinish."
license: "Mixed; see provenance"
metadata:
  pack:
    schema: 1
    version: 1.3.2
    status: ready
    activation:
      auto: none
      direct: true
      slash: [taskfinish]
      dependency: true
    modes: []
    provenance:
      issue: "#138"
      owner_source: taskfinish
---

# taskfinish

Проверяет done-state, закрывает хвосты и оставляет чистый следующий старт.

## Routing

Основной workflow: `provenance/taskfinish/SOURCE_SKILL.md`.

## Contract

Соблюдай `references/CONSTITUTION.md`, prerequisites, safety, write-scope и verification. Capability не меняет основной intent; no-match не угадывается.

### Git concurrency invariant

Перед merge повторно выполнить `git fetch --prune origin` и сравнить task-ветку со свежим `origin/main`. Если база продвинулась — влить `origin/main`, решить конфликты и заново выполнить релевантные проверки; только затем обновлять и сливать PR. Rebase и force-push не являются автоматической частью завершения. Прямой push в `main` не использовать. После merge постоянный checkout может получить свежую нейтральную базу; Orca-worktree сохраняет свою task-ветку и получает статус `completed`. После squash merge пустой diff допустим вместо переписывания истории ради расхождения `0 0`. Чужие изменения и активные checkout не удалять и не перестраивать ради чистоты.

При финальной проверке Node/Expo/React Native из постоянного checkout используй `references/node-validation-environment.md`: сначала обнови checkout, проверь `NODE_ENV`/npm omit, установи dev dependencies явным образом и только затем запускай генераторы/валидацию. Не диагностируй `spawnSync exit code null` как Unicode/tool failure, пока не проверено наличие локального бинарника.
