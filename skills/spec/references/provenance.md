# Источники и адаптация

- Решение о самостоятельном `/spec`: #462, раздел `/spec`, `/issue`, domain-modeling.
- Ограниченный пакет и собственная приёмка: #536. Улучшения `/issue` принадлежат #543, domain-modeling — #535; здесь они не реализуются.
- Upstream: [mattpocock/skills — to-spec/SKILL.md](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/engineering/to-spec/SKILL.md), commit `49dd158d1076134a641b33efb035946536778336`.
- Прочитан соседний `skills/engineering/to-spec/agents/openai.yaml` на той же ревизии: только display metadata и `allow_implicit_invocation: false`. Не перенесён как adapter другого приложения.
- [Upstream LICENSE](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/LICENSE); полный MIT notice сохранён в [../LICENSE](../LICENSE).
- [Hermes Skills System](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills/) описывает progressive loading, external directories и bundles. Документация не заменяет проверку установленного reader/dispatch.

## Что сохранено

Синтез принятого разговора без повторного интервью; словарь и ADR проекта; понимание существующей реализации; высокая существующая точка проверки внешнего поведения; пользовательские проблема/решение/сценарии, implementation decisions, testing decisions, non-goals и further notes. Сохранено исключение для содержательных фрагментов прототипа.

## Что адаптировано

- Добавлен самостоятельный жизненный цикл обновления действующей spec, а не только одноразовый экспорт разговора.
- Автоматическая публикация в tracker и ready-for-agent из upstream исключены; отсутствие tracker setup не запускает чужую setup-команду.
- Вместо обязательного повторного вопроса о test seam используется уже принятое решение; вопрос нужен только при существенном новом выборе.
- Вместо требования очень длинного списка историй — полное покрытие согласованного результата без искусственной длины.
- Требования не подстраиваются под дефектный код; proposals, evidence и неизвестное отделены от принятых решений.
- Дельта заменяет затронутые действующие формулировки, сохраняет остальное и показывает зависимые документы/Issues без расширения прав.
- Hermes-only: один ручной owner; без установки, внешних агентов, автоисполнения или смены runtime. Установленные механизмы проверяются в временном home.

Это адаптация `to-spec`, не PR-методики `pr/show-me`; материалы Dex Horthy / HumanLayer здесь не заимствуются. Существующие лицензии соседних пакетов не меняются.
