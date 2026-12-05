"""Export the public subset of private agent skills into this repo.

Usage: python3 export.py /path/to/private/Skills

Copies the selected skills, drops project-specific files, rewrites personal
references to neutral wording, then fails if any private marker survives or a
relative Markdown link points to a file that was not exported.
"""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "skills"

SKILLS = [
    "grill", "spec", "issue", "triage", "team", "taskfinish", "handoff-create",
    "domain-modeling", "arch-review", "super_code_review", "prototype",
    "workflow-design", "questionnaire", "checktext", "hermes-council",
]

# Project-specific case files (named products, clients, private dogfooding).
EXCLUDE = [
    "__pycache__", ".DS_Store", "*.pyc",
    "grill/provenance/grilling/references/prazdnik-*",
    "grill/provenance/grilling/references/finance-*",
    "grill/provenance/grilling/references/financial-inbox-*",
    "grill/provenance/grilling/references/dogfood-*",
]

TEXT_SUFFIXES = {".md", ".py", ".html", ".json", ".yaml", ".yml", ".txt", ""}

# Ordered: specific phrases first, generic word forms last.
REWRITES = [
    (r"^.*(?:prazdnik|finance-dogfood|financial-inbox|dogfood-readiness)-[\w-]*\.md.*\n?", ""),
    (r"(?s)\n## Prazdnik/Memento onboarding pitfall.*\Z", "\n"),
    (r"^.*GERDA2\.0 #.*$", "Адаптация для личного пакета skills автора; upstream и лицензия указаны ниже."),
    (r"^`Assistant Departments/text`.*$", "Часть методов перенесена из личного редакторского пакета автора; его голосовой профиль в этот пакет не входит."),
    (r"Finance, Мементо или другим пользовательским продуктом", "реальным пользовательским продуктом"),
    (r"metadata\.gerda\b", "metadata.pack"),
    (r"^(\s*)gerda:", r"\1pack:"),
    (r"\bYakov\b", "the user"),
    (r"the financial-inbox (#\d+)", r"a product \1"),
    (r"financial-inbox", "a product"),
    (r"Хабом", "базой знаний"),
    (r"\[([^\]]*)\]\(https://github\.com/MilevskyYakov/GERDA2\.0/[^)]*\)", r"\1"),
    (r"https://github\.com/MilevskyYakov/GERDA2\.0\S*", "(internal issue)"),
    (r"`?~/HQ/Я/Саморазвитие/Публичность/Голос Якова\.md`?", "файл голоса автора, если он есть"),
    (r"\(Хаб: Я/Саморазвитие/Публичность/Голос Якова\.md\)", "(файл голоса автора, если он есть)"),
    (r"\(`Я/Саморазвитие/Публичность/Голос Якова\.md`\)", "(файл голоса автора, если он есть)"),
    (r'"\$HOME/HQ/_Система/Skills/', '"skills/'),
    (r"Голос Якова", "Голос автора"),
    (r"голос Якова", "голос автора"),
    (r"skills GERDA", "skills"),
    (r"GERDA operating contract", "Operating contract"),
    (r"под GERDA ", ""),
    (r"текущий GERDA процесс", "текущий процесс"),
    (r"\bGERDA\b ?", ""),
    (r"(^|[.!?]\s+|^\s*[-*]\s+|\*\*|\|\s*)Яковом", r"\1Пользователем"),
    (r"(^|[.!?]\s+|^\s*[-*]\s+|\*\*|\|\s*)Якова", r"\1Пользователя"),
    (r"(^|[.!?]\s+|^\s*[-*]\s+|\*\*|\|\s*)Якову", r"\1Пользователю"),
    (r"(^|[.!?]\s+|^\s*[-*]\s+|\*\*|\|\s*)Яков\b", r"\1Пользователь"),
    (r"Яковом", "пользователем"),
    (r"Якова", "пользователя"),
    (r"Якову", "пользователю"),
    (r"Яков\b", "пользователь"),
    (r"(^#+ )Хаб\b", r"\1База знаний"),
    (r"\b([Вв]) Хаб\b", r"\1 базу знаний"),
    (r"Хабе", "базе знаний"),
    (r"Хаба", "базы знаний"),
    (r"Хабу", "базе знаний"),
    (r"Хаб\b", "база знаний"),
]

