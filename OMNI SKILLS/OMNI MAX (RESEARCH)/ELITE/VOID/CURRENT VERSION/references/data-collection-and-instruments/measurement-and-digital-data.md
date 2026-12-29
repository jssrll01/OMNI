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
