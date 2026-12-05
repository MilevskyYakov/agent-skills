#!/usr/bin/env python3
"""Dependency-free mechanical checks for editorial Markdown."""

from __future__ import annotations

import argparse
import json
import re
import sys
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

DEFAULT_FORBIDDEN = (
    r"\bв современном мире\b",
    r"\bважно (?:понимать|отметить)\b",
    r"\bследует отметить\b",
    r"\bв заключени[еи]\b",
    r"\bдавайте (?:разбер[её]м|рассмотрим|погрузимся)\b",
    r"\bi hope this helps\b",
    r"\blet me know\b",
    r"\blet(?:'|’)s dive\b",
)
URL_RE = re.compile(r"https?://[^\s)>\]}]+")
WORD_RE = re.compile(r"[\wЁёА-Яа-я]+(?:[-'][\wЁёА-Яа-я]+)*", re.UNICODE)
INLINE_CODE_RE = re.compile(r"`[^`]*`")


@dataclass(frozen=True)
class Finding:
    rule: str
    line: int
    quote: str
    message: str


def parse_frontmatter(lines: list[str]) -> tuple[dict[str, str], set[int]]:
    if not lines or lines[0].strip() != "---":
        return {}, set()
    metadata: dict[str, str] = {}
    hidden = {1}
    for index, line in enumerate(lines[1:], start=2):
        hidden.add(index)
        if line.strip() == "---":
            return metadata, hidden
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*?)\s*$", line)
        if match:
            metadata[match.group(1)] = match.group(2).strip('"\'')
    return {}, set()


def visible_lines(lines: list[str], hidden: set[int]) -> list[tuple[int, str]]:
    visible: list[tuple[int, str]] = []
    in_fence = False
    for number, line in enumerate(lines, start=1):
        if number in hidden:
            continue
        if re.match(r"^\s*(```|~~~)", line):
            in_fence = not in_fence
            continue
        if not in_fence:
            visible.append((number, line))
    return visible


def grade(path: Path, args: argparse.Namespace) -> dict[str, Any]:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        raise ValueError(f"не удалось прочитать {path}: {error}") from error

    lines = text.splitlines()
    metadata, hidden = parse_frontmatter(lines)
    visible = visible_lines(lines, hidden)
    scannable = [(number, INLINE_CODE_RE.sub("", line)) for number, line in visible]
    body = "\n".join(line for _, line in scannable)
    # Conservative source-length gate: code and Markdown syntax still count.
    message_body = "".join(line for number, line in enumerate(text.splitlines(keepends=True), 1)
                           if number not in hidden)
    findings: list[Finding] = []

    for key in args.require_meta:
        if not metadata.get(key):
            findings.append(Finding("required-meta", 1, key, f"нет metadata `{key}`"))

    headings = [(number, line) for number, line in scannable if re.match(r"^#{1,6}\s+\S", line)]
    if args.require_heading and not headings:
        findings.append(Finding("heading", 1, "", "нет Markdown-заголовка"))

    words = WORD_RE.findall(re.sub(r"https?://\S+", "", body))
    if args.min_words is not None and len(words) < args.min_words:
        findings.append(Finding("min-words", 1, str(len(words)), f"слов меньше {args.min_words}"))
    if args.max_words is not None and len(words) > args.max_words:
        findings.append(Finding("max-words", 1, str(len(words)), f"слов больше {args.max_words}"))
    if args.max_chars is not None and len(message_body) > args.max_chars:
        findings.append(Finding("max-chars", 1, str(len(message_body)), f"символов больше {args.max_chars}"))

    urls = URL_RE.findall(body)
    if args.require_link and not urls:
        findings.append(Finding("link", 1, "", "нет http(s)-ссылки в тексте"))

    patterns = list(DEFAULT_FORBIDDEN) + args.forbid
    for pattern in patterns:
        try:
            regex = re.compile(pattern, re.IGNORECASE)
        except re.error as error:
            raise ValueError(f"неверный regex `{pattern}`: {error}") from error
        for number, line in scannable:
            for match in regex.finditer(line):
                findings.append(Finding("forbidden-pattern", number, match.group(0), pattern))

    result = {
        "status": "PASS" if not findings else "FAIL",
        "path": str(path),
        "metrics": {
            "words": len(words),
            "characters": len(message_body),
            "style_characters": len(body),
            "headings": len(headings),
            "links": len(urls),
        },
        "metadata": metadata,
        "findings": [asdict(finding) for finding in findings],
    }
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path)
    parser.add_argument("--min-words", type=int)
    parser.add_argument("--max-words", type=int)
    parser.add_argument("--max-chars", type=int)
    parser.add_argument("--require-heading", action="store_true")
    parser.add_argument("--require-link", action="store_true")
    parser.add_argument("--require-meta", action="append", default=[], metavar="KEY")
    parser.add_argument("--forbid", action="append", default=[], metavar="REGEX")
    parser.add_argument("--json", action="store_true", dest="as_json")
    parser.add_argument("--self-check", action="store_true")
    return parser


def print_result(result: dict[str, Any], as_json: bool) -> None:
    if as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    metrics = result["metrics"]
    print(f"{result['status']}: {result['path']}")
    print(
        f"words={metrics['words']} chars={metrics['characters']} "
        f"headings={metrics['headings']} links={metrics['links']}"
    )
    for finding in result["findings"]:
        print(f"line {finding['line']}: {finding['rule']}: {finding['quote']} ({finding['message']})")


def self_check(parser: argparse.ArgumentParser) -> int:
    fixtures = Path(__file__).resolve().parent / "fixtures"
    cases = (
        (fixtures / "pass.md", "PASS"),
        (fixtures / "fail.md", "FAIL"),
    )
    check_args = parser.parse_args(
        ["--require-heading", "--require-link", "--require-meta", "title", str(cases[0][0])]
    )
    passing = grade(cases[0][0], check_args)
    failing = grade(cases[1][0], check_args)
    assert passing["status"] == cases[0][1], passing
    assert failing["status"] == cases[1][1], failing
    assert any(item["line"] == 7 for item in failing["findings"] if item["rule"] == "forbidden-pattern")
    assert not any("В заключение" in item["quote"] for item in failing["findings"])
    with tempfile.TemporaryDirectory() as directory:
        sample = Path(directory) / "code.md"
        sample.write_text("Коротко.\n\n```python\n" + "x" * 5000 + "\n```\n", encoding="utf-8")
        limited = parser.parse_args([str(sample), "--max-chars", "4096"])
        result = grade(sample, limited)
        assert result["status"] == "FAIL", result
        assert result["metrics"]["characters"] == len(sample.read_text()), result
        assert result["metrics"]["style_characters"] < 4096, result
    print("PASS: self-check (passing/bad fixtures and code-inclusive message limit)")
    return 0


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if args.self_check:
        return self_check(parser)
    if args.path is None:
        parser.error("нужен path или --self-check")
    if any(value is not None and value < 0 for value in (args.min_words, args.max_words, args.max_chars)):
        parser.error("лимиты не могут быть отрицательными")
    try:
        result = grade(args.path, args)
    except ValueError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    print_result(result, args.as_json)
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
