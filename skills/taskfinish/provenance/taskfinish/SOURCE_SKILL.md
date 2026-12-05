---
name: taskfinish
description: Finish one unambiguous task through verification, in-scope fixes, authorized merge/closeout, status writeback, and safe task-owned cleanup.
---

# Taskfinish

## Authority and scope

An explicit `/taskfinish` (or an equivalent request to fully finish the task) authorizes the complete closeout of one unambiguous task: verification, remaining in-scope corrections, commit/push/PR/merge, closing completed linked Issues, necessary status writeback, and safe task-owned cleanup. Do not ask again for each of these ordinary steps.

Deploy/redeploy, runtime cutover, paid/destructive actions, ambiguous targets, and material scope expansion require separate approval unless already explicitly authorized. A running server or an expectation of immediate testing is not implicit deploy permission. Shared safety and project release gates still apply.

- If the task is already done, verify rather than repeat it.
- Fix omissions and regressions caused by this task, then rerun relevant checks.
- Independent project problems do not expand closeout. Report them separately; stop with a concrete blocker if they prevent safe completion.
- Never start the next substantive task. A clean next position is not permission to implement the next Issue.
- Helpers supply checks and knowledge only. They cannot restart product grilling, broaden cleanup, or supersede this authority boundary.

## Identify the target

Inspect current instructions, repository/worktree/branch/status, linked PRs/Issues, and relevant task or knowledge base sources. If exactly one target is evident, proceed; otherwise ask one short question with a recommendation.

Determine what is being completed. If the delivered task was “create a follow-up Issue,” that new Issue represents future work and must remain open. Decision-only tasks do not require an invented code PR. An umbrella can close only when its in-scope children and acceptance are verified, or when the user explicitly chooses a truthful scope closeout.

## Verify and finish repository work

1. Check `git status --short --branch`, current branch, upstream, worktree ownership, and Issue/PR linkage. Identify unrelated changes before any staging or cleanup.
2. Read acceptance criteria and verify relevant tests, lint, type checks, build/smoke evidence, and required CI. Classify failures as task-caused, unrelated, or an environment limitation; do not change unrelated code or weaken a check merely to turn it green.
3. Complete in-scope fixes and rerun the affected checks. A foundation PR does not complete an Issue with remaining acceptance criteria; label progress as partial rather than ready.
4. Stage only approved task changes, run `git diff --cached --check`, commit/push to the task branch, and create/update the PR if needed. No direct push to `main`.
5. Before PR/merge, fetch the current base with `git fetch --prune origin`. If `origin/main` advanced, merge it into the task branch, preserve both newer main behavior and task intent, resolve conflicts, and rerun relevant checks. Rebase, force-push, reset, or autostashing unrelated work are not automatic closeout operations.
6. Merge only when the named task, project gates, and PR state permit it. Verify the actual merged PR, closing references, merge commit, and live Issue state afterward. If already merged, verify existing evidence rather than repeat the merge.
7. Close only completed linked Issues. A user-directed out-of-pipeline closure must name remaining gaps and must not claim technical readiness. A partial PR must not auto-close unfinished work; inspect `closingIssuesReferences` and correct unintended closing links before merge.

## Issue closeout completeness

Verify each applicable layer; record a reason for `N/A` rather than manufacture work:

- **Evidence:** final closeout comment with result, real validation, limitations, and remaining scope.
- **Issue:** live state and labels. Remove unexplained active workflow labels such as `status:ready-for-agent`, `status:next`, or `status:needs-info` from closed Issues; read back the final labels. Open follow-up Issues may keep appropriate readiness labels.
- **Parent:** inspect the linked umbrella/parent, update its checklist/status and next dependency-order action. No parent means `N/A: no parent/umbrella`.
- **knowledge base:** apply the status decision below. An Issue closure alone is not permission to create another completion registry.

For decision-only or umbrella-only work, preserve the accepted decision and child evidence in the existing Issue trail. Do not create a PR when no repository changes are required. Do not close a future implementation Issue merely because its preparation finished.

## GitHub completion and knowledge base

Choose one fate:

- **`hub-now`:** completion changes a product capability, actual release/deploy status, project state, money, owner/action/blocker, durable operating rule, or work linked from a current knowledge base page. Update the owning current page and read back the result. Use `hub` as a writeback dependency, not another main workflow. A code merge is not proof of deployment.
- **`repo-only`:** refactor, test maintenance, dependency/chore, typo, or implementation detail without a current-truth change. Explain why no knowledge base write is needed.
- **`weekly`:** meaningful progress for the weekly synthesis without a current status transition. GitHub evidence remains the source; do not add a parallel progress log.

