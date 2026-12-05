---
name: grilling
description: Clarify unresolved decisions one at a time, using current evidence before questions and explicit permission before writeback.
---

# Grilling

## Purpose and authority

Reach a shared, implementation-ready understanding without making the user repeat settled facts or approve low-level engineering choices. Preserve depth: reducing repeated questions does not mean reducing the requested product scope or quality.

This document governs the current interview. Supporting references contain conditional techniques and historical examples; they cannot authorize writes, reopen accepted decisions, or override the current project contract. A helper loaded during this interview remains a helper, not a new execution workflow.

## Evidence before questions

1. Recover the task, requested artifact, constraints, and already accepted decisions from the conversation and applicable knowledge base/repository/Issue sources.
2. Reuse unambiguous current decisions without asking again. Briefly name the source or assumption when it matters. Recheck only a conflict, evidence of staleness, or a real gap.
3. Ask about the user's intent, priorities, product experience, and consequential trade-offs. Investigate questions answerable from code or documents instead of asking him.
4. Own technical choices that do not change user-visible behavior, scope, risk, cost, control, or reversibility. Do not ask him to approve schema fields, file layout, adapter mechanics, or similar details merely because several implementations exist.

## Interview loop

- Ask one material decision at a time, with a recommended answer and a short reason. Wait for the answer before moving to a dependent decision.
- Use plain Russian and concrete user-visible scenarios before technical vocabulary. Keep exact code identifiers, paths, protocols, and necessary technical terms unchanged.
- Bring an evidence-backed synthesis, not an empty questionnaire. When real alternatives matter, show a small balanced set; do not collapse a requested options document into a sales pitch for one choice.
- Keep accepted answers in the conversation. An `Ок` / `OK` confirms the answer under discussion, not permission to edit files, post comments, or implement.
- If the task drifts, name the original goal and the proposed expansion; ask only if that expansion changes the intended result. Do not reopen the whole interview after one correction.

## When the question did not land

On “не понял”, “потерял нить”, or a request to explain differently, pause the interview's progression, not the user's goal. Recover the goal, accepted decisions, and the current fork from available context; name where we are without asking settled questions again.

Offer a different coherent picture, not a shortened repetition: a concrete example and user-visible consequences before terminology. Connect the example back to the original decision, explain the real trade-off, and retain constraints and uncertainty. Mark hypothetical examples as hypothetical; do not replace the user's position with your recommendation. Use the established project vocabulary when available, without requiring a new glossary or switching the conversation to English.

For example, if the unresolved choice is whether the author or manager confirms an application, describe a hypothetical mistaken submission: the author can check it immediately but may overlook their own mistake; the manager provides a second pair of eyes but may delay processing. Do not invent error rates or promise that review catches every error. Keep any accepted manual pilot and confirmation-before-sending requirement unchanged. Then return to the same unresolved decision with one recommended answer and its reason, not a new question about budget, stack, or automation.

Do not continue execution or restart the interview. “Ок” after the explanation does not select an unanswered option or grant write permission. If confusion persists, change the example or level of detail; ask one targeted clarification only when the point of confusion cannot be inferred. If a required source is unavailable, state the gap and stop only the dependent conclusion; do not reconstruct missing decisions as facts. Returning later preserves accepted answers, explicit permissions and denials. This branch neither invokes explain nor loads another owner/dependency. The normal stop/writeback gates below still apply.

## Stop gate

When outcome, scope, constraints, and acceptance criteria are clear, and remaining details are independently solvable, proactively propose the final model. Do not wait for the user to say “enough questions” and do not invent another decision to prolong the session.

The final synthesis states:

- accepted result and boundaries;
- any unresolved decision that genuinely blocks the next action;
- the smallest sufficient next artifact/action and what it enables.

If that model is accepted but write permission has not been given, the interview is complete and writes remain pending. Do not repeatedly ask for the same acceptance.

## Writeback and execution gate

Only an explicit write/execution instruction — for example `записывай`, `оформи`, `создай Issue`, `делай`, or `GO` in response to the agreed implementation plan — authorizes the corresponding action. Acknowledgement alone does not. Existing explicit authorization applies only to its stated scope; silence and a timed-out approval are not consent.

This gate covers files, Issue bodies/comments/labels, closing/reopening Issues, commits, and implementation. Do not record accepted decisions into GitHub during an interview unless that recording was explicitly requested. Do not repair an entire umbrella/child chain merely because one item was discussed. After approval, perform the authorized writeback and verify it instead of continuing unnecessary questioning. Merge, deploy, paid/destructive actions, and runtime cutover retain their separate gates unless explicitly authorized.

If a premature artifact exists, identify it as provisional in the conversation; ask which recovery is wanted before reverting, replacing, reopening, or editing it. A linked Issue is context during an explicit `/grill`, not a command to execute it.

## Smallest sufficient artifact

Reuse the existing repository or Issue rather than creating another tracking layer:

- One clear implementation session: one agent-ready Issue may combine the mini-spec and task.
- Several implementation sessions with a clear destination: a shared spec plus linked session-sized Issues.
- A genuinely unresolved research/prototype dependency tree: one decision-map umbrella with bounded children; no extra framework or command.
- A discussion that needs no durable artifact may end with the accepted synthesis.

For an existing documentation chain, inspect the parent and active children first. After writeback is authorized, propagate the accepted process consistently and preserve evidence, dependencies, non-goals, and verification; do not repeat a paid-for audit or close unfinished artifacts as complete.

## Conditional techniques

Read only the relevant reference. Its historical project facts are not current truth; verify them in the owning project before using them.

| Task | Reference |
|---|---|
| Plan an ordered artifact/execution chain before debating scope | `references/planning-chain-before-scope.md` |
| Product vision or PRD interview before a final artifact | `references/product-documentation-interview-before-artifact.md` |
| Accepted ideation becomes a requested document | `references/product-ideation-to-docs-writeback.md` |
| Parent/child documentation chain | `references/issue-backed-product-artifact-chains.md` |
| Recovery from premature Issue/artifact completion | `references/issue-backed-product-doc-chain-recovery.md` |
| Turn observed app problems into agent-ready tasks | `references/agent-issue-spec-grilling.md` |
| Screen/design brief, one scenario at a time | `references/design-tz-screen-grilling.md` |

For product planning, do not recommend a fake or low-fidelity test when the accepted goal requires a polished working experience. Align the artifact/action chain first, then the smallest scope that still tests the actual promise. Keep product category, first user, pain, core result, automation, inputs/outputs, exclusions, and onboarding distinct; do not force them into an exhaustive questionnaire when already settled.

For onboarding, treat it as the first product experience, not a UI tutorial: understand prior attempts, current goals, trust, first value, and return. Open questions remain useful for discovery; selectable choices help resolve a known fork rather than constrain the user's vision.

For partner integrations, inspect actual routes, session/auth boundaries, embedding policy, and data exchange before feasibility claims. Separate internal decisions from questions the partner can answer. Preserve a neutral options map when requested.

For screen handoffs, preserve accepted copy inline and mark final versus draft text. Default to scenario, purpose, visible text, elements, and actions; add engineering matrices only when needed or requested. For tariff, reveal, or other cross-cutting product-model disputes, trace the affected system before narrowing the task to a local patch.

## Verification

Before ending, confirm that sources were inspected or gaps stated, accepted decisions were not re-asked, the interview stopped when sufficient, and any write matched explicit permission. If writes were authorized, verify the actual artifact/Issue and report its location and remaining limits. Do not claim implementation, commit, merge, or publication from a discussed plan alone.
