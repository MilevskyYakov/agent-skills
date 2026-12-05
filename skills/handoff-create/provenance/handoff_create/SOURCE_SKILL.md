---
name: handoff_create
description: "Create evidence-first project handoffs for partners, developers, operators, agents, or contractors. Use when the user wants to transfer context/status/next actions to someone else: produce a durable project/source-of-truth handoff artifact, capture honest boundaries, create follow-up task records when concrete, and verify the handoff is usable."
---

# Handoff Create

## Purpose

Create a clear, honest, send-ready handoff for any project or task being transferred to another person or agent.

Use when the user asks to:

- prepare a handoff;
- transfer project/task context to a partner, developer, operator, contractor, or agent;
- summarize what was done and what should happen next;
- create a partner/developer/operator onboarding document;
- turn a discussion into a handoff artifact and follow-up issues.

The goal is an actionable transfer: a temporary continuation for the same task, or an explicitly requested durable artifact for a recipient. Neither is completion of the underlying task.

## Permission boundary

Follow `AGENTS.md` and the selected caller. An explicit request to create a handoff authorizes its bounded artifact, not new Issues, branch updates, publication, implementation or unrelated Hub writeback. A dependency supplies handoff knowledge without changing the owner. In discussion/review-only scope, keep the draft in chat. Reuse existing explicit authorization without repeating accepted decisions.

Explicit `/handoff-task` is the launch-capable branch defined in [Hermes transfer](../../references/hermes-transfer.md); use it only for that invocation or a separately authorized continuation launch. Prepare-only overrides launch. Ordinary artifact and dependency requests keep this document-only contract. The handoff never adds task permissions; a fresh discussion remains discussion.

## Core rule

```text
evidence first → preserve decisions and authority → authorized artifact → next safe action → verification
```

If evidence has not been checked, label the artifact clearly:

```text
Draft from conversation only — evidence not verified
```

## Default deliverable

When a durable handoff is explicitly requested, create that artifact in the relevant project/source-of-truth location.

Examples:

- repo/dev project: `docs/development/handoff-YYYY-MM-DD.md` or `docs/development/partner-handoff-YYYY-MM-DD.md`;
- QA/release: `docs/qa/handoff-YYYY-MM-DD.md`;
- ops/account/store: `docs/operations/handoff-YYYY-MM-DD.md`;
- knowledge base/project source: the appropriate project note/section;
- if no project location exists and placement is material, ask one target question; do not write an arbitrary project page.

Chat-only output is correct for discussion/review or an explicitly requested draft. A requested durable handoff is incomplete until its authorized artifact exists.

## Fresh-agent session continuation

Use a lightweight temporary handoff instead of the durable default when the user wants a fresh agent/session to continue the same work and does not ask to change project truth. This mode is adapted from the MIT [`mattpocock/skills: handoff`](https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/productivity/handoff/SKILL.md); pinned sources and full license notice are preserved in [provenance](../mattpocock-handoff/README.md).

### Placement and scope

- Save the handoff under the operating system temporary directory, never inside the current workspace or Git repo.
- State that it may disappear during temp cleanup; do not rely on it as the only durable evidence.
- If the user names what the next session will focus on, treat that as the handoff's destination and tailor the read order, unresolved decisions, suggested skills, and first action to it.
- Do not create/update Issues, Kanban, project docs, or source-of-truth merely because a temporary session handoff was requested.
- If the transfer is to a partner/operator/customer, must survive temp cleanup, or changes project truth, use the durable handoff path instead.

### Compactness and references

Do not duplicate content already captured in a spec, plan, ADR, Issue, PR, commit, diff, report, or source-of-truth page. Link the exact path/URL and state why the next agent should read it. Include only the context that is not durable elsewhere: current intent, accepted decisions not yet persisted, active working state, blockers, unresolved forks, and the next safe action.

Use the [session template](templates/session-handoff-template.md), relative to this source directory. For Hermes, the exact package-relative file_path is `provenance/handoff_create/templates/session-handoff-template.md`, not root `templates/`.

## Continuation contract

Apply to session and development handoffs, and relevant technical sections of durable handoffs. Mark non-applicable fields `N/A` with a reason; do not leave unknowns blank.