DENY = re.compile(
    r"/Users/|milevsky|MilevskyYakov/GERDA|Яков|kAIros|kairos|Примекс|Primex|ViZi|Писар|Pisar|"
    r"\bБоб|Boby|finbean|Мементо|FinanceAPP|GERDA|Tasca|Таска|Хаб|~/HQ|HQ/_|Content Desk|"
    r"Праздник|prazdnik|Memento|\bYakov|text-department|financial-inbox|@gmail|mail\.ru|t\.me/|\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b",
    re.IGNORECASE,
)
DENY_ALLOW = {"127.0.0.1"}
EXAMPLE_LINKS = {"./ordering/GLOSSARY.md", "./billing/GLOSSARY.md", "./fulfillment/GLOSSARY.md"}
LINK = re.compile(r"\]\(([^)#\s]+)(#[^)]*)?\)")


def excluded(rel: Path) -> bool:
    return any(rel.match(p) or p in rel.parts for p in EXCLUDE)


def copy_skill(src_root: Path, name: str) -> None:
    for src in sorted((src_root / name).rglob("*")):
        rel = src.relative_to(src_root)
        if src.is_dir() or excluded(rel):
            continue
        dst = OUT / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.suffix in TEXT_SUFFIXES:
            dst.write_text(rewrite(src.read_text(encoding="utf-8")), encoding="utf-8")
        else:
            shutil.copy2(src, dst)


def english_hub(line: str) -> str:
    """In an English line the Russian word for the vault becomes 'knowledge base'."""
    if not re.search(r"[А-Яа-яЁё]", re.sub(r"Хаб\w*", "", line)):
        return re.sub(r"Хаб\w*", "knowledge base", line)
    return line


def rewrite(text: str) -> str:
    text = "\n".join(english_hub(line) for line in text.split("\n"))
    for pattern, repl in REWRITES:
        text = re.sub(pattern, repl, text, flags=re.MULTILINE)
    return text


def leaks() -> list[str]:
    found = []
    for f in sorted(OUT.rglob("*")):
        if f.is_file() and f.suffix in TEXT_SUFFIXES:
            for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                hits = {m.group(0) for m in DENY.finditer(line)} - DENY_ALLOW
                if hits:
                    found.append(f"{f.relative_to(ROOT)}:{i}: {sorted(hits)}")
    return found


def broken_links() -> list[str]:
    found = []
    for f in sorted(OUT.rglob("*.md")):
        for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for m in LINK.finditer(line):
                target = m.group(1)
                if "://" in target or target.startswith("mailto:") or target in EXAMPLE_LINKS:
                    continue
                if not (f.parent / target).resolve().exists():
                    found.append(f"{f.relative_to(ROOT)}:{i}: {target}")
    return found


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src_root = Path(sys.argv[1]).expanduser().resolve()
    missing = [s for s in SKILLS if not (src_root / s / "SKILL.md").is_file()]
    if missing:
        sys.exit(f"Missing skills in {src_root}: {missing}")
    shutil.rmtree(OUT, ignore_errors=True)
    for name in SKILLS:
        copy_skill(src_root, name)
    problems = [("private marker", leaks()), ("broken link", broken_links())]
    for kind, items in problems:
        for item in items:
            print(f"{kind}: {item}")
    if any(items for _, items in problems):
        sys.exit("Export blocked: fix the rules above before publishing.")
    print(f"Exported {len(SKILLS)} skills, {sum(1 for p in OUT.rglob('*') if p.is_file())} files. Clean.")


if __name__ == "__main__":
    main()