For personal/Kanban completion, verify the actual task and preserve decisions and waiting points. Do not mark unrelated personal work complete or delete cards just to clear a board. Do not copy private diary or personal information into GitHub.

For source-of-truth batch commits, use `references/hub-git-closeout.md`. For skill changes, use `references/hub-skill-hybrid-closeout.md`: edit the Git canon, verify its runtime discovery separately, and never keep live-only rule changes outside the canonical commit. Supporting recipes cannot enlarge the current task or bypass these gates.

## Cleanup and next-ready state

For task-owned temporary test data, read the single lifecycle in `dev/references/pytest-temp-lifecycle.md` (relative to the canonical skills root) before closeout. This is a cleanup dependency only: it does not activate another main workflow, grant deletion, or automatically invoke `/taskfinish`.

- Inspect `git worktree list --porcelain`; when Orca is available, detect ownership with `orca worktree current --json` before branch cleanup.
- Preserve unrelated modified/untracked files visibly and unstaged. Do not discard, stash, force-switch, or repair a different checkout merely to obtain a clean status. If they block this task's safe action, stop and explain the conflict.
- Stop only temporary servers/watchers/processes started for this task and no longer needed. Do not kill the active agent terminal or shared/user services. See `references/background-process-closeout.md`.
- Do not delete the active checkout. Delete a merged task branch only with verified completion and ancestry or empty-diff evidence; if safe deletion requires force or ownership is unclear, ask instead.
- In a persistent non-Orca checkout, a fresh neutral branch from `origin/main` may prepare the next start. Never repurpose a branch checked out by another worktree.
- In an Orca-managed issue worktree, retain the task branch and set the exact workspace to completed after verification. Use `orca worktree set --worktree active --workspace-status completed --comment '<verified issue/PR evidence>' --json`, then read back via `orca worktree show --worktree issue:<number> --json`. Verify the identity before using these selectors. Do not invent archive/cleanup commands.
- Fast-forward a clean retained task branch only when its HEAD is an ancestor of `origin/main`. After squash merge, an empty diff against `origin/main` is acceptable even if commit divergence is not `0 0`; do not rewrite history to manufacture zero divergence.
- Report clean state or the exact preserved unrelated paths and residual limitations. Do not change another task or checkout to hide those limits.

## Conditional verification and CLI pitfalls

Read a recipe only when its condition applies:

- Label lifecycle: `references/issue-closeout-label-hygiene.md`.
- Task-created background processes: `references/background-process-closeout.md`.
- knowledge base batch/conflicts: `references/hub-git-closeout.md`.
- Canonical skills plus knowledge base: `references/hub-skill-hybrid-closeout.md`.
- Node/Expo/React Native final validation: the package's `references/node-validation-environment.md`, linked from the root SKILL.md. Check dev dependencies and the local binary before diagnosing a path/tool failure.

Keep useful CLI precautions:

- Use a temporary body file or JSON-safe input for GitHub Markdown; shell backticks and literal escaped newlines can corrupt comments. Read back what was posted.
- For same-repository branches containing slashes, use the supported plain branch form for `gh pr create --head`; retrieve JSON via `gh pr view` afterward if create lacks `--json`. Do not assume `gh pr view --head` exists.
- `gh pr checks --watch` returning `no checks reported` is not itself failure. Verify non-draft status, mergeability, and required-check policy; never equate missing checks with an approval.
- A generator may behave differently in a persistent checkout and an isolated worktree. Validate relevant roots without changing unrelated files; exclude generated/cache sources and preserve Unicode path semantics. For obsolete Next.js generated types, remove only confirmed task-owned generated output and rerun checks.
- Public download/updater work requires an unauthenticated check of the canonical URLs and actual release assets before claiming availability. Do not infer public access from an authenticated request.
- When deploy/redeploy is explicitly authorized, use the current project runbook, preserve environment/volumes/uploads, and verify the merged release marker and public health. A timeout is not evidence of success or failure: inspect actual state before retrying. Without deploy permission, report merged-but-not-deployed truthfully.

## Non-repository and system tasks

For local artifacts, inspect the actual output and run the smallest relevant check. Clean only safe task-owned temporary files. For skills/rules/config, verify the accepted scope and visibility; do not reapply an already completed change. State whether a new skill load/session or runtime restart is needed. Runtime cutover is not implied by a canonical text edit.

## Final report

Keep the happy path short: result, actual checks, PR/Issue/knowledge base status and chosen fate, environment/remaining paths, one next safe action. Do not claim that planned work ran, that an open PR merged, or that a discussed artifact was written.

If blocked, say what is not complete, the decisive evidence, the safe boundary, and the next substantive action. Do not turn a blocker into a new broad repair program.
