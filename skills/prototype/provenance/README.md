# Происхождение /prototype

Адаптация для личного пакета skills автора; upstream и лицензия указаны ниже.

Источник: Matt Pocock, `mattpocock/skills`, commit `49dd158d1076134a641b33efb035946536778336`:

- [SKILL.md](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/engineering/prototype/SKILL.md)
- [LOGIC.md](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/engineering/prototype/LOGIC.md)
- [UI.md](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/engineering/prototype/UI.md)
- [LICENSE](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/LICENSE); полный notice сохранён в `LICENSE` рядом.

Сохранены две ветки, чистая модель, автономный HTML, сценарии и свободные действия, структурные UI-альтернативы в host page, URL/floating switcher, видимое состояние и фиксация ответа. Метод адаптирован в русские references; примеры и тесты написаны локально для синтетических данных.

Намеренные отличия: upstream «не добавлять тесты» не применяется; минимальные реальные проверки обязательны. Upstream автоматические promotion/commit/cleanup заменены отдельными permission gates. Логический модуль автоматически не переносится. Реальные auth/data не дают разрешения на production-доступ. Полный prototype subtree закрывается production gate, не только переключатель. Визуальная приёмка отделена от DOM/автотестов.

Upstream `agents/openai.yaml` — конфигурация другого application runtime, не импортируется. PR-методики Dex Horthy / HumanLayer в этом пакете не заимствованы; их attribution не удаляется из других packages. Никакие upstream-команды установки не выполнялись.
