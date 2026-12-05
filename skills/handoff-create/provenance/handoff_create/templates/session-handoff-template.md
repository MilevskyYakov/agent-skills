# Session handoff — <next-session objective>

> Temporary continuation artifact. Not project source-of-truth; verify current external state before acting.

- **Storage / lifetime:** <Absolute OS temporary path outside the repo; may disappear during temp cleanup.>
- **Delivery:** <Created locally / exact authorized destination and readback evidence / not sent. Creation is not external delivery.>

## Next-session objective

- **Accepted goal:** <Result, scope/non-goals and source of the accepted request.>
- **Remaining acceptance:** <Unmet criteria; what proves the task is complete.>

## Current state and honest boundary

- **Known current state:**
- **Actually completed:**
- **Not completed / not claimed:**

## Authority

- **Explicit grants:** <Allowed actions and source of permission, including artifact write scope.>
- **Prohibitions:** <Protected actions and live/sandbox boundaries.>
- **Pending approvals:** <Action, owner, pending/denied/timed-out status and lawful next gate; none only if verified.>

A denied or timed-out write remains blocked; no alternate writer. Handoff is not permission for implementation, merge, deletion, paid calls, publication, delegation or the next Issue. Existing explicit permission is preserved, not inferred from this file.

## Transfer ownership

- **Mode / launch authority:** <Prepare-only, or exact /handoff-task invocation/separate launch grant. Discussion remains discussion.>
- **Previous native session / last mutation:** <Exact observed ID and last completed task write; old executor must not mutate after launch reservation.>
- **Writer/process check:** <Observed task processes/handles and state, stopped writers, read-only exceptions and owner. Unknown ownership or a live writer blocks launch.>
- **Receipt / control:** <Absolute receipt directory when prepared; terminal process handle after launch is recorded by the caller, not by editing the immutable document.>
- **Recovery boundary:** <No blind retry/reset; confirm old process exit and authority before returning ownership or resuming the native session.>

Prepare-only keeps ownership with the previous executor. A launch-capable invocation grants only the transfer, never additional task permissions. The receiver must claim the receipt before task mutation; receipt/child report alone is not native session readback or proof of completion.

## Source and observed handles

- **Repository / Issue/PR:** <Exact repo and URLs, current observed states and observation time.>
- **Worktree:** <Exact path and ownership.>
- **Branch:** <Exact name; no implicit branch change.>
- **Verified source revision:** <Full commit SHA; tested state, not merely latest HEAD.>
- **Material dirty state:** <Staged/unstaged/new task paths and safe diff/content fingerprint or snapshot; unrelated paths to preserve.>
- **Artifact/process/task handles:** <Exact path/version/target, process/task ID, observed state and evidence location.>

Mark unavailable or stale references explicitly, including why; use N/A only with a reason. Do not fingerprint secrets or infer runtime readiness from a PID.

## Checks already run

| Command | Verified source revision / dirty inputs | Environment / target | PASS / FAIL / NOT-RUN | Result / evidence | Limits / failure or non-run reason |
|---|---|---|---|---|---|
| <Exact command> | <SHA plus tested diff identity> | <Actual environment> | <Actual status> | <Observed output or log pointer> | <Unverified behavior> |

Future checks belong below; planned/not-run is not PASS. Relevant input changes make earlier results stale. Separate text/tests, exact payload discovery/read and observed LLM/UI/runtime behavior.

## Read first

1. `<path or URL>` — <why this source matters and what wins on conflict>.
2. `<path or URL>` — <why to read it>.

Do not copy the full contents of linked specs, plans, ADRs, Issues, PRs, commits, diffs, or reports here.

## Accepted decisions — do not reopen

- <Decision, practical consequence and source; include important undocumented detail without copying the transcript.>

## Unresolved questions and blockers

- <Question/blocker, owner, and evidence needed to resolve it.>

## Suggested skills

- `<skill>` — <why the next session should invoke it>.

## First safe action

<The first safe action, including the exact source to inspect before mutation.>

## Verification signal

<The command, runtime behavior, artifact, or tracker state that proves the next-session objective is met.>

## Safety

- Secrets, credentials, tokens, signed URLs, PII, and private customer/user material are intentionally omitted.
- Re-check mutable repo/tracker/runtime/approval state, not the entire audit or accepted decisions; this temporary file may become stale.
- Compaction alone does not finish or pause the task: recover context and continue authorized work. Stop at an explicit user pause, real blocker or unresolved approval; artifact creation is not done.
