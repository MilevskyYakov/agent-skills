# Hermes adapter — team

Точный `/team` выбирает один manual owner. Auto, always-on и dependency-вход самого `team` выключены. Bundle использует имя пакета `team`, не legacy flat-file путь `team/SKILL`: native payload должен сохранять реальный каталог внешнего Git-backed skill. Compiler выводит owner из canonical metadata. Не создавайте aliases `implement-spec`/`chief-of-staff`, второй core, background daemon или внешнее агентное приложение.

`dev`, `issue`, `super_code_review` и `taskfinish` допускают dependency по их текущей metadata и загружаются только для соответствующего этапа; они не меняют полномочия team. `spec` manual-only: используйте действующие документы без автоматической активации skill. `handoff-create` не нужен для обычного checkpoint/resume.

Перед native запуском используйте `references/native-workers.md`; для источников — `provenance/README.md`, для приёмки пакета — `references/scenarios.md`. Не читайте всю библиотеку при каждом вызове. Actual tool schema и установленный help важнее устаревшего примера.

Изолированные compiler/reader/bundle/TUI dispatch проверки не запускают модель и не меняют рабочий профиль. Изолированный live-пилот имеет отдельное разрешение на test targets. Ни канон, ни прошедший пилот не разрешают `./skills cutover`, рестарт TUI или publication/deploy. Runtime rollout и реальный внешний merge/close фиксируются отдельно от local fixtures.
