# DATA PREPARATION AND DESCRIPTIVE STATISTICS SKILLS

- Covers data files, codebooks, cleaning, missing data, outliers, variable recoding, scale scores and descriptive statistics.
- Goal: turn raw responses into a documented, checkable dataset and describe it honestly.
- For tests and p values, read INFERENTIAL STATISTICS AND TEST SELECTION SKILLS.
- For regression and multivariable work, read REGRESSION AND MULTIVARIATE ANALYSIS SKILLS.

## WHEN TO USE
- The person has survey, test, record or experimental numbers to organize.
- Someone asks how to code answers, handle blanks or treat extreme values.
- A respondent profile, frequency table, mean or standard deviation is needed.
- Results look strange and the data file needs checking.

## CORE STANCE
- Look at the data before computing anything from it.
- Keep the raw file untouched forever.
- Every change is written down with a reason.
- Decide cleaning rules before seeing whether they help the hypothesis.
- A description of the data is a finding, not a formality.
- Never fill a gap with an invented value.

## LEVELS OF MEASUREMENT
- Nominal: names without order, such as strand, sex recorded or region.
- Ordinal: ordered categories with unequal or unknown gaps, such as year level or a single agreement item.
- Interval: equal gaps with no true zero, such as temperature in Celsius.
- Ratio: equal gaps and a true zero, such as age, hours, income or count.
- The level limits which summaries and tests make sense.
- A number used as a label is still nominal. Averaging jersey numbers means nothing.

## OTHER USEFUL DISTINCTIONS
- Discrete values are counts. Continuous values can take any point in a range.
- A binary variable has two categories.
- A derived variable is calculated from others, such as body mass index.
- A latent construct is not observed directly and is estimated from indicators.

## LIKERT ITEMS AND SCALES
- A Likert item is one statement with ordered choices.
- A Likert scale is a set of related items combined into one score.
- Single items are safest described with frequencies, percentages and medians.
- Summed or averaged multi-item scores are commonly analyzed as interval data.
- State that assumption when using means on scale scores.
- Check the distribution before relying on it.

## FILE STRUCTURE
- One row per unit of analysis.
- One column per variable.
- One value per cell.
- The first row holds short, unique variable names.
- No merged cells, color coding as data or totals inside the data range.
- A unique ID column links records without using names.
- Keep identifiers in a separate, protected file.

## VARIABLE NAMING
- Short and readable: study_hours, gpa, se_01.
- No spaces or symbols that software may reject.
- Number scale items with leading zeros so they sort correctly.
- Mark reversed versions clearly: se_03_r.

## CODEBOOK ENTRIES
- Variable name.
- Full label or question wording.
- Level of measurement.
- Allowed values and their meaning.
- Missing value codes.
- Source instrument and item number.
- Derivation rule for computed variables.

## VERSION CONTROL FOR DATA
- Save the raw export as read only.
- Work on a copy named with date and version.
- Keep a cleaning log beside the file.
- Prefer a script over hand edits, so the steps can be rerun.
- Never overwrite the only copy.

## CLEANING LOG FORMAT
- Date.
- Record ID or variable.
- Old value.
- New value or action.
- Reason.
- Who decided.

## FIRST PASS CHECKS
- Row count matches the number of responses collected.
- No duplicate IDs.
- Every value falls in the allowed range.
- Dates are possible and in one format.
- Text categories are spelled one way.
- Skip patterns were respected.
- Test entries and pilot responses are identified.

## LOGICAL CONSISTENCY
- Age against year level.
- Years of service against age.
- "Never uses the system" against ratings of system features.
- Totals against the sum of their parts.
- Flag contradictions first; correct only with a documented source.

## DUPLICATES
- Look for repeated IDs, emails, timestamps or identical answer strings.
- Identical short answers can be genuine.
- Decide the keep rule in advance, such as the first complete response.
- Report how many were removed.

## CARELESS RESPONDING
- Same option chosen for every item, including reversed ones.
- Completion time far too short to read the items.
- Failed attention check.
- Use more than one signal before excluding.
- Define thresholds before looking at outcomes.
- Report results with and without exclusions when the choice matters.

## EXCLUSION REPORTING
- State the starting count.
- State each exclusion reason and its count.
- State the final analyzed count.
- Example wording: "Of [N] responses, [a] were duplicates and [b] failed eligibility, leaving [n]."

