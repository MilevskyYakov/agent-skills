#!/usr/bin/env python3
"""Render an evidence-led review as offline HTML; never inspect or edit source."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from html import escape
import json
from pathlib import Path
from string import Template
import tempfile

PACKAGE = Path(__file__).resolve().parents[1]
STRENGTHS = ("Убедительно", "Стоит исследовать", "Гипотеза")


def text(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field}: expected non-empty text")
    return escape(value)


def items(value, field, *, allow_empty=False):
    if not isinstance(value, list) or (not value and not allow_empty):
        raise ValueError(f"{field}: expected list")
    return "".join(f"<li>{text(item, field)}</li>" for item in value)


def flow(paths):
    if not isinstance(paths, list) or not paths:
        raise ValueError("flow: expected non-empty list of paths")
    return '<div class="flows">' + "".join(
        '<ol class="flow" aria-label="Последовательность вызовов">'
        + items(path, "flow step") + '</ol>' for path in paths
    ) + '</div>'


def render(data):
    """All report text is untrusted data, not HTML, URLs, scripts or commands."""
    if not isinstance(data, dict):
        raise ValueError("report: expected object")
    required = ("title", "scope", "revision", "recommendation")
    values = {key: text(data.get(key), key) for key in required}
    for key in ("coverage", "decisions", "gaps"):
        values[key] = items(data.get(key), key)
    candidates = data.get("candidates")
    if not isinstance(candidates, list):
        raise ValueError("candidates: expected list (empty is allowed)")
    cards = []
    links = []
    for index, candidate in enumerate(candidates, 1):
        if not isinstance(candidate, dict):
            raise ValueError("candidate: expected object")
        title = text(candidate.get("title"), "candidate title")
        strength = candidate.get("strength")
        if strength not in STRENGTHS:
            raise ValueError("strength: unsupported recommendation")
        problem = text(candidate.get("problem"), "problem")
        baseline = text(candidate.get("baseline"), "baseline")
        evidence = items(candidate.get("evidence"), "evidence")
        callers = items(candidate.get("callers"), "callers")
        before = flow(candidate.get("before"))
        options = candidate.get("options")
        if not isinstance(options, list) or not options:
            raise ValueError("options: expected non-empty list")
        alternatives = []
        for option in options:
            if not isinstance(option, dict):
                raise ValueError("option: expected object")
            fields = {key: text(option.get(key), key)
                      for key in ("title", "benefit", "risk", "check")}
            alternatives.append(
                '<section class="option"><p class="eyebrow">После · предложение, не реализовано</p>'
                f'<h4>{fields["title"]}</h4>{flow(option.get("flow"))}'
                '<dl>' + ''.join(f'<dt>{label}</dt><dd>{fields[key]}</dd>' for key, label in
                                  (("benefit", "Польза"), ("risk", "Цена и риск"), ("check", "Проверка при реализации")))
                + '</dl></section>'
            )
        links.append(f'<li><a href="#candidate-{index}">{title}</a></li>')
        cards.append(
            f'<article id="candidate-{index}"><header><p class="eyebrow">Кандидат {index} · {escape(strength)}</p>'
            f'<h2>{title}</h2></header><p class="problem">{problem}</p>'
            f'<div class="before"><h3>До · наблюдаемый путь</h3>{before}</div>'
            f'<div class="baseline"><h3>Оставить как есть</h3><p>{baseline}</p></div>'
            f'<div class="options">{"".join(alternatives)}</div>'
            f'<details><summary>Доказательства и callers</summary><h3>Sources и проверки</h3><ul>{evidence}</ul>'
            f'<h3>Входы и связанные пути</h3><ul>{callers}</ul></details></article>'
        )
    values.update(cards="".join(cards) or '<p class="baseline">Подтверждённых кандидатов нет. Это не доказательство отсутствия проблем за пределами охвата.</p>',
                  links="".join(links), count=str(len(candidates)),
                  generated=datetime.now(timezone.utc).isoformat(timespec="seconds"))
    return Template((PACKAGE / "templates/report.html").read_text(encoding="utf-8")).substitute(values)


def write_report(data):
    # Validate and render before allocating an output: invalid input leaves no report.
    document = render(data)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", prefix="architecture-review-",
                                     suffix=".html", delete=False) as handle:
        handle.write(document)
        return Path(handle.name).resolve()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Approved local JSON; all fields are plain text")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        print(write_report(data))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Report not created: {exc}\n")


if __name__ == "__main__":
    main()
