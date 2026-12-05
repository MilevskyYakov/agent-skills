# Hermes adapter для questionnaire

`metadata.pack.activation` задаёт только явные `/questionnaire` и direct-вход. Auto, always-on и dependency выключены; `grill` остаётся отдельным workflow. Применяйте общий договор `AGENTS.md`, а не upstream-настройки другого runtime.

Activation compiler формирует bundle с точной ссылкой на пакет `questionnaire`. Manual owner скрывается через `skills.hidden`, не `skills.disabled`; canonical task-worktree не подключается к live-профилю автоматически. Для проверки используйте временный `HERMES_HOME`, native reader, bundle payload и `command.dispatch` / `slash.exec`; отсутствие ошибки загрузки не доказывает обработку анкеты моделью.

Уточняйте только недостающие решения о получателе/назначении штатным вопросом Hermes. Внешние вопросы остаются документом, а не серией интерактивных вопросов пользователю. В TUI полный черновик показывается текстом, разрешённый файл — абсолютным путём; это не доставка получателю. Запись, отправка и runtime cutover сохраняют отдельные полномочия из основного workflow.
