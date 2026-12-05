# Hermes: ручной /prototype

Единственный owner — `prototype`; auto/dependency/always-on выключены. Канонический metadata compiler создаёт bundle со ссылкой на пакет `prototype`; manual owner скрыт из auto discovery, но доступен exact loader. Не редактируйте generated runtime YAML и не подключайте task-worktree к live Hermes.

Для приёмки используйте существующий изолированный `HERMES_HOME` test harness: reader, bundle, `command.dispatch` и `slash.exec`. Проверяйте соседние manual owners и отсутствие коллизий. Успешный payload не доказывает LLM-поведение. Новый live модельный прогон и cutover требуют отдельных разрешений.

Для интерактивной проверки доступны установленные Playwright/Chrome в новом временном профиле; не используйте personal profile, shared CDP или paid fallback. Отсутствующая зависимость — blocker, не разрешение на установку. Для выбранного backend сначала проверьте наличие и изоляцию. Официальный reference: https://hermes-agent.nousresearch.com/docs/user-guide/features/browser/ . Документация не доказывает установленную конфигурацию.

В TUI передавайте абсолютные пути/URL, не MEDIA и не обещание вложения. Если осмотр поручен пользователю, сообщите отдельный визуальный gate. Прототип не является реальной интеграцией; runtime rollout не следует из локального PASS.
