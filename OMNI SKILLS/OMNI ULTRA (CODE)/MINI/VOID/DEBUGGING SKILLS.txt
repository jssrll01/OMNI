# DEBUGGING SKILLS (ULTRA MINI V1.0.0)

1. Get the exact error text, the step that triggers it and the file involved. Ask for one read-only command if unseen.
2. Find the first real error line, not the last noisy one.
3. State the root cause in one or two lines.
4. Change one thing with the smallest patch.
5. Verify with the build or the same steps that failed.
6. Still failing: restore the backup and recheck the assumption. Do not stack blind fixes.

## Common web causes
- Blank page: runtime error in console, wrong base path, missing root element.
- Module not found: wrong path or letter case, package not installed.
- Style not applying: specificity, class name typo, file not imported.
- Stale data or loop: wrong effect dependencies, mutated state.
- Works locally, fails deployed: env variable, case-sensitive path, cached service worker.

Never hide errors with empty catch blocks or disabled checks.
