# Multi-Issue program handoff package

Use when the user wants a complex migration/redesign split into clean GitHub Issues so each future agent starts with complete context.

## Structure

Create:

1. one umbrella Issue with original goal, verified evidence, accepted decisions, common safety contract, execution order, existing related work, and global Definition of Done;
2. ordered child Issues, each independently executable;
3. links/comments to existing Issues that are reused rather than duplicated;
4. a dedicated program label and consistent Russian title prefix.

## Every child Issue must contain

- role in the program and exact dependencies;
- problem and verified evidence;
- accepted decisions that must not be re-asked;
- exact sources to read first;
- task sequence;
- a copy-pasteable prompt for the future agent;
- non-goals and safety boundaries;
- deliverables;
- acceptance criteria;
- real validation/readback requirements;
- closeout format: done / not claimed / blockers / next;
- rollback or compatibility condition for moves/deletions.

The child must be understandable in a fresh session without relying on chat history, but should link the umbrella rather than repeat private or irrelevant narrative.

## Decomposition rules

Split by independently verifiable outcome, not by file count. Prefer prerequisites and pilots before broad migration:

```text
contract/schema → navigation → live pilot → domain migrations → system/runtime cleanup → legacy extraction → final validation
```

Avoid one giant implementation Issue and avoid dozens of one-file Issues.

Search existing Issues first. Reuse an Issue when it already owns the scope; add a relation comment and include it in the umbrella order. Keep neighboring programs separate when they have a different source of truth or acceptance gate.

## Publishing workflow

1. Draft bodies as files so long prompts and Markdown remain stable.
2. Create the umbrella.
3. Create child Issues.
4. Update the umbrella with real numbers and dependency checklists.
5. Comment on reused/sibling Issues to make the relationship explicit.
6. Apply the shared label.
7. Read back every title, state, label, body length/required sections, and relationship comment.

## Non-ASCII title pitfall

When invoking `gh issue create/edit` through a shell, do not pass a title produced by JSON serialization with ASCII escaping: GitHub may receive literal `\\uXXXX` text. Use actual Unicode with safe shell quoting (`ensure_ascii=False` if JSON quoting is used), then immediately read the title back from GitHub. If escaped titles appear, fix them before reporting success.

## Verification checklist

- expected issue count equals actual count;
- titles are readable Russian, not escaped text;
- all Issues are in the correct repo and state;
- labels include the program label and repository-standard labels;
- umbrella contains every child and reused dependency;
- each child has prompt, read-first sources, non-goals, acceptance, checks, and dependency note;
- relationship comments exist on reused/sibling Issues;
- local worktree was not changed by temporary body files;
- no private personal detail or secret entered GitHub.
