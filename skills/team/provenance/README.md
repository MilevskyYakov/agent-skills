# Происхождение team

Адаптация для личного пакета skills автора; upstream и лицензия указаны ниже.

Upstream: `mattpocock/skills`, commit `49dd158d1076134a641b33efb035946536778336`:

- [implement-spec/SKILL.md](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/engineering/implement-spec/SKILL.md): task graph/frontier, integration branch, isolated implementers, review/fix. Вход расширен с обязательных spec/tickets до обычного описания; итог расширен до проверенного merge/close.
- [chief-of-staff/SKILL.md](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/in-progress/chief-of-staff/SKILL.md): доступный координатор, фоновые исполнители и context pointers. Не перенесены требования делегировать всё, автоматически менять окружение, создавать расписания и считать одну сессию долговечной.
- `agents/openai.yaml` обоих источников просмотрены: только display metadata и запрет implicit invocation. Не копируются как runtime adapters Hermes.

Не перенесены upstream auto-reset, безусловный cleanup, автоматические агенты/merge/закрытие, новый setup или отдельные алиасы источников. Контекстные ссылки дополнены обязательным переносом нигде не записанных решений, полномочий и evidence.

Существующие `dev`, `issue`, `super_code_review`, `taskfinish` сохраняют собственные лицензии и атрибуции; здесь нет копии их workflow или PR-шаблонов. PR-evidence использует существующий `dev/provenance/github-dev-workflow/references/pr-evidence-rollback.md`, где сохранены Matt Pocock и Dex Horthy / HumanLayer; эта адаптация не объявляет смешанную библиотеку MIT целиком.

## Upstream license notice

MIT License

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
