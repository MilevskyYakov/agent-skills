# Node validation environment during closeout

Use when a merged Node/Expo/React Native task must be revalidated from the persistent checkout.

## Safe sequence

1. Fetch and fast-forward the persistent checkout to `origin/main` before validation; an isolated worktree passing does not prove the long-lived checkout is current.
2. Inspect the execution environment before dependency installation:

```bash
printf 'NODE_ENV=%s\n' "${NODE_ENV-}"
npm config get omit
```

3. If a previous Release build exported `NODE_ENV=production`, do not run a plain `npm ci`: npm can omit dev dependencies needed by generators, typecheckers and test runners. Use a command-scoped clean environment:

```bash
env -u NODE_ENV npm ci --include=dev
env -u NODE_ENV npm run validate
```

4. After validation, verify `git status --short --branch`, `git diff --check`, and divergence against `origin/main`.
5. Clear a session-persistent accidental export with `unset NODE_ENV` so the next task does not inherit production-only dependency behavior.

## Diagnostic pitfall

A generator wrapper using `spawnSync()` may report `exit code null` when its executable is absent. Before blaming Unicode paths, the generator, or Node itself, check the resolved local binary and installed dependency:

```bash
ls -l node_modules/.bin/<tool>
npm ls <package> --depth=0
```

If the binary is missing and `NODE_ENV=production` or `npm config get omit` includes `dev`, reinstall with dev dependencies and retry. Capture the fix, not the transient missing-binary symptom.
