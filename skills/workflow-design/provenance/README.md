# Источник workflow

Адаптация метода Matt Pocock `loop-me` для ручного `/workflow` в Hermes. Решения: #462, реализация: #544.

Закреплённый upstream: `mattpocock/skills`, commit `49dd158d1076134a641b33efb035946536778336`.

- [skills/in-progress/loop-me/SKILL.md](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/in-progress/loop-me/SKILL.md) — полный метод: loop lens, trigger, checkpoint, push right, brief, критерий спецификации.
- [agents/openai.yaml](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/in-progress/loop-me/agents/openai.yaml) — просмотрена metadata ручного входа, не переносится как adapter другой платформы.
- [LICENSE](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/LICENSE) — MIT, полный notice ниже.

Заимствованы поиск повторяющейся работы, условный словарь без обязательного AI/расписания, подготовка decision-ready brief и передаваемая спецификация. `Push right` ограничен разрешённой безопасной подготовкой: permission gate всегда до защищённого действия. Бесконечное интервью заменено вопросами только о существенных неизвестных; готовность не означает отсутствие любых будущих технических вопросов.

Не перенесены автоматическое создание/удаление specs, обязательные `workflows/*.md` и `NOTES.md`, параллельное досье, вызов `/grilling` и чужая runtime-механика. Они заменены текущим базой знаний/проектом, разрешённым writeback и одним manual owner. Шаблон и сценарии написаны для местного контракта; отдельных upstream templates в каталоге loop-me нет. PR-методики Dex Horthy / HumanLayer здесь не заимствуются.

## MIT License

Copyright (c) 2026 Matt Pocock

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
