# PRE-PUSH CHECK SKILLS

## PRE-PUSH ERROR & BUILD VERIFICATION GATE
- Never push, commit, or mark a task "ready to deploy" until the project passes a full zero-error verification check.
- Verify syntax, imports, types, and runtime safety across all modified files:
  - Frontend/JS/TS: run build, lint, and type-check commands (e.g., `npm run build`, `npx tsc --noEmit`) with zero unresolved errors or missing modules.
  - Python/Backend: run syntax compilation (`python3 -m py_compile`), import checks, and quick endpoint smoke checks.
  - Shell/Scripts: validate POSIX `sh` syntax (`sh -n`) and avoid unsafe flags or unquoted paths with spaces.
- Check browser/console output for runtime exceptions, uncaught promise rejections, 404 asset paths, CORS failures, and broken relative links.
- Confirm clean Git status before pushing (no accidental `.env`, secrets, debug logs, temporary `.bak` files, or unintended untracked files).

## PRE-PUSH LAYOUT & ZERO-OVERLAP VISUAL QA
- Before pushing any UI change, audit the layout across mobile (320px–480px), tablet (768px), and desktop (1280px+) viewports to guarantee zero visual collisions.
- Explicitly verify there are no:
  - Overlapping text, buttons, icons, badges, floating action buttons, or sticky headers/footers
  - Clipped, cut-off, or overflowing elements breaking out of containers (check `overflow-x: hidden` leaks and unintended horizontal scrollbars)
  - Broken `z-index` stacking contexts (modals, dropdowns, tooltips, date pickers, and toasts must render cleanly above page content without fighting navbars)
  - Obstructed tap targets on mobile (minimum 44×44px spacing where interactive elements sit close together)
  - Long-word, dynamic-data, or image-aspect-ratio wrapping failures
- Ensure fixed/sticky headers and bottom navigation bars reserve matching padding/margin on the scroll container so content is never hidden underneath them.
