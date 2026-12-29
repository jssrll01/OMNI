# MEASUREMENT UNITS AND ERROR ANALYSIS SKILLS

- Covers measurement, units, dimensional analysis, significant figures, uncertainty and error propagation.
- Goal: report every quantity with the right unit, honest precision and stated uncertainty.
- For scales and tests of people, read INSTRUMENT CONSTRUCTION AND VALIDITY SKILLS.

## WHEN TO USE
- A study measures physical or derived quantities.
- Units need converting or checking.
- A result needs an uncertainty or rounding rule.
- A learner studies laboratory methods.

## CORE STANCE
- A number without a unit is incomplete.
- No measurement is exact.
- More digits do not mean more accuracy.
- Never adjust readings to match expectation.

## MEASURAND
- Name exactly what is measured.
- State conditions such as temperature and time.
- A vague measurand makes uncertainty meaningless.

## LEVELS OF MEASUREMENT
- Nominal: names.
- Ordinal: order.
- Interval: equal differences, arbitrary zero.
- Ratio: true zero.
- The level limits meaningful operations.

## SI BASE UNITS
- Second, time.
- Meter, length.
- Kilogram, mass.
- Ampere, current.
- Kelvin, temperature.
- Mole, amount of substance.
- Candela, luminous intensity.

## DERIVED UNITS
- Newton = kg m/s^2.
- Joule = N m.
- Watt = J/s.
- Pascal = N/m^2.
- Hertz = 1/s.

## PREFIXES
- giga 10^9, mega 10^6, kilo 10^3.
- centi 10^-2, milli 10^-3.
- micro 10^-6, nano 10^-9.
- m and M differ by a factor of a billion.

## SYMBOL STYLE
- Symbols take no plural s.
- Leave a space between number and unit.
- Use kg, not Kg.
- Liter may be L.

## BINARY PREFIXES
- kB is 1,000 bytes; KiB is 1,024.
- Say which is meant.

## CONVERSION METHOD
- Multiply by factors equal to one.
- Cancel units.
- 72 km/h x 1000 m/km x 1 h/3600 s = 20 m/s.

## AREA AND VOLUME
- 1 m^2 = 10,000 cm^2.
- 1 m^3 = 1,000,000 cm^3 = 1,000 L.
- Raise the whole factor to the power.

## EXACT CONVERSIONS
- 1 inch = 2.54 cm.
- 1 pound = 0.45359237 kg.
- 1 mile = 1.609344 km.

## TEMPERATURE
- K = C + 273.15.
- F = 9C/5 + 32.
- A change of 1 C equals 1 K and 1.8 F.
- Do not take ratios of Celsius values.

## DIMENSIONS
- Length L, mass M, time T and others.
- Terms added must share dimensions.
- Arguments of logs and exponentials are dimensionless.

## DIMENSIONAL CHECK
- s = ut + at^2/2.
- Each term has dimension L.
- A failed check proves an error.
- A passed check does not prove correctness.

## DERIVING FORMS
- Pendulum period depends on length and gravity.
- Dimensions force T proportional to sqrt(L/g).
- The constant 2 pi needs theory.

## DIMENSIONLESS GROUPS
- Ratios such as Reynolds number.
- The Buckingham pi theorem counts independent groups.

## RATES AND DENOMINATORS
- Per person, per year or per person-year differ.
- Write the full compound unit.

## ACCURACY AND PRECISION
- Accuracy: closeness to the true value.
- Precision: closeness of repeats.
- A biased scale can be very precise.

## ERROR AND UNCERTAINTY
- Error is the unknown difference from truth.
- Uncertainty describes reasonable doubt.
- Mistakes are fixed, not folded into uncertainty.

## RANDOM AND SYSTEMATIC
- Random errors scatter and average down.
- Systematic errors shift and do not.
- Calibration addresses systematic ones.

## REPEATABILITY AND REPRODUCIBILITY
- Same conditions versus changed conditions.
- State which was assessed.

## RESOLUTION
- The smallest distinguishable step.
- For a digital step d, a uniform model gives u = d/sqrt(12).

## CALIBRATION
- Compare with a traceable standard.
- Record date and result.
- Check drift.

## TYPE A EVALUATION
- From repeated data.
- u = s/sqrt(n) for the mean.

## TYPE B EVALUATION
- From certificates, specifications or judgment.
- State the assumed distribution.

## WORKED REPEATS
- Readings 9.8, 10.0, 10.2, 10.0.
- Mean 10.0.
- s = 0.163.
- Standard uncertainty 0.082.

