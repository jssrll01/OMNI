# Authoring a skill

## Steps
1. Collect 3 real requests the skill should handle.
2. Do them without the skill; note where results fail.
3. Write instructions that fix those failures.
4. Move detail into references.
5. Test triggering and output.
6. Revise and version.

## Writing style
Imperative, plain, with reasons. Teach judgment for cases you cannot list. Show one worked example for fragile formats.

## Good and weak descriptions
Weak: "Helps with documents."
Strong: "Drafts and reviews client proposals from notes, including scope, pricing table and terms. Use when the user mentions a proposal, quote or statement of work."

## Reference files
Name by content (`handoffs.md`, not `part2.md`). Add a contents list past 300 lines. Link directly from SKILL.md; avoid chains of references.

## Scripts
Use for repeatable exact work such as validation. Document inputs, outputs and side effects. Never embed secrets.

## Packaging
Zip the folder itself so `SKILL.md` sits at `skill-name/SKILL.md`. Install through the skill settings of the target product.

## Checklist
Valid frontmatter, all linked paths exist, no duplicated rules, no private data, tested on real requests, limits documented.
