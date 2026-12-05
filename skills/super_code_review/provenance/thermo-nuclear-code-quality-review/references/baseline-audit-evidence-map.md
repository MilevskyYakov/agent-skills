# Baseline audit evidence map recipe

Use this reference when a thermo-nuclear review has no branch diff or when the user wants a repo-health audit instead of PR comments.

## Sequence

1. Re-check repo state with `git status --short --branch`, upstream, diffstat, open PRs, and open Issues.
2. Record the audited commit, working-tree state, comparison base, and freshness limits. Do not update/switch the working branch during review. If needed and accessible, inspect a newer revision read-only; otherwise report the stale baseline explicitly. Compare a PR to its target branch, not merely to its own upstream, and include relevant staged/unstaged/new task files before declaring no diff.
3. Build line-count evidence from tracked files, not a raw filesystem walk:
   - `git ls-files` for file inventory;
   - count text-ish tracked files;
   - exclude lockfiles, generated clients, binaries, screenshots, vendor/cache artifacts from smell judgment;
   - still mention generated/lock files separately if they dominate raw counts.
4. Identify hotspots by total lines and by internal anchors:
   - largest source/test files;
   - major classes/functions and their line spans;
   - where styles/route tables/service orchestration start;
   - imports that prove boundary coupling.
5. Read enough of each hotspot to make structural claims from real evidence, not filenames.
6. Map the whole current project to its requirements and significant runtime/data paths, then trace documented behavior and important state transitions as well as structure: correctness, security, data loss, concurrency, atomicity, and maintainability. Large-file hotspots are navigation, not the entire coverage. Keep findings high-conviction. Prefer structural moves that delete complexity over cosmetic cleanup; optimization requires measured benefit or a concrete complexity/resource argument.
7. Run relevant existing checks after inspection. Distinguish missing prerequisites from code defects; use an existing suitable environment or obtain permission for setup changes. Do not change code, dependencies, lockfiles, or unrelated files to make a review pass.

## Good final shape

- No branch-change findings when no diff exists; this is not blanket approval of the current project.
- Blockers to the named task/release, future improvements, and validation limits are clearly separated.
- Use the root [two-axis verdicts](../../../SKILL.md#two-axis-verdicts) in baseline mode too: requirements compliance and implementation quality remain separate, with one deduplicated blocker list and explicit unknowns. No diff does not mean either axis passes.
- Evidence includes `path:line` anchors and actual line counts.
- Use [Finding handoff](../../../SKILL.md#finding-handoff) for every candidate: evidence/revision, consequences and blocker classification, outcome, scope/non-goals, dependencies, acceptance and behavior-preserving verification. Record actual results separately from required future checks, plus inspected/uninspected areas and access/runtime gaps.
- Review remains read-only; findings stay in conversation by default. A separate `/issue` or an explicitly authorized issue-backed dependency publishes task records without repeating the full audit or implementing them. Read back exact published targets; publication does not authorize implementation. See the root [publication boundary](../../../SKILL.md#issue-backed-audit-output).

## Smells to escalate

- A single UI entrypoint that owns navigation, API orchestration, copy, permissions, components, and styles.
- An API module that also owns domain contracts, store/service logic, persistence-facing models, parsing/classification, and route handlers.
- Repeated source-kind branches where a typed pipeline or policy table would make success/failure/clarification handling uniform.
- Tests that grep one giant file for product copy or code tokens, thereby making decomposition harder.
