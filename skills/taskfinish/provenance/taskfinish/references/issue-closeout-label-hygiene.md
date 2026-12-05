# Issue closeout label hygiene

Use this when closing or verifying GitHub Issues across the user's repos.

## Problem pattern

Closed issues can retain active workflow labels such as:

- `status:ready-for-agent`
- `status:next`
- `status:needs-info`

This makes a closed issue ambiguous: it may look simultaneously done, next, blocked, or still queued.

## Gate

Before reporting a GitHub-backed task as done:

1. Read the live issue state and labels after merge/close:
   - `gh issue view <N> --repo <owner/repo> --json state,labels`
2. If the issue is closed, active workflow labels must be removed/replaced or explicitly explained.
3. Final fate should be clear in labels, body, or closeout comment:
   - completed / accepted;
   - deferred / superseded;
   - wontfix / out-of-scope;
   - closed with remaining HITL/external blocker.
4. If an active workflow label intentionally remains, write why in the closeout comment and what a future agent/human should infer.
5. Re-read labels after edits before final response.

## Scope boundary

Do not automatically mass-clean old closed issues while fixing a workflow rule. Treat historical label cleanup as a separate batch/follow-up unless the user explicitly approves it.

## Related closeout evidence shape

Final comment should include:

- what was verified;
- PR/merge or decision evidence;
- files/skills/source-of-truth updated;
- remaining boundaries;
- label hygiene statement: closed issue has no unexplained active workflow status labels.
