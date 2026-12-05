# Происхождение arch-review

Решения: #462, ограниченный результат #538.

Источник метода — Matt Pocock, `mattpocock/skills`, MIT, Copyright (c) 2026 Matt Pocock. Ревизия: `49dd158d1076134a641b33efb035946536778336`.

| Заимствованный материал | SHA-256 исходных байтов | Использование |
|---|---|---|
| [improve-codebase-architecture/SKILL.md](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/engineering/improve-codebase-architecture/SKILL.md) | `552240a5ab5cec6b67c15dd1ad6e9f6962b1bca6ce870059a8c2713760c20392` | Explore, deepening/locality/leverage, deletion test, уважение ADR, кандидаты и обсуждение после выбора |
| [HTML-REPORT.md](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/engineering/improve-codebase-architecture/HTML-REPORT.md) | `581e8bb5a521e46bbda8ca7e19b15948bed882187108092ebb90c62513b77528` | Самостоятельный temp HTML, карточки, before/after, recommendation strength и верхняя рекомендация; адаптирован локальный шаблон |
| [LICENSE](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/LICENSE) | `0e7ac423bf2c6e223b7c5b156f8cf72da49d748e56a1641402c31f22ad07dbb5` | Полный notice в `../provenance/LICENSE-Matt-Pocock` |

Это адаптация, не byte-equivalent upstream. Полезный метод сохранён в SKILL.md и references/method.md; шаблон и renderer — самостоятельная локальная реализация без CDN. Не перенесены автоматические subagents, автоматические glossary writes, обязательная загрузка чужих skill names и принудительный англоязычный словарь. Исходный сценарий не выполняется как доверенная установка.

PR-материалы Dex Horthy / HumanLayer здесь не заимствуются; эта задача не меняет PR workflow. Лицензия данного адаптированного пакета не меняет лицензии соседних смешанных skills.

Hermes API/discovery: [Skills System](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills/). Документация описывает возможности, установленное поведение доказывается отдельным изолированным probe. Live rollout не следует из Git-изменений.
