# Происхождение triage

Адаптировано из `mattpocock/skills`, автор Matt Pocock, MIT (2026). Полный notice сохранён в `../LICENSE`.

Закреплённая ревизия: `49dd158d1076134a641b33efb035946536778336`.

Прочитанные источники:

- [triage/SKILL.md](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/engineering/triage/SKILL.md): контекст Issue/PR, классификация, проверка, прошлые ответы, продолжение.
- [AGENT-BRIEF.md](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/engineering/triage/AGENT-BRIEF.md): текущий/желаемый результат, интерфейсы, полная приёмка, non-goals и остаток поверх PR.
- [OUT-OF-SCOPE.md](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/engineering/triage/OUT-OF-SCOPE.md): память о причинах отказа и отличие отклонённого от реализованного. Отдельная база не переносилась.
- [LICENSE](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/LICENSE).

Основание адаптации: принятый раздел `/triage` и `/day` в #462; bounded outcome #539. Caller `day` владеет ограниченным подключением по #540; метод и этот notice остаются в `triage` без дублирования.

Сохранены метод, естественный вход, чтение полного обсуждения/diff, независимая проверка утверждений, actionable needs-info, содержательный brief и восстановление прошлых ответов. Формы адаптированы в `../templates/triage.md`; полное оформление task record остаётся у существующего `issue`.

Изменения относительно upstream:

- Актуальность, выполнение, готовность и приоритет разделены; похожая реализация не превращается автоматически в implemented/wontfix.
- Read-only отделён от тестового запуска, записи и close/merge; внешний PR не checkout/run по умолчанию.
- Существующие статусы не заменяются обязательной новой state machine, setup не требуется.
- Brief не объявляется авторитетнее действующей spec; пути/строки допустимы как привязанное к версии evidence.
- Прежние решения ищутся в owning records; `.out-of-scope/` и автоматическое закрытие не создаются.
- Нет автоматических вызовов grilling/domain-modeling, агентов, чужого runtime или записей ADR/словаря.
- Полнота выбранного охвата, пагинация, частичный доступ, idempotent write/readback и граница dependency добавлены под Hermes.

Код и тексты из upstream `pr` / HumanLayer не заимствовались. PR здесь означает объект triage из перечисленных Matt Pocock sources, а не отдельную методику PR #551.
