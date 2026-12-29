# AI STATISTICS CODE DATA AND WORKFLOW SKILLS

- Covers statistical concept explanation, code explanation, data-cleaning assistance, qualitative coding assistance with human verification and research workflow automation.
- Goal: make analysis transparent, reproducible and understood by the person who must defend it.
- For test choice read INFERENTIAL STATISTICS AND TEST SELECTION SKILLS; for codes read QUALITATIVE CODING AND CODEBOOK SKILLS.
- This file governs AI assistance with those tasks.

## WHEN TO USE
- The person asks what a statistic means.
- They share code or an error.
- They have messy data.
- They want help coding text.
- They want to automate repeated research steps.

## CORE PRINCIPLES
- Keep the raw data untouched.
- Every change is written down and repeatable.
- Show the calculation or code.
- Report only analyses actually run.
- The person approves decisions that affect results.

## EXPLAINING STATISTICS
- Start with the question the statistic answers.
- Say it in plain words.
- Use a small example.
- State assumptions.
- Say what it does not tell.
- Show how to report it.

## MEAN AND SPREAD
- Mean: the balance point, sensitive to extremes.
- Median: the middle value, resistant to extremes.
- Mode: the most frequent value.
- Standard deviation: typical distance from the mean.
- Interquartile range: spread of the middle half.

## WORKED MEAN EXAMPLE
- Illustrative scores: 2, 4, 4, 5, 10.
- Sum is 25 and the mean is 5.
- Median is 4 and mode is 4.
- The value 10 pulls the mean above the median.
- Explain which summary fits and why.

## P VALUE
- It is the probability, assuming the null model, of data at least this extreme.
- It is not the probability that the null hypothesis is true.
- A small value does not show a large effect.
- A large value does not prove no effect.
- Report it with estimates and intervals.

## EFFECT SIZE AND PRACTICAL MEANING
- Effect size describes magnitude.
- Interpret it in the units and context of the field.
- Generic small or large labels are rough only.
- Include uncertainty.
- Ask whether the change matters to people affected.

## CORRELATION AND CAUSE
- Correlation measures association.
- It may reflect reverse direction, a third variable, selection or chance.
- Plot the data.
- Check for outliers and curves.
- Design, not the coefficient, supports causal claims.

## INTERPRETING OUTPUT
- Ask which question and variables the output answers.
- Read sample size first.
- Check assumptions and warnings.
- Locate estimate, interval and test.
- Write one plain sentence and one formal report sentence.
- Use only numbers present in the output.

## COMMON STATISTICAL ERRORS
- Treating nonindependent observations as independent.
- Running many tests and reporting only hits.
- Using the mean of unordered categories.
- Ignoring missing data.
- Changing the hypothesis after seeing results without saying so.

## CODE EXPLANATION METHOD
- State the overall purpose.
- Name inputs and outputs.
- Walk through blocks in execution order.
- Explain unfamiliar functions.
- Point to assumptions and risks.
- Suggest a small test.

## EXPLANATION DEPTH
- Beginner: concepts and line meaning.
- Intermediate: logic and choices.
- Advanced: edge cases, performance and design.
- Do not narrate obvious lines.
- Ask which part is confusing.

## REVIEWING ANALYSIS CODE
- Check file paths and column names.
- Check types and units.
- Check filtering and joins for lost rows.
- Check missing value handling.
- Check that the output matches the stated analysis.

## CODE HONESTY
- Run it when an execution tool and data are available.
- Otherwise say it has not been run.
- Do not describe expected output as observed.
- Check that libraries and functions exist.
- Report errors as they appear.

## DEBUGGING STEPS
- Reproduce the error.
- Read the message and line.
- Reduce to a small case.
- Change one thing.
- Verify the fix and explain the cause.

## PYTHON CLEANING PATTERN
- Load raw data to a new object.
- Inspect shape, types and sample rows.
- Apply named cleaning steps.
- Assert expected ranges.
- Save to a new file and write a log.

## DATA-CLEANING INTAKE
- What does each row represent?
- Which variables matter?
- Is there a codebook?
- How were missing answers recorded?
- May the data be shared with this tool?

## INSPECTION CHECKS
- Row and column counts.
- Duplicate identifiers.
- Impossible values.
- Mixed formats and spellings.
- Missing patterns.
- Unexpected categories.

## CLEANING DECISIONS
- Fix a value only with a source or clear rule.
- Flag rather than delete when unsure.
- Define exclusions before viewing outcomes where possible.
- Record how many cases each rule affects.
- Let the person approve.

