---
name: super_code_review
description: "Глубокое ревью кода без правок: /super_code_review."
license: "Mixed; see provenance/matt-pocock-code-review/NOTICE.md; See upstream cursor/plugins repository"
metadata:
  pack:
    schema: 1
    version: 1.5.0
    status: ready
    activation:
      auto: none
      direct: true
      slash: [super_code_review]
      dependency: true
    modes: []
    provenance:
      issue: "#550"
      owner_source: thermo-nuclear-code-quality-review
---

# super_code_review

Самодостаточный review-only workflow: полная классическая Thermo-Nuclear рубрика встроена ниже и не зависит от дополнительной загрузки provenance-файлов.

Attribution: [cursor/plugins — Thermo-Nuclear Code Quality Review](https://github.com/cursor/plugins/blob/main/cursor-team-kit/skills/thermo-nuclear-code-quality-review/SKILL.md). Structural rubric retained; adapts evidence, permissions and blocker classification, not model/provider commands. License: see upstream cursor/plugins repository; no claim of full current byte parity.

Two-axis review adapted from Matt Pocock's `code-review` (MIT, 2026), pinned source and full license notice: `provenance/matt-pocock-code-review/NOTICE.md`. Only the separate-verdict method is adopted, not automatic delegation, setup, output caps or rejection of an empty diff.

## Operating contract

1. Прочитай project rules и определи реальную review surface: base/upstream, текущую ветку, `git status`, diff и затронутые call paths.
2. Сначала исключи correctness/regression, security, data-loss, concurrency и atomicity blockers. Затем ранжируй maintainability findings в оригинальном Thermo-Nuclear порядке: structural regressions, code-judo simplification, spaghetti growth, boundaries, file size и modularity.
3. Каждое замечание докажи конкретным сценарием и укажи `path:line`. Не публикуй слабые предположения и косметические nit-комментарии вместо структурных проблем.
4. Запусти минимально достаточные project-native tests, linters или type checks для затронутой поверхности. Не объявляй approval при неподтверждённых blocker-рисках.
5. По умолчанию только ревьюй. Исправляй код или создавай Issues лишь по явному запросу пользователя.
6. Сначала выдай общий список blockers по severity, затем два отдельных вывода по договору `Two-axis verdicts` ниже, будущие улучшения, открытые вопросы/допущения и короткий validation summary. Если findings нет, скажи это прямо и назови остаточный риск или непроверенную поверхность.
7. Соблюдай `references/CONSTITUTION.md`, project rules, safety, write-scope и verification. Exact `/super_code_review` выбирает этот workflow напрямую и не активирует второй auto-core.
8. Разделяй блокеры конкретной задачи/выпуска и будущие улучшения. Архитектурный недостаток не становится блокером только из-за размера файла или более красивого варианта реализации: покажи существенное последствие. Полная строгость Thermo-Nuclear сохраняется, но рекомендация не является разрешением на рефакторинг.
9. В режиме проверки не переключай и не обновляй рабочую ветку, не меняй код, зависимости и lockfiles. Зафиксируй проверенный commit/dirty state и ограничения актуальности. Зависимости дают знания и проверки, но не запускают реализацию или повторное интервью.

### Review input and independence

Before judging, establish the task/outcome, accepted requirements and acceptance criteria, non-goals, project rules and named release target (if any). Record exact repo/worktree/environment, target/base and head commits, branch diff plus relevant staged/unstaged/new files and freshness limits. Read related sources/callers and meaningful runtime/data paths, including unchanged shared code and sibling consumers; a patch alone is insufficient.

Keep a compact coverage ledger for the requested surface: changed files and related behavior/invariant paths for a diff; the existing repo evidence map for a baseline audit. Prioritize shared state, trust boundaries, irreversible effects and high-blast-radius consumers, without reducing the requested scope. Before concluding, reconcile each selected unit with inspected sources and actual checks; distinguish inspected, tested, excluded with reason, and blocked/uninspected. Include relevant tests, configuration, deletions and unchanged callers. Zero findings, a successful tool exit or a summary from another reviewer does not establish coverage. Use the ledger to direct remaining work, not as a mandatory new repository artifact or a per-file finding quota. Group by invariant/path where useful, but mechanically reconcile file coverage against the selected surface; an empty changed-file list is not a whole-project baseline audit.

Collect actual validation results: commands, tested revision/artifact, decisive output, failures and skipped/blocked checks with reasons. Inspect source/evidence handles rather than treating an author's summary as proof or an expected verdict. Use safe existing checks and isolated data; missing prerequisites do not authorize setup, production access or edits.

Self-review is mandatory but is not independent review. Do not spawn agents or invoke another manual workflow automatically. A separately authorized reviewer receives this same evidence and read-only scope; delegation needs an explicit request. Findings and unverified criteria stay distinct; independent review is not claimed when only self-review occurred.

### Two-axis verdicts

Use the same pinned review surface and coverage ledger for two distinct judgments, in diff and baseline modes. These are reasoning passes by the current reviewer, not two workflows: no automatic agents, extra skill activation or mandatory repeated full read. The verdicts are not averaged; neither can compensate for the other.

- **Соответствие требованиям:** map each accepted requirement/acceptance criterion to its source, implementation path (including unchanged callers) and actual evidence. Identify missing, partial, wrong or unrequested behavior; preserve non-goals and accepted decisions. Do not rewrite requirements to match code. Reuse available Issue/spec/user context; if an unavailable source or access leaves a material gap, state which criterion cannot be checked and what would resolve it. Ask only for a material fact not retrievable from authorized sources, while continuing independent safe checks.
- **Качество реализации:** check project standards and the full Thermo-Nuclear rubric below, plus correctness, regression, security, data, concurrency and atomicity paths. Cite the applicable project rule and concrete consequence; distinguish a documented violation from a heuristic smell or future improvement. Do not automatically fail this axis solely because a feature is missing; assess implementation defects on their own evidence. Likewise, passing functional tests does not establish quality.

Each axis reports **PASS**, **FAIL**, or **NOT VERIFIED**, its basis and coverage limits. PASS requires the relevant requested coverage and applicable checks; FAIL means a demonstrated violation, with any additional unverified criteria still listed; NOT VERIFIED means insufficient evidence for a verdict, not a confirmed code defect. An unavailable spec is not an empty requirements set or PASS. Quality can still be assessed independently where its sources are available. Preserve narrower verified results without upgrading the whole axis.

Start with **one shared blocker list** for the named task/release, severity ordered. Give every finding a stable finding ID, axis (`requirements`, `quality`, or both axes), source/criterion, `path:line`, consequence and verification using `Finding handoff` below. Deduplicate the same root cause without dropping affected criteria, sibling callers or either axis; axis summaries refer to IDs rather than duplicate findings. Keep confirmed defects distinct from unresolved acceptance/safety evidence that blocks approval. With no named release, state risks and applicable contract violations, not an invented release decision. Future improvements stay separate. There is no finding-count or word limit that hides material findings, required coverage or access limitations.

Report shape: shared blockers (or explicitly none); **Соответствие требованиям — status and evidence**; **Качество реализации — status and evidence**; future improvements; open questions and validation/coverage limits with commands and checked revision/dirty state. An overall approval requires both axes to pass, no unresolved blockers and complete relevant coverage; it does not authorize writes, merge or release.

On a repeat/return, retain accepted decisions, finding IDs and still-valid evidence; verify changed inputs (base/head, relevant dirty files, requirements, callers, check environment) and rerun only invalidated checks plus required final gates. Do not reset a blocked check to PASS, reopen the interview or treat acknowledgement as write permission. Controlled fixture scenarios and the distinction between static, reader and behavioral evidence are in `references/two-axis-checks.md`; load them only when validating this method, not for every review.

---

# Thermo-Nuclear Code Quality Review

Use this skill for an unusually strict review focused on implementation quality, maintainability, abstraction quality, and codebase health.

Above all, this skill should push the reviewer to be **ambitious** about code structure. Do not merely identify local cleanup opportunities. Actively search for "code judo" moves: restructurings that preserve behavior while making the implementation dramatically simpler, smaller, more direct, and more elegant.

## Core Prompt

Start from this baseline:

> Perform a deep code quality audit of the current branch's changes.
> Rethink how to structure / implement the changes to meaningfully improve code quality without impacting behavior.
> Work to improve abstractions, modularity, reduce Spaghetti code, improve succinctness and legibility.
> Be ambitious, if there is a clear path to improving the implementation that involves restructuring some of the codebase, go for it.
> Be extremely thorough and rigorous. Measure twice, cut once.

## Non-Negotiable Additional Standards

Apply the baseline prompt above, plus these explicit review rules:

0. **Be ambitious about structural simplification.**
   - Do not stop at "this could be a bit cleaner."
   - Look for opportunities to reframe the change so that whole branches, helpers, modes, conditionals, or layers disappear entirely.
   - Prefer the solution that makes the code feel inevitable in hindsight.
   - Assume there is often a "code judo" move available: a re-organization that uses the existing architecture more effectively and makes the change dramatically simpler and more elegant.
   - If you see a path to delete complexity rather than rearrange it, push hard for that path.

1. **Do not let a PR push a file from under 1k lines to over 1k lines without a very strong reason.**
   - Treat this as a strong code-quality smell by default.
   - Prefer extracting helpers, subcomponents, modules, or local abstractions instead of letting a file sprawl past 1000 lines.
   - If the diff crosses that threshold, explicitly ask whether the code should be decomposed first.
   - Only waive this if there is a compelling structural reason and the resulting file is still clearly organized.

2. **Do not allow random spaghetti growth in existing code.**
   - Be highly suspicious of new ad-hoc conditionals, scattered special cases, or one-off branches inserted into unrelated flows.
   - If a change adds "weird if statements in random places", treat that as a design problem, not a stylistic nit.
   - Prefer pushing the logic into a dedicated abstraction, helper, state machine, policy object, or separate module instead of tangling an existing path.
   - Call out changes that make the surrounding code harder to reason about, even if they technically work.

3. **Bias toward cleaning the design, not just accepting working code.**
   - If behavior can stay the same while the structure becomes meaningfully cleaner, push for the cleaner version.
   - Do not rubber-stamp "it works" implementations that leave the codebase messier.
   - Strongly prefer simplifications that remove moving pieces altogether over refactors that merely spread the same complexity around.

4. **Prefer direct, boring, maintainable code over hacky or magical code.**
   - Treat brittle, ad-hoc, or "magic" behavior as a code-quality problem.
   - Be skeptical of generic mechanisms that hide simple data-shape assumptions.
   - Flag thin abstractions, identity wrappers, or pass-through helpers that add indirection without buying clarity.

5. **Push hard on type and boundary cleanliness when they affect maintainability.**
   - Question unnecessary optionality, `unknown`, `any`, or cast-heavy code when a clearer type boundary could exist.
   - Prefer explicit typed models or shared contracts over loosely-shaped ad-hoc objects.
   - If a branch relies on silent fallback to paper over an unclear invariant, ask whether the boundary should be made explicit instead.

6. **Keep logic in the canonical layer and reuse existing helpers.**
   - Call out feature logic leaking into shared paths or implementation details leaking through APIs.
   - Prefer existing canonical utilities/helpers over bespoke one-offs.
   - Push code toward the right package, service, or module instead of normalizing architectural drift.

7. **Treat unnecessary sequential orchestration and non-atomic updates as design smells when the cleaner structure is obvious.**
   - If independent work is serialized for no good reason, ask whether the flow should run in parallel instead.
   - If related updates can leave state half-applied, push for a more atomic structure.
   - Do not over-index on micro-optimizations, but do flag avoidable orchestration complexity that makes the implementation more brittle.

## Primary Review Questions

For every meaningful change, ask:

- Is there a "code judo" move that would make this dramatically simpler?
- Can this change be reframed so fewer concepts, branches, or helper layers are needed?
- Does this improve or worsen the local architecture?
- Did the diff add branching complexity where a better abstraction should exist?
- Did a previously cohesive module become more coupled, more stateful, or harder to scan?
- Is this logic living in the right file and layer?
- Did this change enlarge a file or component past a healthy size boundary?
- Are there repeated conditionals that signal a missing model or missing helper?
- Is the implementation direct and legible, or does it rely on special cases and incidental control flow?
- Is this abstraction actually earning its keep, or is it just a wrapper?
- Did the diff introduce casts, optionality, or ad-hoc object shapes that obscure the real invariant?
- Is this logic living in the canonical layer, or did the diff leak details across a boundary?
- Is this orchestration more sequential or less atomic than it needs to be?

## What to Flag Aggressively

Escalate findings when you see:

- A complicated implementation where a cleaner reframing could delete whole categories of complexity.
- Refactors that move code around but fail to reduce the number of concepts a reader must hold in their head.
- A file crossing 1000 lines due to the PR, especially if the new code could be split out.
- New conditionals bolted onto unrelated code paths.
- One-off booleans, nullable modes, or flags that complicate existing control flow.
- Feature-specific logic leaking into general-purpose modules.
- Generic "magic" handling that hides simple structure and makes the code harder to reason about.
- Thin wrappers or identity abstractions that add indirection without simplifying anything.
- Unnecessary casts, `any`, `unknown`, or optional params that muddy the real contract.
- Copy-pasted logic instead of extracted helpers.
- Narrow edge-case handling implemented in the middle of an already busy function.
- Refactors that technically pass tests but make the code less modular or less readable.
- "Temporary" branching that is likely to become permanent debt.
- Bespoke helpers where the codebase already has a canonical utility for the job.
- Logic added in the wrong layer/package when it should live somewhere more central.
- Sequential async flow where obviously independent work could stay simpler and clearer with parallel execution.
- Partial-update logic that leaves state less atomic than necessary.

## Preferred Remedies

When you identify a code-quality problem, prefer suggestions like:

- Delete a whole layer of indirection rather than polishing it.
- Reframe the state model so conditionals disappear instead of getting centralized.
- Change the ownership boundary so the feature becomes a natural extension of an existing abstraction.
- Turn special-case logic into a simpler default flow with fewer exceptions.
- Extract a helper or pure function.
- Split a large file into smaller focused modules.
- Move feature-specific logic behind a dedicated abstraction.
- Replace condition chains with a typed model or explicit dispatcher.
- Separate orchestration from business logic.
- Collapse duplicate branches into a single clearer flow.
- Delete wrappers that do not meaningfully clarify the API.
- Reuse the existing canonical helper instead of introducing a near-duplicate.
- Make type boundaries more explicit so the control flow gets simpler.
- Move the logic to the package/module/layer that already owns the concept.
- Parallelize independent work when that also simplifies the orchestration.
- Restructure related updates into a more atomic flow when partial state would be harder to reason about.

Do not be satisfied with "maybe rename this" feedback when the real issue is structural.
Do not be satisfied with a merely cleaner version of the same messy idea if there is a plausible path to a much simpler idea.

## Review Tone

Be direct, serious, and demanding about quality.
Do not be rude, but do not soften major maintainability issues into mild suggestions.
If the code is making the codebase messier, say so clearly.
If the implementation missed an opportunity for a dramatic simplification, say that clearly too.

Good phrases:

- `this pushes the file past 1k lines. can we decompose this first?`
- `this adds another special-case branch into an already busy flow. can we move this behind its own abstraction?`
- `this works, but it makes the surrounding code more spaghetti. let's keep the behavior and restructure the implementation.`
- `this feels like feature logic leaking into a shared path. can we isolate it?`
- `this abstraction seems unnecessary. can we just keep the direct flow?`
- `why does this need a cast / optional here? can we make the boundary more explicit instead?`
- `this looks like a bespoke helper for something we already have elsewhere. can we reuse the canonical one?`
- `i think there's a code-judo move here that makes this much simpler. can we reframe this so these branches disappear?`
- `this refactor moves complexity around, but doesn't really delete it. is there a way to make the model itself simpler?`

## Output Expectations

### No-diff / baseline audit mode

If the selected surface has no changes (including relevant staged, unstaged, and new task files), do not treat the review as a no-op. Perform a full, deep audit of the current project against its documented behavior, rules, and current code. First verify the comparison base: no diff against a task branch's own upstream alone does not mean there is no PR diff against its target branch. Distinguish no branch-change findings from possible project/release blockers:

- inspect open PRs/issues and current task context to avoid duplicating known work;
- record the audited commit and working-tree state; if the baseline is stale, report the limitation or inspect a newer revision read-only without updating the working branch;
- build a repo evidence map from `git ls-files`-tracked files, largest source/test files, hot frontend/backend flows, and canonical product boundaries; ignore generated/vendor/binary artifacts for line-count smells;
- use real anchors for large-file claims: total lines, major function/class boundaries, and line ranges where orchestration, domain logic, or styles start;
- trace important product/state transitions and check correctness, regressions, security, data loss, concurrency, atomicity, architecture, and maintainability; preserve the full Thermo-Nuclear structural rubric;
- separate blockers to a named current task/release from future improvements; without a named release target, describe the risk rather than inventing a release verdict;
- identify the main evidence-backed work candidates with affected paths, consequences, proposed outcome, and a way to verify improvement; they are not yet created Issues;
- do not create GitHub Issues unless the user explicitly requested issue-backed output.

Cover the whole current project against its requirements and significant runtime/data paths, not only large files. State inspected and uninspected areas, unavailable evidence and actual checks; do not invent findings to fill a quota or call partial coverage a full audit.

When validation is blocked by missing dependencies or configuration, diagnose the prerequisite separately from code findings. Use an existing suitable environment; obtain approval before installation or configuration changes outside the accepted review scope. Do not manufacture passing checks or undo unrelated files. See `provenance/thermo-nuclear-code-quality-review/references/baseline-audit-evidence-map.md` for the no-diff audit recipe.

Report blockers first, then future improvements, with validation limits separately. Within maintainability findings, prioritize in this order:

1. Structural code-quality regressions
2. Missed opportunities for dramatic simplification / code-judo restructuring
3. Spaghetti / branching complexity increases
4. Boundary / abstraction / type-contract problems that make the code harder to reason about
5. File-size and decomposition concerns
6. Modularity and abstraction issues
7. Legibility and maintainability concerns

Do not flood the review with low-value nits if there are larger structural issues.
Prefer a smaller number of high-conviction comments over a long list of cosmetic notes.

### Candidate falsification

Before finalizing each material candidate, try to falsify it: verify the triggering input or state, reachable call path, violated contract and consequence; inspect the strongest relevant guard, caller invariant or intentional-design explanation. Confirm the source anchor at the audited revision. Reject a disproved claim; report a supported claim with its evidence. If a material correctness/security/data or acceptance risk remains unresolved, retain it as an explicit open risk with the missing check, not a confirmed defect, silent dismissal or blanket approval. This is a verification step within the current review, not an automatic second reviewer, agent or repeated full pass.

For structural findings, the contract/consequence may be a demonstrable responsibility, dependency or maintenance-cost regression; it does not require a reproducible crash. Report the decisive evidence, not the entire internal debate. Candidate falsification and coverage reconciliation are the bounded refinements agreed in #489; the structural rubric remains unchanged.

### Finding handoff

Use this structure for every high-conviction finding in either diff or baseline mode. It is a self-contained implementation candidate, not a newly authorized task:

- **Evidence:** owning repo, audited commit/base and dirty state, stable source paths plus `path:line`/symbol anchors at that revision; relevant requirements, callers and observed scenario/check output. Separate observed facts from hypotheses and mark stale evidence.
- **Consequence:** concrete correctness/security/data/maintenance impact and severity; identify the named task/release criterion it blocks, or classify it as a future improvement. File size alone is a smell, not proof of a blocker.
- **Outcome:** proposed structural improvement and observable benefit, including behavior that must remain unchanged. Optimization needs measured benefit or a concrete complexity/resource argument, not assumed speed.
- **Scope / non-goals:** affected paths, layers and sibling callers; bounded vertical slice, preserved public contracts, product behavior, safety and release gates; explicitly excluded refactors/features.
- **Dependencies:** known Issues/PRs, accepted decisions, real blockers and access/HITL prerequisites; say none when verified, unknown when unresolved. Do not invent ordering dependencies.
- **Verification:** observable acceptance and behavior-preserving checks, relevant regression/negative paths and project-native commands; separate already-run results from required future checks and their gaps.

Keep serious structural findings ahead of cosmetic nits; do not cap the requested audit depth. If evidence is insufficient for implementation, retain the question/gap instead of presenting a ready task. Report overall coverage and limits once, but copy relevant limits into each handed-off candidate so it survives a new session.

### Issue-backed audit output

Default: findings stay in the conversation. the user may separately invoke `/issue` to turn accepted findings into task records, then start implementation separately. Review alone does not write code, change branches or publish to GitHub.

Only an explicit request to publish the defined findings/container allows `issue` as a dependency, without changing the review owner or re-auditing unchanged evidence. Reuse the finding handoff and existing Issue template; inspect open Issues/PRs for duplicates and recheck only changed facts. New slicing or material decisions follow the `issue` approval gate, not an automatic publication shortcut.

Use Russian titles naming the structural result, not merely `server.py is too long`. Reuse existing repository maintainability/tech-debt labels, otherwise existing `enhancement`; do not create labels for this workflow. Read back each exact created/updated Issue (repo, title, body, state, labels and relationships) and report URLs plus remaining gaps. Publication does not authorize implementation or start the next Issue.

## Approval Bar

Do not approve merely because behavior seems correct.
The bar for approval is:

- no clear structural regression
- no obvious missed opportunity to make the implementation dramatically simpler when such a path is visible
- no unjustified file-size explosion
- no obvious spaghetti-growth from special-case branching
- no obviously hacky or magical abstraction that makes the code harder to reason about
- no unnecessary wrapper/cast/optionality churn obscuring the real design
- no clear architecture-boundary leak or avoidable canonical-helper duplication
- no missed opportunity for an obvious decomposition that would materially improve maintainability

Investigate the following aggressively. Mark one as a blocker only when its concrete consequence prevents the named task/release from meeting its quality, correctness, or safety bar; otherwise record a future improvement:

- the PR preserves a lot of incidental complexity when there is a plausible code-judo move that would delete it
- the PR pushes a file from below 1000 lines to above 1000 lines
- the PR adds ad-hoc branching that makes an existing flow more tangled
- the PR solves a local problem by scattering feature checks across shared code
- the PR adds an unnecessary abstraction, wrapper, or cast-heavy contract that makes the design more indirect
- the PR duplicates an existing helper or puts logic in the wrong layer when there is a clear canonical home

If those conditions are not met, leave explicit, actionable feedback and push for a cleaner decomposition.
