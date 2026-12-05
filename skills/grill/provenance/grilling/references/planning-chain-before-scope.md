# Planning Chain Before Scope Tradeoffs

Use this reference when the user invokes grilling to design a product/project documentation or execution pipeline.

## Session lesson

the user wanted to define the ordered chain of documents, diagrams, tasks, and next actions for a new product before creating the artifacts. The failure mode was asking product-scope/MVP questions too early and repeatedly trying to narrow the product to a prototype/manual test.

## Correct pattern

1. Recover existing context first if the project exists in the knowledge base/repo.
2. State the frame: “we are planning the artifact/action sequence, not executing or narrowing scope yet.”
3. Build the chain one node at a time:
   - artifact name;
   - why it exists;
   - what it contains;
   - what it unlocks;
   - recommended answer;
   - wait for the user’s confirmation.
4. Only after the chain is accepted, turn each node into tasks/issues/documents.
5. Scope cuts, MVP tradeoffs, and simplification questions belong later, and should be framed as dependencies/risks — not as attempts to lower quality.

## Pitfall

Do not ask “should we reduce this to a prototype/manual test?” when the user’s actual ask is “what documentation/actions should we create first, second, third.” That feels like arguing against doing the work well.

## Good wording

“Right now we are not deciding how to shrink the product. We are defining the order of artifacts and actions: what gets created first, what it must answer, and what it unlocks.”