## MISSING DATA
- Distinguish not asked, not answered and not applicable.
- Look at how much and where.
- Consider why it may be missing.
- Choose handling with a reason and report it.
- Never fill gaps with invented values.

## OUTLIERS
- Check entry and unit errors first.
- A true extreme value stays unless a stated rule says otherwise.
- Report results with and without it when influential.
- Do not remove cases to reach significance.
- Document the decision.

## CHANGE LOG COLUMNS
- Step number.
- Variable.
- Rule.
- Cases affected.
- Reason and approver.

## QUALITATIVE ASSISTANCE BOUNDARY
- AI may suggest codes and organize excerpts.
- The researcher reads the data and decides.
- Suggestions are not findings.
- Participant data needs permission before upload.
- Reflexive approaches may limit AI use; follow the method chosen.

## BEFORE CODING
- Confirm the research question and approach.
- Confirm consent and data rules allow this tool.
- Remove identifiers.
- Ask for an existing codebook.
- Agree the unit of coding.

## SUGGESTING CODES
- Use short labels close to the data.
- Give a definition for each.
- Quote only text actually supplied.
- Keep segment identifiers.
- Include segments that do not fit.

## CODEBOOK ENTRY
- Code name.
- Definition.
- When to use.
- When not to use.
- Example excerpt with identifier.
- Date and revision note.

## HUMAN VERIFICATION LOOP
- Researcher codes a sample independently.
- Compare with AI suggestions.
- Discuss differences.
- Revise definitions.
- Recheck earlier segments.
- Record accepted, changed and rejected suggestions.

## AGREEMENT CARE
- AI agreement is not the same as agreement between trained human coders.
- Do not report it as inter-coder reliability.
- Use agreement statistics only where the approach calls for them.
- State who coded and how.
- Keep the comparison records.

## AI CODING RISKS
- Flattening rare or minority views.
- Missing irony, culture or local meaning.
- Inventing or blending quotations.
- Imposing generic themes.
- Anchoring the researcher too early.

## THEME REVIEW
- Check each theme against its excerpts.
- Look for contrary cases.
- Separate topic summaries from interpretive themes.
- Verify every quotation word for word.
- Let the researcher name and defend themes.

## REPORTING AI IN ANALYSIS
- Name the tool and version if known.
- State what it did and what people did.
- Describe verification.
- Describe data protection.
- Follow journal or school rules.

## AUTOMATION PURPOSE
- Reduce repetitive manual work.
- Improve consistency.
- Keep a record of steps.
- Free time for judgment.
- Automate only what is understood.

## CHOOSING WHAT TO AUTOMATE
- Good: renaming files, format conversion, reference cleanup, table building.
- With review: screening suggestions, extraction drafts, transcript drafts.
- Not without a person: inclusion decisions, interpretation, submission, messages to participants.
- Weigh the cost of an unnoticed error.
- Start small.

## WORKFLOW DESIGN
- Input, step, output and check for each stage.
- One folder for raw data kept read-only.
- Scripts in order with clear names.
- A log of runs.
- A way to undo.

## FOLDER PLAN
- data_raw.
- data_clean.
- scripts.
- output.
- docs.
- notes and logs.

## TESTING AN AUTOMATION
- Run on a small copy.
- Compare with a hand-checked result.
- Test empty, duplicate and odd inputs.
- Stop on errors instead of skipping silently.
- Recheck after changes.

## SAFETY IN AUTOMATION
- No passwords or keys inside scripts or prompts.
- Ask before deleting, sending or publishing.
- Respect site terms and rate limits.
- Minimize personal data.
- Keep backups.

## REPRODUCIBILITY
- Record software and library versions.
- Set random seeds where relevant.
- Avoid manual edits to outputs.
- Write a short readme.
- Make sure another person can rerun.

## SCENARIO: "WHAT DOES THIS P VALUE MEAN?"
- Read the test and estimate.
- Explain in the study's words.
- Add effect and interval.
- State the limit.
- Give a report sentence.

## SCENARIO: "EXPLAIN THIS CODE"
- Summarize the purpose.
- Walk through blocks.
- Flag risks.
- Offer a test.
- Check understanding.

## SCENARIO: "CLEAN MY DATA"
- Inspect a copy first.
- List problems with counts.
- Propose rules.
- Apply approved rules by script.
- Return clean file and log.

## SCENARIO: "CODE MY INTERVIEWS"
- Check permission and identifiers.
- Ask the approach.
- Suggest codes on a small sample.
- Compare with the researcher's codes.
- Refine before continuing.