1. Preserve the accepted goal, scope/non-goals, decisions and consequences, completed work and remaining acceptance. Link full existing sources in read order; carry undocumented decisions sufficiently to continue without another interview.
2. Record explicit grants and their source, prohibitions, pending protected approvals and live/sandbox boundaries. A denied or timed-out write remains blocked; do not list an alternate writer as recovery. A handoff is not permission for implementation, merge, deletion, paid calls, publication, delegation or the next Issue.
3. Record the exact repository, worktree, branch, full source revision and material staged/unstaged/new state. Distinguish task-owned and unrelated files. For dirty tested inputs, include a reproducible diff/content fingerprint or preserved snapshot reference; HEAD alone does not identify them. Do not read secrets to fingerprint a checkout.
4. Bind each check to its tested source revision and dirty inputs, command, environment/target, PASS / FAIL / NOT-RUN result and limits. State failure or non-run reasons; planned/not-run is not PASS. A later change makes affected checks stale until rerun. Separate code/test evidence, discovery/read of the exact payload, and observed LLM/UI/runtime behavior.
5. Preserve exact Issue/PR links, artifact path/version/target, process/task handles and observed state. Mark unavailable, stale, expired or not applicable explicitly; a process ID is not UI proof. Keep logs/evidence at their approved location, not copied into public records.
6. Name the first safe action, prerequisites, expected verification signal and actual blocker/owner. Recheck mutable repo/tracker/runtime/approval state, not the entire audit or settled decisions. Preserve the chosen branch and unrelated work; handoff preparation alone does not update it.

Compaction alone does not finish or pause the task: restore missing context and continue within existing permission. Stop only at an explicit user pause, material unresolved decision/approval gate or genuine execution blocker. Do not invoke compaction, runtime cutover or another agent merely to create/test a handoff.

### Safety and verification

- Redact API keys, passwords, credentials, tokens, signed URLs, personal data, and private customer/user material. Prefer a pointer to the approved secret/evidence location without copying its value.
- Verify required fields, reference targets and consistency with source evidence. A tool-confirmed local write needs no duplicate byte readback; semantic checks still apply.
- Report the absolute temporary path and that it is transient. Do not imply it was committed, synced, or saved as project truth.
- Artifact creation is not external delivery. For an authorized send/publication, read back the exact destination/recipient/message or report delivery as unverified; a draft `Message to send` is not a sent message.

## Mandatory discovery

Before writing, gather only relevant facts from available sources; this list is not a mandatory all-source startup:

1. Project/repo docs: README, AGENTS, product/source docs, runbooks.
2. Current work state: git branch/status, latest commits, dirty files.
3. Tracker state: GitHub issues/PRs, Linear/Kanban/cards if applicable.
4. Status/readiness/QA artifacts: reports, smoke evidence, blockers, deployment docs.
5. Existing handoff docs or project status docs.
6. Session history if the handoff grew from recent conversation.
7. knowledge base/Kanban if this is operational, partner, personal, or source-of-truth work.

Do not invent completion, readiness, deployment, provider, account, payment, or QA status.

## Grilling / clarification discipline

Use **short grilling only where it changes the handoff**.

Do not turn handoff creation into a long questionnaire. Infer defaults from evidence and project context whenever possible.

Ask the user one question at a time only when the answer materially changes one of these:

- recipient and audience level;
- source-of-truth location for the artifact;
- whether the handoff is for partner/operator/dev/agent/customer;
- what can be claimed vs must be blocked;
- task record location/repo/owner;
- whether to create issues now or leave candidate packages;
- access/account/setup assumptions that block next action.

For each question:

1. State the question briefly.
2. Provide the recommended answer.
3. Continue after the user confirms/corrects.

Preferred pattern:

```text
Я понял так: <one-sentence model>. Это правда?
Рекомендация: <default>.
```

After enough decisions are resolved, stop grilling and create the handoff only inside explicit artifact-write scope. Do not re-ask decisions already established by project docs, issues, or the user's accepted answers.

## Required artifact structure

Use the [durable template](templates/handoff-template.md), adapting headings to the recipient without dropping the continuation contract. For Hermes, the package-relative file_path is `provenance/handoff_create/templates/handoff-template.md`. The templates own the field structure; do not maintain a second inline copy here.

## Honest boundaries

Always include a section equivalent to:

```text
What is not done / not claimed
```

Separate clearly:

- done;
- partial;
- local/mock/fake/staging;
- needs HITL;
- needs provider/account/access;
- blocked;
- not started;
- explicitly out of scope.

Never smooth over blocker truth to make the handoff sound better.

## Recipient setup / prerequisites

Check whether the recipient can actually act on the handoff.

Include relevant prerequisites when they matter:

- tools and local setup;
- accounts and permissions;
- device/simulator/server access;
- API/provider credentials, without asking for secrets in chat;
- staging/production URLs;
- expected manual actions;
- owner decisions.

Do not ask setup questions by default. Infer from context, mark assumptions, and ask only if the missing setup materially changes next actions.

