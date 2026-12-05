# Agent-executed issue/spec grilling

Use this when the user asks to turn manually found product/app problems into detailed tasks that an agent will execute.

## Core pattern

Do not jump straight to GitHub Issues. First build a small shared spec, then slice it into agent-ready tasks.

For each problem, extract one decision at a time:

1. User-visible problem: what the user actually saw by hand.
2. Desired app-first behavior: what the desktop app should do from the user's perspective.
3. Scope boundary: whether the scenario changes or only the convenience/UX changes.
4. State model: internal states vs. human-facing labels.
5. User actions: buttons, retries, diagnostics, confirmations.
6. Error behavior: unsupported inputs, failure states, preserving previous valid state.
7. Acceptance criteria: happy path, failure path, regression checks, and required smoke-test evidence.
8. Agent instruction shape: what to change, what not to change, and what to verify.

## Recommended issue/task shape

Each final task should include:

- Title
- Context / problem
- User story or target scenario
- Expected behavior
- Non-goals / scope boundaries
- Implementation notes, phrased as likely areas not rigid commands
- Acceptance criteria
- Verification plan with actual expected evidence

For agent-executed tasks, be explicit that “done” means verified behavior, not just code changes.

## Pitfalls

- Do not let a convenience task silently change the product flow. Example: drag-and-drop can replace the “Choose file” action without auto-starting transcription if the existing flow requires pressing “Continue”.
- Do not accept binary status labels when the app needs a lifecycle model. Example: backend should have internal lifecycle states while UI shows simple human labels.
- Do not omit forced-failure checks. If automated tests are hard for desktop behavior, require a manual smoke-test with factual results.
- Do not overload normal users with diagnostics. Prefer hidden “Show diagnostics” sections with a short human reason first and technical details below.

## Session examples

Backend lifecycle/status:
- App should attempt to start the local backend automatically.
- UI labels stay simple: “Запускаем…”, “Проверяем…”, “Готово”, “Не удалось запустить”, “Перезапускаем…”.
- Error state needs “Повторить запуск” and hidden “Показать диагностику”.
- Diagnostics should show a human-readable reason plus smaller monospace technical details.
- Acceptance must cover normal path and forced failure path.

Drag & drop upload:
- Drop zone replaces the file-picker action, not the rest of the flow.
- Drop should work on the file selection area, not globally across the app.
- After a valid drop, the selected file enters the same state as file picker and user still presses “Продолжить”.
- Unsupported files/folders show: “Этот тип файла не поддерживается. Выберите аудио или видео файл.”
- Dropping another valid file replaces the previous file, clears the error, and shows the new filename.
- Acceptance should cover valid drop, replacement drop, unsupported file, folder, picker regression, and continuing to the same next step.