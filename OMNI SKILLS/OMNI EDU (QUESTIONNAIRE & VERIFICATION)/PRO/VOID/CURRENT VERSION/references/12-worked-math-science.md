# Worked Playbooks: Math and Science

Each playbook shows the move, the solution, the check, and the usual wrong answer.

## 1. Percent change reversed
"A price rose 25% to 500. Original?" Original x 1.25 = 500, so 400. Check: 400 x 1.25 = 500. Wrong answer 375 takes 25% off the new price.

## 2. Average speed
"60 km/h out, 40 km/h back, same distance." Use total distance over total time: 2d / (d/60 + d/40) = 48 km/h. Wrong answer 50 averages the speeds.

## 3. Quadratic with context
"Area 24, length is 2 more than width." w(w+2) = 24, w = 4 or -6. Lengths are positive: 4 by 6.

## 4. Without replacement
"Two red from 3 red, 2 blue." 3/5 x 2/4 = 3/10. Wrong answer 9/25 assumes replacement.

## 5. At least one
"At least one head in 3 tosses." 1 - (1/2)^3 = 7/8.

## 6. Conditional probability
1% have a condition, sensitivity 90%, false positive rate 9%. In 10,000: 90 true positives, 891 false positives. P(condition | positive) = 90/981, about 9.2%. Wrong answer 90% swaps the conditional.

## 7. Integral with substitution
Integral of 2x(x^2+1)^3 from 0 to 1. u = x^2+1, bounds 1 to 2, u^4/4 gives (16-1)/4 = 15/4. Wrong answer 1/4 keeps old bounds.

## 8. Projectile
Launched at 20 m/s, 30 degrees, level ground, g = 9.8. Vertical speed 10 m/s, time 20/9.8 = 2.04 s, horizontal speed 17.3 m/s, range 35.3 m.

## 9. Limiting reagent
2H2 + O2 -> 2H2O with 5 mol H2 and 2 mol O2. 5/2 = 2.5, 2/1 = 2, so O2 limits; 4 mol water, 1 mol H2 left.

## 10. Dilution
M1V1 = M2V2. 2.0 M to 0.50 M, final 200 mL: take 50 mL stock, add water up to 200 mL.

## 11. Genetics
Aa x Aa: 1 AA : 2 Aa : 1 aa. P(affected recessive) = 1/4. Given unaffected, P(carrier) = 2/3, not 1/2.

## 12. Code trace
x = [1,2]; y = x; y.append(3). In Python, x is now [1,2,3] because both names point to one list.

## 13. Binary
101101 = 32+8+4+1 = 45.
