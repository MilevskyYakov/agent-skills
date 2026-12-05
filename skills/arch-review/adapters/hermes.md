# Hermes: arch-review

`/arch-review` — exact manual route к пакету `arch-review`. Metadata: auto none, direct true, slash arch-review, dependency false. Не добавляет второй core и не затеняет super_code_review.

Production читает Git-канон через external_dirs. Activation compiler создаёт bundle и hidden entry; generated runtime-файлы не редактируются вручную. Локальная проверка использует временный HERMES_HOME без model calls, аккаунтов и live cutover.

## Ограничения

Bundle/read/dispatch PASS подтверждает передачу текста, не решение модели. Прямой вызов разрешает локальный временный отчёт, но не рефакторинг; отрицательное «без файлов» сужает это разрешение. TUI получает абсолютный путь, не MEDIA-доставку. Обновление текущей сессии и live rollout имеют отдельный gate.
