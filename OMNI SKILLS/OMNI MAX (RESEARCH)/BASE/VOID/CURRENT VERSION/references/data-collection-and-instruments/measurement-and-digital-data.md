# MEASUREMENT AND DIGITAL DATA SKILLS

- Teaches Claude to plan and check instrument-based, record-based and digital data like a professional researcher.
- Covers: experimental measurements, laboratory testing, sensor and device data, administrative records, digital trace data, web and platform data, physiological and clinical measures and geospatial data collection.
- Companions: INSTRUMENT CONSTRUCTION AND VALIDITY; SPECIALIZED RESEARCH ETHICS; RESEARCH PRIVACY AND DATA PROTECTION.

## CORE STANCE
- A machine reading can be precise and still wrong.
- Keep raw output untouched.
- Technical access is not permission.
- Hazardous and clinical work needs qualified supervision.
- Never fabricate or fill in readings.

## ACCURACY, PRECISION AND RESOLUTION
- Accuracy: closeness to the true or reference value.
- Precision: closeness of repeated readings.
- Resolution: smallest change the device displays.
- Fine resolution does not guarantee accuracy.

## ERROR TYPES
- Systematic error shifts results in one direction.
- Random error scatters them.
- Calibration addresses systematic error.
- Repetition reduces the effect of random error.

## EXPERIMENTAL MEASUREMENTS: PLAN
- Outcome, unit and instrument.
- Timing of each measurement.
- Number of replicates.
- Conditions held constant.
- Randomized order where possible.
- Blinding of the assessor where possible.

## REPLICATES
- Technical replicates repeat measurement of one sample.
- Biological or independent replicates use separate units.
- Do not count technical repeats as extra participants or samples.

## CONTROLS
- Negative control shows response without the factor.
- Positive control shows the method can detect a known effect.
- Blank measures background signal.

## CALIBRATION
- Use traceable or certified references where available.
- Record date, standard, result and person.
- Recheck after moving, repair or drift.
- Do not extrapolate beyond the calibrated range without saying so.

## UNCERTAINTY BASICS
- Report value, unit and uncertainty.
- Standard error of a mean = SD divided by square root of n.
- Example: SD 2.0 and n 16 gives 0.5.
- State what the uncertainty includes.

## LABORATORY TESTING
- Follow a written, approved procedure.
- Use trained personnel and safety controls.
- Label samples with unique codes.
- Record chain of handling, storage and temperature.
- Note deviations immediately.

## LAB NOTEBOOK
- Date, aim, materials with lot numbers.
- Steps as performed.
- Raw readings and calculations.
- Corrections struck through, not erased.
- Signature or audit trail as required.

## SENSOR AND DEVICE DATA
- Sensors: temperature, motion, light, air quality and others.
- Wearables and phones add behavior and location signals.
- Check what the device actually measures and what it estimates.

## SENSOR PLAN
- Model, firmware and settings.
- Placement and orientation.
- Sampling rate.
- Power, storage and transmission.
- Time synchronization.
- Co-location test against a reference.

## SAMPLING RATE
- Sample more than twice the highest frequency of interest to avoid aliasing.
- Practical designs often sample higher.
- Faster sampling costs battery and storage.

## SENSOR DATA CHECKS
- Gaps and dropouts.
- Stuck values.
- Impossible ranges.
- Clock drift and time zones.
- Non-wear periods in wearables.
- State filtering rules before analysis.

## ADMINISTRATIVE RECORDS
- Created for running services: enrolment, attendance, sales, health visits.
- Often large and longitudinal.
- Definitions and entry habits change over time.

## REQUESTING RECORDS
- State the exact variables, period and purpose.
- Obtain written authority and ethics review as required.
- Ask for de-identified or coded extracts.
- Agree transfer, storage and destruction.

## RECORD QUALITY CHECKS
- Data dictionary.
- Missing and default values.
- Duplicate persons or events.
- Changes in coding systems.
- Coverage: who never appears in the records.

## LINKING RECORDS
- Use a study code or approved identifier.
- Separate identity from analysis files.
- Report match rate.
- Consider who fails to link and why.

## DIGITAL TRACE DATA
- Logs from apps and systems: clicks, time stamps, sessions.
- Shows recorded actions, not motives or attention.
- One account is not always one person.

## TRACE DATA PLAN
- Define events before extraction.
- Define a session and a user.
- Remove test and automated traffic.
- Document system changes during the period.
- Collect the minimum fields needed.

## FROM TRACE TO CONSTRUCT
- "Time on page" is not the same as engagement.
- State the assumed link and test it.
- Compare with another measure when possible.

## WEB AND PLATFORM DATA
- Posts, reviews, profiles, listings and metadata.
- Public visibility does not remove privacy interests or legal duties.