## COMBINED UNCERTAINTY
- Independent components add in quadrature.
- 0.3 and 0.4 give 0.5.

## EXPANDED UNCERTAINTY
- U = k u.
- k = 2 gives roughly 95% under normality and ample data.
- State k.

## SIGNIFICANT FIGURES
- Nonzero digits count.
- Zeros between them count.
- Leading zeros do not.
- Trailing zeros after a decimal point count.
- 1500 is ambiguous; use scientific notation.

## MULTIPLY AND DIVIDE
- Keep the fewest significant figures.
- 4.56 x 1.4 = 6.4.

## ADD AND SUBTRACT
- Keep the fewest decimal places.
- 12.11 + 0.3 = 12.4.

## EXACT NUMBERS
- Counts and defined factors do not limit figures.

## ROUNDING
- Round once, at the end.
- Keep guard digits.
- Some conventions round halves to even.

## REPORTING WITH UNCERTAINTY
- Give uncertainty to one or two figures.
- Match the value's decimal place.
- 10.00 +/- 0.08 s.
- Say what the +/- stands for.

## PROPAGATION PRINCIPLE
- For f(x,y), u_f^2 = (df/dx u_x)^2 + (df/dy u_y)^2.
- Assumes independence and small errors.
- Add covariance terms otherwise.

## SUMS AND DIFFERENCES
- Absolute uncertainties add in quadrature.
- Small differences of large numbers are fragile.

## PRODUCTS AND QUOTIENTS
- Relative uncertainties add in quadrature.

## POWERS
- Relative uncertainty of x^n is |n| times that of x.

## FUNCTIONS
- For ln x, u = u_x/x.
- For e^x, relative u = u_x.

## WORKED DENSITY
- m = 50.0 +/- 0.1 g and V = 20.0 +/- 0.2 cm^3.
- Density 2.50 g/cm^3.
- Relative parts 0.002 and 0.010.
- Result 2.50 +/- 0.03 g/cm^3.

## WORKED PERIMETER
- Sides 4.0 +/- 0.1 and 3.0 +/- 0.1 m.
- P = 14.0 m.
- u = sqrt(4(0.01) + 4(0.01)) = 0.28 m.

## WORKED PENDULUM
- g = 4 pi^2 L/T^2.
- L has 0.5% and T has 0.4%.
- g has sqrt(0.5^2 + 0.8^2) = 0.94%.

## WORST CASE
- Adding absolute values gives a bound.
- It is more cautious than quadrature.
- Say which was used.

## MONTE CARLO PROPAGATION
- Sample inputs and recompute.
- Good for nonlinear models.

## UNCERTAINTY BUDGET
- List source, value, distribution and contribution.
- Improve the largest first.

## COMPARING RESULTS
- Difference relative to combined uncertainty.
- Overlap alone is a crude check.

## OUTLIERS
- Investigate the cause.
- Do not delete only because it disagrees.

## DETECTION LIMITS
- Below the limit is not zero.
- State how censored values were handled.

## PERCENT ERROR AND DIFFERENCE
- Error compares with an accepted value.
- Difference compares two measurements with their mean.

## LAB NOTEBOOK
- Raw readings, units, instrument ID, date and conditions.
- Cross out, do not erase.

## COMMON ERRORS
- Mixing units.
- Reporting software digits.
- Confusing SD with uncertainty of the mean.
- Ignoring systematic error.

## TEACHING
- Have learners measure one object many times.
- Discuss why values differ.

## PRACTICE PROMPTS
- Convert 90 km/h. Answer: 25 m/s.
- Figures in 0.00420. Answer: three.
- Relative u of x^2 if x has 3%. Answer: 6%.

## WORKED UNIT CONVERSION
- Density 2.7 g/cm^3 equals 2,700 kg/m^3.
- Multiply by 1000 for this pair.

## WORKED DOSE OF SOLUTION
- A 0.5 mol/L solution of volume 0.2 L holds 0.1 mol.
- With molar mass 58.44 g/mol that is 5.84 g of sodium chloride.
- This is bench arithmetic, not medical dosing.

## WORKED FLOW
- 3 L per minute equals 5.0 x 10^-5 m^3/s.

## WORKED TIME
- 2.75 hours is 2 h 45 min, not 2 h 75 min.

## WORKED SPEED UNCERTAINTY
- d = 100.0 +/- 0.5 m and t = 12.5 +/- 0.1 s.
- v = 8.00 m/s.
- Relative parts 0.005 and 0.008.
- v = 8.00 +/- 0.08 m/s.

## WORKED CIRCLE AREA
- r = 5.0 +/- 0.1 cm.
- A = 78.5 cm^2.
- Relative u is 4%.
- A = 79 +/- 3 cm^2.