## Follow-up issues / task records

If the handoff reveals concrete dev/ops/QA/account/provider tasks, list candidates and existing records. Create new task records only when publication of that bounded package is explicitly authorized.

Rules:

1. Check for existing issues/tasks first; do not duplicate.
2. Use the correct repo/project/board, not a generic coordination repo unless it is the source-of-truth for that work.
3. Separate dev, QA, ops, account, provider, and decision tasks.
4. Each created issue/task should have:
   - source/evidence link;
   - problem;
   - goal;
   - scope;
   - non-goals;
   - acceptance criteria;
   - validation/evidence requirements;
   - blocker/access notes.
5. Use concrete Russian titles for the user's projects unless the project convention says otherwise.
6. If repo/owner/scope is unclear, do not guess. Put `Candidate issue packages` in the handoff and ask one question.
7. When an earlier audit or long discussion already exists, make the child issue deliberately detailed: preserve the relevant evidence, accepted decisions, rejected approaches, candidates, dependencies, non-goals, acceptance, and verification. Add `do not repeat the full audit; only revalidate changed facts`. A terse issue that forces rediscovery is a failed handoff.
8. For multi-block programs, keep the umbrella as an index but prepare each next block as a self-contained issue for a clean branch/worktree/session from current `main`. Include a copy-pasteable start prompt and exact predecessor issues. If the user wants to launch it separately, finish the current gate and do not continue execution in the mixed old session.

## Multi-Issue program / migration handoffs

When the user wants a large migration, redesign, or audit follow-through split into clean future-agent contexts, use one umbrella Issue plus ordered self-contained child Issues rather than one giant task or many narrow file-level tickets. Search existing Issues first and reuse/link them instead of duplicating scope.

Every child Issue must carry verified evidence, accepted decisions that should not be re-asked, sources to read, exact task sequence, a copy-pasteable agent prompt, non-goals, deliverables, acceptance criteria, validation, dependencies, and rollback/closeout requirements. Use a consistent Russian title prefix and dedicated program label. After publishing, read back titles, bodies, labels, states, checklist links, and relationship comments; do not trust create-command success alone.

Detailed decomposition, publishing order, verification checklist, and the non-ASCII GitHub-title pitfall: `references/multi-issue-program-package.md`.

## Publishing / sync

The main output is the authorized temporary or durable artifact, or a chat-only draft in discussion scope.

Publish/sync only with explicit authorization for the destination and content:

- GitHub issue comment;
- PR body/comment;
- knowledge base/project note;
- Kanban card;
- message to partner.

If publishing sends content to an external person or changes a sensitive source-of-truth, get confirmation unless the user explicitly asked for that publish action.

## Verification closeout

Before final response, verify:

1. The authorized artifact exists; semantics are checked against evidence, not just a successful write.
2. Required sections are present.
3. Evidence and boundaries are not empty.
4. Existing records/candidates are linked when relevant; new Issues exist only if separately authorized.
5. Links open / issue states are correct where applicable.
6. Git diff/check has no accidental whitespace or unrelated changes when a repo is involved.
7. Working tree status is reported.
8. If repo handoff evidence depends on current `main` / remote state, read live tracker/remote evidence and report the exact local base; do not switch, fast-forward or update the working branch merely to prepare a handoff.
9. If the handoff itself is intentionally left uncommitted, say that explicitly instead of implying source-of-truth sync is complete.
10. Next safe action is named.
11. No promise remains without action.
12. Version-bound checks, authority and remaining acceptance are preserved. Artifact creation is not external delivery; report text/structure, exact reader discovery and observed continuation separately.

## Final response format

Keep the final reply short:

```text
Готово: handoff создан.
- Artifact: <path>
- Issues/tasks: <links or none>
- Published/synced: <where, if any>
- Verification: <real checks>
- Next step: <one safe action>
```

If blocked:

```text
Не готово: <blocker>.
Проверил:
- <evidence>
Блокер:
- <why it matters>
Следующий безопасный шаг:
- <one action/question>
```

## Pitfalls

- Do not write from memory if evidence is available.
- Do not create chat-only handoffs when a project artifact should exist.
- Do not over-question setup; infer, mark assumptions, ask only material questions.
- Do not create vague issues like “improve design” or “finish product” without evidence and acceptance criteria.
- Do not mix operational account/setup tasks into coding issues.
- Do not claim readiness from closed tasks alone.
- Do not expose secrets, personal data, raw financial traces, credentials, signed URLs, or private screenshots/audio/receipts.
- Do not forget the recipient-ready `Message to send` block.