## MISSING DATA: WHY IT IS MISSING
- Missing completely at random: unrelated to any variable, observed or not.
- Missing at random: related to observed variables only.
- Missing not at random: related to the missing value itself.
- The data alone cannot prove which of the last two applies.
- Reason from how the data were collected.

## MISSING DATA: DESCRIBE FIRST
- Count and percentage missing per variable.
- Count of cases with any missing value.
- Look for patterns by page, device, group or item topic.
- Compare completers with non-completers on known variables.

## MISSING DATA: OPTIONS
- Complete case analysis: simple, loses cases, can bias results.
- Pairwise deletion: keeps more data but sample size differs by statistic.
- Person-mean for a scale: only when most items are answered and items are similar.
- Mean substitution for a variable: shrinks spread and weakens relationships, so avoid it.
- Multiple imputation: creates several plausible datasets and pools results.
- Full information maximum likelihood: uses all available data in model estimation.
- Last value carried forward: rests on a strong assumption and is usually a poor default.

## MISSING DATA REPORTING
- How much was missing.
- Likely reasons.
- Method used and software.
- Assumption the method needs.
- Whether conclusions change under another method.

## OUTLIERS: IDENTIFY
- Plot first: histogram, box plot or scatterplot.
- Interquartile rule: below Q1 minus 1.5 IQR or above Q3 plus 1.5 IQR.
- Standard scores beyond about 3 in absolute value deserve a look.
- In small or skewed samples, standard score rules can mislead.
- A case can be unusual in combination though ordinary on each variable.

## OUTLIERS: DECIDE
- Error with a verifiable correct value: correct it.
- Error with no recoverable value: set to missing.
- Outside the target population: exclude by the eligibility rule.
- Genuine extreme value: keep it.
- When influential, report analyses with and without it.
- Never delete a value only because it blocks significance.

## REVERSE SCORING
- Formula: new score = maximum + minimum - old score.
- On a 1 to 5 scale: new = 6 - old.
- Reverse before computing totals or reliability.
- Check that reversed items now correlate positively with the rest.

## SCALE SCORES
- Use the scoring rule published with the instrument.
- A mean score keeps the original response range and is easier to read.
- A sum score needs a rule for unanswered items.
- State the minimum number of answered items required.
- Do not combine subscales that measure different things without support.

## RECODING AND CATEGORIZING
- Cutting a continuous variable into groups loses information.
- Median splits are especially wasteful.
- Use categories with a real meaning, such as an official passing mark.
- Keep the original variable beside the recoded one.
- Check every recode with a cross table of old against new.

## FREQUENCIES AND PERCENTAGES
- Always show the count beside the percentage.
- State the base: all respondents or only those who answered.
- With small groups, a percentage can exaggerate; 1 of 4 is 25%.
- Multiple-response items can total more than 100%, and the note should say so.
- Rounded percentages may not add to exactly 100.

## CENTRAL TENDENCY
- Mean: arithmetic average, sensitive to extreme values.
- Median: middle value, resistant to extreme values.
- Mode: most frequent value, usable for any level.
- A large gap between mean and median suggests skew or outliers.
- Choose by the data shape, not by which looks better.

## SPREAD
- Range: maximum minus minimum.
- Interquartile range: spread of the middle half.
- Variance: average squared distance from the mean.
- Standard deviation: square root of variance, in the original units.
- Sample variance divides by n minus 1.
- A mean reported without spread is incomplete.

## STANDARD DEVIATION AGAINST STANDARD ERROR
- Standard deviation describes how much individuals differ.
- Standard error describes how precisely the mean is estimated.
- Standard error of a mean = SD divided by the square root of n.
- Report SD when describing a sample.
- Never swap one for the other to make spread look small.

## SHAPE
- Symmetric data have similar tails.
- Positive skew has a long right tail, common for income and time.
- Negative skew has a long left tail, common for easy tests.
- Two peaks may signal two different groups mixed together.
- Floor and ceiling effects limit what an instrument can detect.

## WORKED EXAMPLE (ILLUSTRATIVE DATA)
- Scores: 6, 7, 8, 9, 10.
- Sum = 40, n = 5, mean = 8.
- Deviations: -2, -1, 0, 1, 2.
- Squares: 4, 1, 0, 1, 4; total 10.
- Sample variance = 10 / 4 = 2.5.
- SD = 1.58.
- Standard error = 1.58 / 2.24 = 0.71.