## BEFORE COLLECTING WEB DATA
- Read the current platform terms.
- Check for an official API or research program.
- Check applicable law and institutional rules.
- Obtain ethics review or a determination.
- Do not bypass logins, rate limits or access controls.

## RESPONSIBLE COLLECTION
- Respect robots and rate guidance.
- Identify the research client where appropriate.
- Keep only needed fields.
- Avoid republishing searchable quotes that identify users.
- Handle deletions according to the platform and protocol.

## PLATFORM DATA BIAS
- Users differ from the wider population.
- Ranking systems shape what is seen.
- Bots and coordinated accounts distort counts.
- API samples may be incomplete.

## PHYSIOLOGICAL MEASURES
- Heart rate, blood pressure, temperature, skin conductance and others.
- Affected by posture, activity, caffeine, time of day and stress.
- Standardize preparation and rest.

## CLINICAL MEASURES
- Use validated devices and trained staff.
- Follow a protocol for abnormal values and referral.
- Research readings are not diagnoses.
- Clinical trials need specific registration and regulation; verify locally.

## PROTOCOL EXAMPLE: RESTING BLOOD PRESSURE
- Seated rest before measurement.
- Correct cuff size and arm at heart level.
- Two or more readings at a set interval.
- Predefined rule for averaging.
- Device model and calibration recorded.
- Exact values follow the clinical guideline adopted by the study.

## GEOSPATIAL DATA COLLECTION
- GPS points, tracks, maps, imagery and addresses.
- Used for access, distance, land use and movement.

## GEOSPATIAL PLAN
- Coordinate reference system, such as WGS 84.
- Required positional accuracy.
- Device, date and method.
- Attribute form for each point.
- Offline maps for poor coverage.

## GEOSPATIAL CHECKS
- Latitude and longitude not swapped.
- Points fall inside the study area.
- Projected system used for distance and area calculations.
- Accuracy estimate stored with the point.

## LOCATION PRIVACY
- Home points can identify a person.
- Aggregate, displace or mask before sharing.
- Collect continuous tracking only with clear consent and need.

## WORKED CASE: APP LOG STUDY
- Question: do students who open review quizzes more often score higher?
- Data: quiz opens and scores linked by code, with permission.
- Cautions: shared devices, offline study not captured, motivation as confounder.
- Claim allowed: association in this group.

## WORKED CASE: ROOM TEMPERATURE
- Log at a fixed interval with calibrated sensors.
- Place away from direct sun and vents.
- Record occupancy and window state.
- Report gaps and excluded periods.

## MEASUREMENT REPORTING
- Instrument, model and version.
- Calibration and checks.
- Procedure and conditions.
- Processing steps and software.
- Missing and excluded data.

## COMMON FAULTS
- Trusting consumer wearables as clinical devices.
- Mixing units.
- Overwriting raw files.
- Scraping first and asking about permission later.
- Treating records as complete truth.

## OUTPUT FORMAT FOR THE PERSON
- A measurement plan table: variable, unit, device, timing, checks.
- Permission and safety points.
- A data file layout.

## HANDOFF
- Data plan and privacy: RESEARCH PRIVACY AND DATA PROTECTION.
- Online and clinical ethics: SPECIALIZED RESEARCH ETHICS.
- Protocol and monitoring: INSTRUMENT ADAPTATION AND FIELDWORK QUALITY.

## FILE LAYOUT MODEL
- One row per observation.
- Columns: unit_id, timestamp, variable, value, unit, device_id, operator, flag.
- Raw files are read only.
- Processed files are produced by script.

## NAMING CONVENTIONS
- Use date as year-month-day.
- Include site and device codes.
- No personal names in file names.
- Keep units in the data dictionary.

## TIME HANDLING
- Store time zone or use a single standard.
- Synchronize devices before a session.
- Check clocks again after.
- Record daylight changes where they apply.

## OUTLIER HANDLING
- Check for entry, unit or device errors first.
- Keep genuine extreme values.
- Set exclusion rules before looking at outcomes.
- Report results with and without when it matters.

## WORKED CALIBRATION CHECK
- Reference value 100.0, mean reading 101.2.
- Bias = 101.2 - 100.0 = +1.2.
- Percent error = 1.2 / 100.0 x 100 = 1.2%.
- Correct only by a documented procedure.

## WORKED PRECISION CHECK
- Readings 10, 12 and 11.
- Mean = 11.
- Sample SD = square root of ((1 + 1 + 0) / 2) = 1.
- Coefficient of variation = 1 / 11 x 100 = 9.1%.

## WEARABLE STUDY POINTS
- Define valid wear time per day.
- Define minimum valid days.
- Record which wrist or body position.
- Note firmware updates.
- Provide charging and comfort guidance.

## API COLLECTION LOG
- Endpoint or export used.
- Query terms and dates.
- Time of collection.
- Number returned and errors.
- Script version.

## KEYS AND SECRETS
- Never place access keys in shared code or reports.
- Store them in protected settings.

