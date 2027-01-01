# Skill architecture

A skill is a folder with `SKILL.md` and optional resources.

```
skill-name/
  SKILL.md          required: frontmatter + instructions
  references/       read on demand
  templates/ or assets/
  scripts/          optional deterministic code
```

## Progressive disclosure
1. `name` and `description`: always visible, drive activation.
2. `SKILL.md` body: loaded on activation. Keep under 500 lines.
3. Resources: loaded only when pointed to. State when to read each.

## Frontmatter
- `name`: lowercase, hyphens, matches folder, max 64 characters.
- `description`: what it does and when to use it, max 1024 characters.
Platform rules can change; check current documentation before release.

## Scope
One primary responsibility. A suite needs a thin router that points to focused modules.

## Layers
Core rules, domain knowledge, workflows, tool contracts, evaluation. Avoid circular references and keep one source of truth per rule.

## Decide: skill or not
Make a skill when the task recurs and needs knowledge or procedure the model would otherwise lack. Use a prompt for one-offs.

## Module contract
Purpose, exclusions, prerequisites, outputs, dependencies, fallback.
