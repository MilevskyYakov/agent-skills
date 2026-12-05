# Product ideation → docs writeback

Use this when a grilling/product-ideation thread turns into: “оформи документ”, “создай в docs”, “переложи в Notion/Confluence/Google Doc”, or similar.

## Pattern

1. Stop asking grilling questions unless the missing answer blocks the artifact.
2. Preserve the accepted synthesis from the conversation as the source material.
3. Resolve the explicitly chosen container and available tools. For a repo/docs request, inspect existing `docs/` naming/style; for Notion/Confluence/Google Doc, preserve that external destination.
4. Create the artifact only in the authorized container. Markdown under `docs/` is for repo requests or an explicitly accepted fallback. If the external integration is unavailable, report the blocker and retain the draft in chat, not an unsolicited local substitute.
5. Structure it for stakeholder discussion:
   - context and goal;
   - main decision axis;
   - option set with pros/cons/when-to-use;
   - comparison table;
   - recommended path;
   - pilot flow or next-step sequence;
   - open decisions/questions with recommended answers;
   - short executive phrasing for the owner/customer.
6. Read back the exact external document and report its URL/ID, or validate the local artifact and report its path plus scoped git status. Do not commit unless asked; never claim an external document was created from a local file write.

## Pitfall

Do not remain in one-question-at-a-time interview mode after the user explicitly asks to create the document. At that point the task has switched from grilling to artifact production.