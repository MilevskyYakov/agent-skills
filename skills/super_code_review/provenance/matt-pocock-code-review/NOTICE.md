# Происхождение метода двух выводов

- Решение: #462, реализация: #550.
- Автор: Matt Pocock, `mattpocock/skills`.
- Закреплённая ревизия: `49dd158d1076134a641b33efb035946536778336`.
- Источник: [skills/engineering/code-review/SKILL.md](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/engineering/code-review/SKILL.md).
- Лицензия: [LICENSE на той же ревизии](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/LICENSE), полный notice ниже.

Адаптирован принцип независимой оценки соответствия спецификации и качества реализации: успех по одной оси не компенсирует провал по другой. Актуальный исполнимый метод находится в [корневом пакете](../../SKILL.md#two-axis-verdicts), а не в этом описании источника.

Не перенесены автоматические параллельные агенты, обязательный setup, отказ при пустом diff, лимит 400 слов, запрет общего ранжирования blockers и пропуск проверок, покрываемых tooling. сохраняет собственную полную Thermo-Nuclear рубрику, реальную проверку callers, ограничения доступа и полномочий, общий дедуплицированный список blockers. Нового skill или runtime-механизма нет. PR-материалы Dex Horthy / HumanLayer не заимствованы.

Пакет имеет смешанное происхождение: этот MIT notice не перелицензирует существующий материал cursor/plugins; его attribution и исходная оговорка о лицензии сохранены в корневом пакете и прежнем provenance.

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
