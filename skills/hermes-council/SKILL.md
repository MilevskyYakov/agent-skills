---
name: hermes-council
description: "Несколько перспектив на решение: /sovetniki."
license: "Mixed; see provenance"
metadata:
  pack:
    schema: 1
    version: 1.0.2
    status: ready
    activation:
      auto: none
      direct: true
      slash: [sovetniki]
      dependency: true
    modes: []
    provenance:
      issue: "#86"
      owner_source: hermes-council
---

# hermes-council

Собирает несколько независимых перспектив и выдаёт одну практическую рекомендацию.

## Routing

Основной workflow: `provenance/hermes-council/SOURCE_SKILL.md`.

## Contract

Соблюдай `references/CONSTITUTION.md`, prerequisites, safety, write-scope и verification. Capability не меняет основной intent; no-match не угадывается.