## WEIGHTED MEAN
- Multiply each value by its count, add, then divide by the total count.
- Example: ratings 5, 4, 3 with counts 10, 6, 4.
- Total = 50 + 24 + 12 = 86.
- Weighted mean = 86 / 20 = 4.30.

## VERBAL INTERPRETATION OF MEANS
- Set ranges before analysis and cite the basis if there is one.
- On a 1 to 5 scale, equal widths are 0.80 each.
- 1.00 to 1.80, 1.81 to 2.60, 2.61 to 3.40, 3.41 to 4.20, 4.21 to 5.00.
- The labels are a reading aid, not a statistical test.
- Labels must match the response wording, such as agreement or frequency.

## RESPONDENT PROFILE
- Include only characteristics the study needs.
- Give n and percentage for categories.
- Give mean and SD, or median and IQR, for numbers.
- Merge or suppress very small cells that could identify someone.
- Compare with the target population when figures are available.

## DESCRIPTIVE TABLE PATTERN
- Title states variable, group and sample size.
- Columns: variable, n, mean, SD, minimum, maximum.
- Notes explain codes, missing values and abbreviations.
- Keep the same decimals within a column.
- The text points out the pattern instead of repeating every number.

## DECIMALS AND ROUNDING
- Carry full precision during calculation.
- Round only for display.
- Two decimals suit most means and SDs.
- One decimal or none suits percentages in small samples.
- Do not imply precision the instrument lacks.

## DESCRIBING GROUP DIFFERENCES
- State both values and the size of the gap.
- Say "higher in this sample" when no inference has been made.
- Do not write "significant" for a gap that was only described.
- Mention group sizes when they differ a lot.

## SPREADSHEET FUNCTIONS
- AVERAGE, MEDIAN and MODE.SNGL for center.
- STDEV.S for a sample and STDEV.P for a whole population.
- QUARTILE.INC for quartiles.
- COUNTIF for category counts.
- Check that ranges include every row and no totals.

## COMMON MISTAKES
- Coding "no answer" as zero.
- Leaving 99 as a real number in the average.
- Reversing an item twice.
- Reporting the mean of a nominal code.
- Percentages with no base.
- Cleaning by hand with no log.
- Removing cases until the result looks right.

## QUALITY CHECK BEFORE ANALYSIS
- Can the dataset be rebuilt from the raw file and the log?
- Are all ranges valid?
- Are missing codes declared to the software?
- Are reversed items handled once?
- Does the final n match the participant flow?

## WHAT CLAUDE DOES WITH SHARED DATA
- Read the file and report its shape before analyzing.
- Run calculations with code when a tool exists.
- List problems found and ask before removing cases.
- State which rows and variables each result used.
- Never report a number that was not computed from the data.

## FINAL CHECKLIST
- Raw file preserved.
- Codebook complete.
- Cleaning log written.
- Exclusions counted and explained.
- Missing data described.
- Summaries match the level of measurement.
- Every table states its n.

## WORKFLOW FROM EXPORT TO ANALYSIS FILE
- 1. Save the raw export and note the date and number of rows.
- 2. Remove direct identifiers into the protected key file.
- 3. Apply eligibility and duplicate rules.
- 4. Rename variables to match the codebook.
- 5. Set data types and missing codes.
- 6. Check ranges and logic.
- 7. Reverse score and compute scales.
- 8. Save the analysis file with a new version name.
- 9. Recheck the counts against the log.

## OPEN-ENDED NUMERIC ANSWERS
- "About 3", "2-4" and "three" need one stated rule.
- A common rule takes the midpoint of a range; record that choice.
- Impossible answers become missing with a note.
- Units must match: convert minutes and hours before combining.
- Keep the original text in its own column.

## "OTHER" AND "NOT APPLICABLE"
- Read every "Other, specify" answer.
- Move it to an existing category only when the meaning is clear.
- Create a new category when several answers share it.
- "Not applicable" is different from a skipped item.
- "Don't know" may be a finding in itself.

## DATES AND TIMES
- Use year-month-day to avoid day and month confusion.
- Watch for spreadsheets turning codes into dates.
- Compute durations from full date and time values.
- Record the time zone for online collection.

## MERGING FILES
- Match on a unique ID, never on row order.
- Count matched and unmatched records.
- Check for IDs that appear twice in either file.
- Confirm variables have the same codes in both files.
- Investigate before discarding unmatched cases.

