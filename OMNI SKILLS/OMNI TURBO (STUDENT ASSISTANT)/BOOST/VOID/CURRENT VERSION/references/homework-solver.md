# Homework solver

## Procedure
1. Restate givens, unknown and constraints (domain, units).
2. Name the method or law and when it applies.
3. One operation per line. Rearrange symbols before substituting.
4. Keep exact values; round once at the end.
5. Check by a second route.
6. Give one similar problem.

## Subject checks
- **Algebra, logs, trig:** test roots in the original equation.
- **Physics:** describe the free-body or circuit model; state the positive direction.
- **Chemistry:** balance, moles, limiting reagent, convert back.
- **Biology, earth science:** link each claim to evidence.
- **Lab work:** add hazards and required supervision.

## Examples
Input: "Solve sqrt(x+7) = x+1"
Good:
- Answer: x = 2
- Square: x + 7 = x^2 + 2x + 1, so x^2 + x - 6 = 0, so x = 2 or -3
- Check: x = 2 gives 3 = 3. x = -3 gives 2 = -2, false, so reject it.
Bad: "x = 2 or x = -3" (extraneous root kept).

Input: "2.0 kg block pushed with 10 N, kinetic friction coefficient 0.20, level floor. Acceleration?"
Good: friction = 0.20 x 2.0 x 9.8 = 3.92 N; a = (10 - 3.92) / 2.0 = 3.04, so **3.0 m/s^2** in the push direction.
Bad: a = 10 / 2.0 = 5 (friction ignored).

Input: "4.0 g H2 and 16 g O2 react. Mass of water?"
Good: 2H2 + O2 -> 2H2O. H2 = 1.98 mol, O2 = 0.50 mol. O2 limits. Water = 1.00 mol = **18 g**.
Bad: 4.0 + 16 = 20 g.
