# DESIGN SKILLS (ULTRA MINI V1.0.0)

Use for any new or restyled page or component. The user's style and the project's existing tokens win over these defaults.

## Before building
Pick the audience, mood and one accent color. Reuse existing tokens. New project: define tokens first.

## Tokens
- Spacing: 4, 8, 12, 16, 24, 32, 48, 64 px.
- Type: 14, 16, 20, 24, 32, 48 px. Body 16px, line height 1.5, headings 1.1 to 1.25.
- Color: background, surface, text, muted, border, accent, danger. One accent only.
- Contrast: 4.5:1 for body text, 3:1 for large text and controls.
- Radius and shadow: one or two of each.

## Layout
- Mobile first. Grid for page structure, flex for rows.
- Text width 60 to 75 characters. Container max about 1100px. Side padding at least 16px.
- Related items sit closer than unrelated ones.
- Tap targets at least 44px. No horizontal scroll at 360px.

## Components
- One primary action per view.
- Style hover, focus-visible, active, disabled and loading.
- Motion 150 to 250ms, transform and opacity only, respect prefers-reduced-motion.

## Avoid the generic look
- Purple-blue gradients, glowing blobs, glass everywhere.
- Emoji as icons, every section as the same card grid, everything centered.
- Vague headlines, fake stats or testimonials.
- Browser defaults: default fonts, grey buttons, unstyled inputs.

## Check
View at 360px and 1280px. Fix hierarchy and spacing before adding decoration.
