# Конституция переносимых skills

**Резюме:** универсальные инварианты активации и исполнения, обязательные для всех package и platform adapters.
**Источники:** GitHub issue #85; Agent Skills specification; официальные docs Hermes, Codex и Claude Code.
**Обновлено:** 2026-07-11

## Инварианты

1. На один пользовательский запрос автоматически выбирается не более одного `auto: core` package.
2. Точная ручная команда имеет приоритет над автоматическим routing.
3. Если intent неясен, runtime задаёт короткий вопрос или предлагает подходящую ручную команду; он не угадывает core.
4. Capability, tool или adapter не выбирает основной intent и не становится вторым core.
5. Ручной запуск не отменяет safety, prerequisites, write-scope и verification.
6. Platform adapter сохраняет смысл package. Нативный gap обозначается явно и не маскируется изменённой семантикой.
7. Telemetry и generated catalog не содержат prompt-тексты, персональные данные, credentials или secrets.
8. В package ровно один активный корневой `SKILL.md`; исторический оригинал хранится как `SOURCE_SKILL.md`.
9. Mode является внутренней веткой одного пользовательского результата. Самостоятельный результат или независимый lifecycle получает отдельный top-level package.
10. Canonical frontmatter — источник истины. Adapter projection проверяется против него и не редактируется как независимый workflow.

## Граница constitution

Constitution не содержит workflow-логику `hub`, `dev`, `research` и других package, CLI конкретной платформы, project-specific правила или пользовательский контекст базы знаний. Это остаётся в package, project contract и минимальных provider adapters.

## Версии и rollback

- `metadata.pack.schema` версионирует contract.
- `metadata.pack.version` использует SemVer: breaking contract/workflow — major, совместимое расширение — minor, редакционная правка — patch.
- Package версионируются независимо.
- Generated `catalog.json` покрывает checksum каждого package-файла; rollback выполняется возвратом Git commit и повторной проверкой/sync.
- `status: dry-run` никогда не означает разрешение на live cutover.

## Связанные страницы

- [[_Система/Skills/README]]
- [[_Система/Skills/Skills v2 — fate map и manifest]]
