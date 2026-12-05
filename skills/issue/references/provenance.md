# Источники и границы адаптации

Существующий owner `/issue` сохранён; первоначальная адаптация — #132, точечное расширение полного цикла — #543, принятые решения — #462.

Upstream: Matt Pocock, `mattpocock/skills`, commit `49dd158d1076134a641b33efb035946536778336`:

- [to-tickets/SKILL.md](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/engineering/to-tickets/SKILL.md): вертикальные проверяемые slices, реальные зависимости, согласование нарезки, точные фрагменты прототипа.
- [wayfinder/SKILL.md](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/engineering/wayfinder/SKILL.md): destination, карта-индекс, типы вопросов, frontier, различение тумана и blocked-вопроса, resolution и продолжение карты. Шаблоны встроены в эти исходные файлы.
- [LICENSE](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/LICENSE): MIT, Copyright (c) 2026 Matt Pocock; полный notice сохранён в [LICENSE](../LICENSE).

Адаптация сохраняет текущий процесс и не копирует upstream operational permissions: нет обязательного setup, local-tracker fallback, auto-ready, автоматических subagents/claim/close/delete, обязательной пары grilling/domain-modeling или исключения «Notes разрешают исполнение». Вопросы и readiness основаны на принятых решениях, а не размере контекстного окна. Все записи/назначения/закрытия и запуск исполнителя сохраняют текущие gates.

Связь с `/spec` использует опубликованный контракт #536 без изменения его owner. Новый `/team` не реализуется и не вызывается этим пакетом. Материалы `pr`/HumanLayer не заимствованы; существующая атрибуция других пакетов не меняется. Native загрузка проверяется отдельно от semantic behavior и rollout.
