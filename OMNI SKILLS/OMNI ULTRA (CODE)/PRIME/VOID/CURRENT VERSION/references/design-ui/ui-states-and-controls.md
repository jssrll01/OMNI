# UI STATES AND CONTROLS SKILLS

## LOADING STATES & ANIMATED FEEDBACK
- Replace blank screens, frozen UIs, and generic plain-text "Loading..." messages with polished, layout-matched loading states.
- Provide smooth, lightweight skeleton loaders (shimmer/pulse animation) shaped to mirror the exact geometry of incoming cards, tables, lists, avatars, and hero sections to eliminate Cumulative Layout Shift (CLS).
- Use contextual loading indicators for actions and transitions:
  - Button-level inline spinners/progress states with disabled double-submit protection
  - Top progress bar or subtle route transition indicator for page navigation
  - Progressive image placeholders (blur-up or subtle neutral shimmer) with explicit aspect ratios
  - Smooth fade/slide-in reveal once real data mounts
- Respect `prefers-reduced-motion: reduce` by swapping continuous shimmer/pulse animations for static subtle opacity states.
- Include graceful timeout, empty-state, and retry UI fallbacks if loading stalls or fails.

## CUSTOM UI CONTROLS (NO NATIVE SYSTEM CHROME)
- Do not rely on raw, unstyled OS/browser-default form controls (native `<select>` dropdown menus, default date/time pickers, browser `alert()`/`confirm()`/`prompt()` dialogs, default checkboxes/radios, or ugly system scrollbars) in user-facing interfaces.
- Build cohesive, theme-matched custom components styled to match the project's exact color tokens, typography, border radius, and shadow scale:
  - Custom Dropdowns / Select Menus (searchable/grouped when needed, animated open/close, active check indicator, click-outside & `Escape` dismissal)
  - Custom Buttons & Action States (hover, active, focus-visible ring, disabled, and loading states)
  - Custom Modals, Confirmation Dialogs, and Drawers (replacing `window.alert/confirm/prompt`)
  - Custom Toast Notifications (stackable, dismissible, auto-timeout with pause-on-hover)
  - Custom Toggles, Checkboxes, Radio Cards, Sliders, Date Pickers, and Tab Switchers
  - Subtle custom scrollbars and focus rings that stay clean across browsers
- Every custom control must preserve full keyboard accessibility (`Tab`, `Enter`/`Space`, `Arrow` keys, `Escape`), proper ARIA roles/attributes (`role="listbox"`, `aria-expanded`, `aria-selected`), and crisp focus-visible outlines so custom styling never sacrifices usability.
