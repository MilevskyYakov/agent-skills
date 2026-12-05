# Provenance: объединённая передача Hermes

Адаптация двух источников Matt Pocock в существующий `handoff-create`, без отдельного дублирующего skill. Решения: #462, раздел handoff, реализация и приёмка #542.

Закреплённая ревизия upstream: `49dd158d1076134a641b33efb035946536778336`.

- [skills/productivity/handoff/SKILL.md](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/productivity/handoff/SKILL.md): временный документ вне workspace, suggested skills, ссылки вместо повторов, удаление secrets/PII, фокус следующей сессии. Перенесено в существующие workflow и session template.
- [skills/in-progress/claude-handoff/SKILL.md](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/in-progress/claude-handoff/SKILL.md): подготовка плюс немедленный запуск свежего исполнителя. Перенесён пользовательский результат, но не внешний Claude CLI, его flags и `claude agents`.
- [Upstream LICENSE](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/LICENSE): полный MIT notice ниже. PR-методики и код HumanLayer здесь не заимствуются; смешанный owner целиком не объявляется MIT Matt Pocock.

Локальная адаптация: `/handoff-task` вместо занятого встроенного `/handoff`, native Hermes `--query-file`, явные полномочия/prepare-only, единственный владелец, одноразовый receipt, подтверждение native ID и отрицательные сценарии. `scripts/transfer.py` — локальная реализация протокола, не копия upstream launcher. Родительский process tool обеспечивает lifecycle; новой фоновой службы или чужого agent runtime нет.

Официальная документация: [CLI](https://hermes-agent.nousresearch.com/docs/user-guide/cli), [slash commands](https://hermes-agent.nousresearch.com/docs/reference/slash-commands). При prerequisite-разборе установлена ревизия Hermes `1abedcc04aea405d4cf6678ae8ebe082649be9f7`: `hermes_cli/commands.py:72` — встроенный `/handoff <platform>`; `cli.py:3231` — встроенный handler до bundles; `hermes_cli/cli_commands_mixin.py:1900` — `/bg` как daemon thread; `hermes_cli/main.py:1615` — чтение `--query-file`. Это source/CLI-help evidence, не live-приёмка и не обещание неизменности будущего runtime.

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