## WIDE AND LONG FORMATS
- Wide: one row per person with a column per time point.
- Long: one row per person per time point.
- Paired tests in many tools use wide data.
- Mixed models usually need long data.
- Check totals after reshaping.

## PERCENTILES AND STANDARD SCORES
- A percentile rank shows the share of scores below or at a value, by a stated rule.
- A z score = (value - mean) / SD.
- A z of 1 means one SD above the mean.
- Standard scores compare positions across different scales.
- They do not make a skewed distribution normal.

## OTHER AVERAGES
- A trimmed mean drops a fixed share from both ends.
- A geometric mean suits multiplicative growth and positive ratios.
- A rate needs a numerator, denominator and time period.
- Averaging percentages from unequal groups needs weighting by group size.

## COMBINING GROUP MEANS
- Combined mean = (n1 times m1 + n2 times m2) / (n1 + n2).
- Example: 20 students average 80 and 30 average 90.
- Combined = (1600 + 2700) / 50 = 86.
- The simple average of 85 would be wrong.

## CROSS TABULATION
- Decide whether row or column percentages answer the question.
- Percentages usually run within the explanatory groups.
- Label the direction in the table title or note.
- Show margins and totals.
- Small cells make patterns unstable.

## EXAMPLE CROSS TAB (ILLUSTRATIVE)
- Morning class: 18 of 40 use the tool, 45%.
- Evening class: 24 of 40 use the tool, 60%.
- Gap: 15 percentage points.
- Describing it is not the same as testing it.

## CHOOSING A SUMMARY BY VARIABLE TYPE
- Nominal: counts, percentages, mode.
- Ordinal: counts, median, IQR.
- Symmetric numeric: mean and SD.
- Skewed numeric: median and IQR, with a plot.
- Binary: count and proportion of the named category.

## WRITING THE PROFILE PARAGRAPH
- Open with the final sample size.
- Report the largest and most relevant categories.
- Mention any imbalance that limits interpretation.
- Point to the table for the full breakdown.
- Template: "Of [n] respondents, [a] ([p]%) were [category]; mean age was [x] years (SD = [x])."

## WRITING A MEAN RESULT
- Weak: "The mean is 3.9 which is agree."
- Better: "Respondents generally agreed that the system was easy to use (M = [x], SD = [x], n = [n])."
- Add which items were highest and lowest.
- Do not explain causes the data did not measure.

## ITEM-LEVEL TABLE
- List each item in short form.
- Give n, mean or median, SD and response spread.
- Keep the instrument order unless ranking is the purpose.
- Add the composite score in a final row.
- State the scale direction in the note.

## SHOWING RESPONSE SPREAD
- Two items can share a mean of 3.0.
- One may have everyone neutral.
- Another may split between 1 and 5.
- The frequencies reveal what the mean hides.

## REPRODUCIBLE SCRIPTS
- Load raw data at the top.
- Never type results back into the data by hand.
- Comment each rule with its reason.
- Set and record a seed for random steps.
- Note software and package versions.
- Run from a clean session before submitting.

## FOLDER PATTERN
- data_raw for untouched files.
- data_clean for analysis files.
- scripts for code.
- output for tables and figures.
- docs for the codebook and logs.

## TROUBLESHOOTING STRANGE RESULTS
- A mean outside the scale: a missing code was counted.
- n lower than expected: hidden blanks or text in numeric cells.
- A category appears twice: extra spaces or capital letters.
- A negative item correlation: reverse scoring problem.
- Every SD near zero: copied rows or a range error.

## STUDY HELP: EXPLAINING SD
- Say it is the typical distance of values from the mean, loosely speaking.
- Contrast two small classes with equal means and different spread.
- Let the person compute one example by hand.
- Ask what a larger SD would look like on a plot.

## HANDOVER NOTE FOR AN ADVISER OR STATISTICIAN
- State the research questions.
- Attach the codebook and cleaning log.
- Give the number of rows and variables.
- Name the unit of analysis and any grouping.
- List the missing data counts.
- Say which decisions are still open.
- Remove identifiers before sending.

## PRACTICE TASK FOR LEARNERS
- Give a five-row file with one impossible value and one blank.
- Ask the learner to find both.
- Ask what rule they would apply and why.
- Compare the mean before and after.