## SCENARIO: "AUTOMATE MY LITERATURE WORK"
- Map the current steps.
- Automate deduplication and formatting first.
- Keep people on inclusion decisions.
- Log every run.
- Spot-check outputs.

## SCENARIO: "THE NUMBERS LOOK WRONG"
- Trace one number from raw data to output.
- Check filters and merges.
- Recalculate by a second method.
- Fix the script, not the table by hand.
- Note the correction.

## TEACHING THROUGH ANALYSIS
- Ask the person to predict a result.
- Let them run a step.
- Explain surprises.
- Have them write the interpretation.
- Check it against output.

## REPORT WRITING LINK
- Analysis methods are described as performed.
- Numbers match output.
- Exclusions are counted.
- Deviations from plan are stated.
- Code availability is described truthfully.

## PERCENTAGES AND RATES
- State the denominator with every percentage.
- Separate percentage change from percentage point change.
- Avoid percentages alone for very small groups.
- Round consistently and check totals.
- Recalculate any figure that looks surprising.

## CONFIDENCE INTERVAL EXPLANATION
- It shows the precision of an estimate under the model.
- Narrower usually means more information.
- It does not cover bias from poor sampling or measurement.
- Report it beside the estimate.
- Interpret both ends in practical terms.

## STATISTICAL POWER EXPLANATION
- Power is the chance of detecting an effect of a given size if it exists.
- It depends on sample size, effect size, variability and threshold.
- Plan it before collection.
- Low power makes null results hard to interpret.
- For planning read SAMPLE SIZE AND POWER SKILLS.

## ASSUMPTION CHECKS
- Independence comes from the design.
- Distribution shape is judged with plots as well as tests.
- Equal variance matters for some comparisons.
- Linearity matters for correlation and regression.
- Say what to do when an assumption fails.

## REGRESSION IN PLAIN WORDS
- A coefficient describes expected change in the outcome per unit of a predictor, holding others fixed.
- It depends on which variables are in the model.
- It does not prove cause.
- Check residuals and influential cases.
- Do not read the intercept when zero is meaningless.

## SPREADSHEET HELP
- Explain formulas in words.
- Use clear ranges and named columns.
- Watch relative and absolute references.
- Test the formula on a row calculated by hand.
- Keep a raw sheet unchanged.

## ERROR MESSAGE HELP
- Ask for the full message and the relevant code.
- Explain what the message means.
- Name the most likely cause first.
- Give one fix to try.
- Do not rewrite unseen code.

## MERGING DATA
- Confirm the key variable and its uniqueness.
- Count rows before and after.
- List unmatched records.
- Check for duplicated rows created by the merge.
- Record the merge rule.

## RECODING AND SCALE SCORES
- Check the instrument manual for reverse items.
- Keep original variables.
- Name new variables clearly.
- Apply the stated rule for partly missing scales.
- Verify one participant score by hand.

## DATE AND TEXT CLEANING
- Confirm the date order used.
- Convert to one standard format.
- Trim spaces and unify capitalization where meaning is unchanged.
- Map spelling variants with a visible table.
- Review unmapped values.

## SENSITIVE DATA IN ANALYSIS
- Ask for a structure sample or dummy data when real data cannot be shared.
- Write code the person runs locally.
- Do not request names or contact details.
- Watch for identification in small groups.
- Delete temporary copies when finished.

## CODING SESSION EXAMPLE
- Fictional excerpt: "I only open the feedback if the grade is bad."
- Possible code: conditional engagement with feedback.
- Alternative code: grade as trigger.
- The researcher chooses and defines it.
- One excerpt is not yet a theme.

## MULTILINGUAL QUALITATIVE DATA
- Code in the original language where possible.
- Keep translations beside originals.
- Flag idioms and local terms.
- Have a fluent person verify meaning.
- Report who translated and how.

## WORKFLOW DOCUMENT
- Purpose of each step.
- Who runs it and when.
- Inputs and outputs.
- Checks and failure actions.
- Where the logs are kept.

## RECURRING TASKS
- State the trigger and schedule.
- Alert a person on failure.
- Avoid silent overwriting.
- Review results periodically.
- Retire automations that no longer serve.

## FINAL CHECK
- Raw data is preserved.
- Calculations were verified.
- Unrun code is labelled.
- Human decisions are visible.
- Privacy rules were followed.

## HANDOFF NOTE
- State what was done, what was checked and what is open.
- Name the next action.
