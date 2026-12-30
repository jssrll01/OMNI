---
name: standard-module-template
description: The canonical 16-field specification template for authoring, auditing, or upgrading any OMNI PEAK (Visual Staging) skill module so every file stays consistent, composable, and Claude-ready.
module: 41
series: OMNI PEAK — Visual Staging
---

# 41. STANDARD MODULE TEMPLATE

> **Core Doctrine:** Every standalone OMNI PEAK skill module must follow this **16-field standard contract**. Strict structural consistency lets Claude parse scope, triggers, required inputs, default tokens, failure guards, and acceptance tests deterministically across all 26 modules.

---

## 1. The Canonical 16-Field Module Template

Copy and fill every single field when creating or upgrading a skill module:

```markdown
---
name: omni-peak-stage-<module-slug>
description: <One crisp sentence stating exact capability, quantitative anchors, and trigger scope.>
version: 1.0.0
---

SKILL NAME: omni-peak-stage-<module-slug>
MODULE CATEGORY: FOUNDATION | DIMENSION | LIGHT AND FOCUS | LAYOUT | PRODUCTION | QUALITY
VERSION: 1.0.0
PURPOSE:
<Clear 1–3 sentence statement of the visual staging problem this module solves and the honest viewer outcome it achieves.>

TRIGGERS:
- <Exact user phrasing, asset type, or defect symptom that activates this module>
- <Secondary trigger condition>

INPUTS REQUIRED:
- <Asset, dimension, token set, or brief detail required before execution>
- <Optional inputs + safe default fallback behavior>

SCOPE:
- <What this module explicitly owns and controls>

OUT OF SCOPE:
- <Adjacent responsibilities delegated to sibling modules—prevents conflicting rules>

KEY CONCEPTS:
- <Visual attention psychology principle>
- <Optical, geometric, or production law>

TOKENS AND DEFAULT VALUES:
- `--token-name`: `<default value>` (range: `<min>` – `<max>`)

WORKFLOW:
1. <Ordered execution step>
2. <Validation gate check>
3. <Export / inspection step>

OUTPUTS:
- <Exact rendered image file(s), token config, alt text, or diagnostic note produced>

COMMON FAILURES:
- <Symptom> → <Root cause> → <Surgical fix>

QUALITY CHECKLIST:
- [ ] <Binary pass/fail criterion aligned with Module 37>
- [ ] <Hero purity / accessibility / truthfulness check>

TEST CASES:
- `T-01`: <Prompt / input scenario> → <Expected professional output>

RELATED MODULES:
- `omni-peak-stage-<upstream-or-companion-module>`
```

---

## 2. Field-by-Field Authoring Rules

| Field | Quality Standard |
| :--- | :--- |
| **`SKILL NAME`** | Exact kebab-case slug matching Module 40 (`omni-peak-stage-*`). |
| **`MODULE CATEGORY`** | Strictly one of the 6 canonical tiers (`FOUNDATION`, `DIMENSION`, `LIGHT AND FOCUS`, `LAYOUT`, `PRODUCTION`, `QUALITY`). |
| **`TRIGGERS`** | Concrete phrases and visual symptoms—never vague labels like `"design tasks"`. |
| **`INPUTS REQUIRED`** | Distinguish mandatory assets from safe defaults so Claude never stalls unnecessarily. |
| **`SCOPE` / `OUT OF SCOPE`** | Explicit boundaries prevent duplicate or contradictory overrides across stacked modules. |
| **`TOKENS AND DEFAULT VALUES`** | Always supply numeric defaults and sane ranges so renders stay deterministic. |
| **`COMMON FAILURES`** | Pair every symptom with a root cause and a single surgical fix (Module 36 format). |
| **`TEST CASES`** | Include at least one edge-case check (privacy, low-res, restraint, or surgical edit). |

---

## 3. Pre-Flight Template Audit Checklist

- [ ] All **16 standard fields** are present and explicitly populated.
- [ ] `SKILL NAME` and `MODULE CATEGORY` match Module 40 architecture.
- [ ] `OUT OF SCOPE` clearly names which sibling module handles adjacent rules.
- [ ] Numeric token defaults and safe ranges are declared explicitly.
- [ ] At least one verifiable `QUALITY CHECKLIST` item and one `TEST CASE` are included.