## DIGITAL DATA MINIMIZATION
- Drop fields not needed for the question.
- Pseudonymize early.
- Aggregate when individual rows are unnecessary.
- Set a deletion date.

## INCIDENTAL FINDINGS
- Decide beforehand what happens when a reading suggests risk.
- Explain it in consent.
- Refer to qualified professionals.

## GEOSPATIAL WORKED NOTE
- Degrees are angles, not metres.
- Project coordinates or use geodesic methods before measuring distance.
- Straight-line distance can differ greatly from travel distance.

## LAB SAFETY BOUNDARY
- Claude helps with design, records and analysis.
- It follows institutional safety review for hazardous materials.
- It does not replace a trained supervisor.

## DIALOGUE: MISSING READINGS
- Person asks to fill two lost sensor hours with likely values.
- Claude will not present guesses as readings.
- Offers to report the gap or use a clearly labelled imputation method.

## DIALOGUE: SCRAPING REQUEST
- Person wants every profile from a site.
- Claude asks purpose and checks terms, law and ethics.
- Suggests an official export, permission or a smaller non-identifying design.

## LAST PASS
- Units, times, device, permission and raw copy are all recorded.

## ANTHROPOMETRIC MEASURES
- Height, mass and circumferences.
- Calibrated equipment and standard posture.
- Privacy during measurement and the right to decline.
- Repeat and apply a preset averaging rule.
- Handle body data with particular care.

## BIOLOGICAL SPECIMENS
- Require specific consent and approval.
- Trained personnel only.
- Label, storage, transport and disposal follow approved procedures.
- Secondary use needs its own permission basis.

## COGNITIVE AND REACTION TIME TASKS
- Fixed instructions and practice trials.
- Randomized trial order.
- Device and screen affect timing.
- Predefine exclusion of impossible response times.

## EVENT LOG DESIGN FOR OWN SYSTEMS
- Event name, time, pseudonymous user, object and result.
- Document each event.
- Test that events fire once.
- Version the event schema.

## A AND B COMPARISONS
- Random assignment of users to versions.
- One primary outcome set in advance.
- Plan sample size and duration before starting.
- Do not stop only because a difference appears early.
- Consent and ethics still matter.

## REMOTE SENSING AND IMAGERY
- Note source, date, resolution and license.
- Cloud and season affect comparisons.
- Verify some classes on the ground.

## SPATIAL SAMPLING
- Grid, random points or transects.
- Record inaccessible points and replacements.
- Nearby points are often similar and are not independent.

## DATA DICTIONARY ROW
- Name: wait_minutes.
- Meaning: service start minus arrival.
- Type and unit: number, minutes.
- Allowed range: zero or more.
- Missing code and source.

## VERSIONING PROCESSING
- Keep scripts with the data plan.
- Log parameters and software versions.
- Another person should rebuild processed files from raw.

## ASSESSOR BLINDING
- The measurer does not know the condition when possible.
- Code samples so labels reveal nothing.
- Record any unblinding.

## BATCH EFFECTS
- Different days, kits or operators can shift results.
- Spread conditions across batches.
- Record batch for analysis.

## DETECTION LIMITS
- Below the limit, a value is not simply zero.
- Report how censored values were handled.
- Use the method adopted by the field.

## STABILITY AND DRIFT
- Measure a check standard at intervals.
- Plot the results.
- Investigate trends before continuing.

## PARTICIPANT PREPARATION SHEET
- What to avoid before measurement.
- What to wear.
- How long it takes.
- Right to stop.

## SURVEY PLUS SENSOR STUDIES
- Link by study code and timestamp.
- Align time windows with the question asked.
- Disagreement between report and sensor is informative.

## SECONDARY USE OF EXISTING DATASETS
- Read the documentation and license.
- Check original consent limits.
- Cite the dataset and version.
- Note variables that only approximate the construct.

## PUBLIC OPEN DATA
- Record the publisher and download date.
- Check definitions and revisions.
- Keep an untouched copy.

## QUESTIONS TO ASK ABOUT ANY NUMBER
- Who or what produced it?
- How was it measured?
- When and where?
- What is missing?
- Could the process of recording it have changed it?

## DIALOGUE: PHONE AS SOUND METER
- Claude notes that phone microphones vary and may clip or filter.
- Suggests a calibrated meter or a comparison against one.
- Limits claims to relative patterns if unvalidated.

## DEVICE DECISION TABLE
- Candidate device.
- Required accuracy.
- Published evidence.
- Cost and availability.
- Data access and export.
- Privacy terms.

## BEFORE A SESSION
- Battery, storage and clock checked.
- Calibration current.
- Participant code confirmed.

## AFTER A SESSION
- Export, verify and back up.
- Clean and store equipment.
- Log faults for repair.

## CLOSING TEST
- Can each reported value be traced to a raw reading?