## WORKED MEAN WITH TWO SOURCES
- Random part 0.082 and calibration part 0.050.
- Combined is 0.096.
- More repeats shrink only the first.

## WORKED RESOLUTION
- A scale reading in 0.1 g steps.
- u from resolution is 0.029 g.

## WEIGHTED MEAN
- Weight each result by 1/u^2.
- Its uncertainty is 1/sqrt(sum of weights).
- Check that results agree first.

## CONSISTENCY STATISTIC
- Compare |a - b| with sqrt(ua^2 + ub^2).
- A large ratio suggests an unexplained effect.

## COVARIANCE IN PROPAGATION
- Shared calibration makes errors correlated.
- Differences may then cancel part of it.
- Ratios may too.

## TRACEABILITY
- An unbroken chain of calibrations to a standard.
- Record certificate numbers only from real documents.

## MEASUREMENT IN SOCIAL RESEARCH
- Constructs need indicators.
- Report reliability and standard error of measurement.
- SEM = SD sqrt(1 - reliability).
- SD 10 and reliability 0.84 give 4.

## LIKERT CAUTION
- Response codes are ordered labels.
- State the justification for averaging scores.

## DECIMALS IN SURVEYS
- With 20 people, one person is 5 points.
- Two decimals on such percentages mislead.

## TIMESTAMPS
- Record time zone.
- Use year-month-day order.

## COORDINATES
- Six decimals of degrees suggest precision near 0.1 m.
- Phone positions are usually far less accurate.
- This can also identify homes.

## CURRENCY
- Name currency and year.
- State the exchange rate source and date.

## NON-SI UNITS
- Minutes, hours, days, liters and tonnes are accepted for use with SI.
- Define local units such as sack or hectare-based yields.

## TABLES AND AXES
- Put units in headers.
- Keep decimals consistent down a column.

## GRAPHICAL UNCERTAINTY
- Show bars and define them.
- A line fit can report slope with uncertainty.

## STRAIGHT LINE FITS
- Residuals show whether a line suits.
- Extrapolated intercepts carry large uncertainty.

## BLANKS AND CONTROLS
- Blanks reveal background.
- Controls show the method works.

## BLINDING THE MEASURER
- It limits expectation effects.

## DUPLICATE ENTRY
- Enter data twice or check a sample.

## INSTRUMENT RECORDS
- Model, serial, range, resolution and settings.

## SAFETY AND LAB RULES
- Follow the institution's procedures.
- Do not improvise hazardous work.

## REVIEW QUESTIONS
- Are units on every value?
- Is uncertainty defined?
- Is precision believable for the instrument?

## REPORTING SENTENCE
- The mass was 50.0 g with standard uncertainty 0.1 g.
- Say how that uncertainty was obtained.

## WHEN INFORMATION IS MISSING
- Ask for instrument resolution.
- Offer formulas with symbols.
- Label assumed uncertainty.

## HONESTY RULES
- Never create replicate readings.
- Never tighten error bars to look better.

## EXPLAINING PLAINLY
- Uncertainty is the honest margin of doubt.
- It is not a confession of bad work.

## DIAGNOSING LEARNERS
- Rounding early is frequent.
- Compare both routes to show drift.

## LAST HABIT
- Unit, value, uncertainty, method.
- Check all four before sending.

## WORKED SIGNIFICANT SUM
- 23.456 g + 1.2 g + 0.05 g = 24.706 g.
- Report 24.7 g.

## WORKED LOG PROPAGATION
- x = 200 +/- 4.
- ln x = 5.298 +/- 0.020.

## WORKED PERCENT ERROR
- Measured 9.6 against accepted 9.81 m/s^2.
- Percent error is 2.1%.
- Compare it with the stated uncertainty.

## CHECKLIST FOR A METHODS SECTION
- Instrument, range and resolution.
- Calibration and conditions.
- Number of repeats.
- Uncertainty method.
- Rounding rule.

## FINAL REMINDER
- Precision is shown, accuracy is argued.

## WORKED AVERAGE OF RATES
- Two equal distances at 40 and 60 km/h average 48 km/h.
- Total distance over total time gives it.

## WORKED DIMENSION FIND
- Force equals k times speed squared.
- Then k has units of kg/m.

## WHEN SOURCES USE OTHER UNITS
- Convert to one system before comparing.
- Keep the original value in notes.
- State the factor used.

## MORE PRACTICE
- Convert 5 km to cm. Answer: 500,000 cm.
- Figures in 3.0 x 10^4. Answer: two.
