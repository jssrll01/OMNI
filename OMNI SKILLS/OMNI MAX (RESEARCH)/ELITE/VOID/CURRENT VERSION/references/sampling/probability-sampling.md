# PROBABILITY SAMPLING SKILLS

- Covers probability sampling, simple random, systematic, stratified, cluster, multistage and disproportionate sampling.
- Goal: select units by chance with known probabilities, do it step by step and analyse it correctly.
- For size calculation, read SAMPLE SIZE AND POWER SKILLS.

## WHEN TO USE
- The study aims to estimate population values.
- The person has a list, or a way to list, the population.
- A random technique must be chosen, explained or performed.
- Groups need separate results.
- A list of names or IDs must be drawn from.

## CORE STANCE
- Probability sampling means every unit has a known, non-zero chance of selection.
- The chances need not be equal.
- Handing out forms to whoever is around is not random.
- The draw should be reproducible and documented.
- The design chosen at selection must appear in the analysis.

## WHY USE IT
- Reduces selection bias from personal choice.
- Allows sampling error to be estimated.
- Supports statistical generalization to the frame.
- It cannot repair a poor frame or low response.

## REQUIREMENTS
- A frame or staged listing.
- A chance mechanism.
- Known selection probabilities.
- No free replacement of chosen units with convenient ones.
- Follow-up of the selected units.

## CHOOSING A TECHNIQUE
- Good list, similar population: simple random.
- Ordered list or stream: systematic.
- Known subgroups that matter: stratified.
- Natural groups and travel cost: cluster.
- Large spread-out population: multistage.
- Small groups needing their own estimates: disproportionate.

## SIMPLE RANDOM SAMPLING
- Every possible sample of size n has the same chance.
- Each unit has chance n/N.
- Usually done without replacement.

## SIMPLE RANDOM STEPS
- 1. Obtain and clean the frame.
- 2. Number units from 1 to N.
- 3. Decide n.
- 4. Generate n different random numbers.
- 5. Select matching units.
- 6. Save the list, tool and seed.

## SPREADSHEET METHOD
- Put units in rows.
- Add a column with =RAND().
- Copy and paste as values so numbers stop changing.
- Sort by that column.
- Take the first n rows.

## CODE METHOD
- Python: random.seed(2026); random.sample(ids, n).
- R: set.seed(2026); sample(ids, n).
- Keep the frame order unchanged to reproduce the draw.

## SIMPLE RANDOM STRENGTHS AND LIMITS
- Simple to explain and analyse.
- Needs a full list.
- Small subgroups may be missed by chance.
- May be costly when units are far apart.

## SYSTEMATIC SAMPLING
- Select every kth unit after a random start.
- k = N/n.

## SYSTEMATIC STEPS
- 1. Count N and set n.
- 2. Compute k.
- 3. Pick a random start from 1 to k.
- 4. Take the start, then add k repeatedly.
- 5. Document the start and interval.

## WHEN k IS NOT WHOLE
- Use a fractional interval and round each position up.
- Or go around the list circularly from a random start.
- Do not simply stop early and leave the end unselected.

## PERIODICITY RISK
- A repeating order matching k can bias the sample.
- Example: every tenth room is a corner office.
- Inspect or shuffle the order first.

## SYSTEMATIC WITHOUT A LIST
- Every kth customer across scheduled times.
- Randomize days and time blocks.
- Count those who pass and those who refuse.

## STRATIFIED RANDOM SAMPLING
- Divide the population into non-overlapping strata, then sample randomly within each.
- Strata should relate to the outcome.
- Each unit belongs to exactly one stratum.
- Every stratum is sampled.

## STRATIFIED STEPS
- 1. Choose the stratifying variable.
- 2. Count each stratum.
- 3. Set total n.
- 4. Allocate n to strata.
- 5. Draw randomly within each.
- 6. Record counts per stratum.

## PROPORTIONAL ALLOCATION
- n_h = n x N_h / N.
- Example: N = 1200 with strata 600, 360 and 240; n = 300.
- Samples are 150, 90 and 60.
- Each unit has the same chance, 0.25.

## ROUNDING ALLOCATIONS
- Rounded parts may not sum to n.
- Give the extra units to the largest fractional remainders.
- State the final numbers.

## OTHER ALLOCATIONS
- Equal: same number in each stratum, good for comparing strata.
- Optimum (Neyman): larger samples where strata are bigger or more variable.
- Neyman: n_h proportional to N_h times S_h.

## STRATIFIED STRENGTHS AND LIMITS
- Guarantees coverage of groups.
- Often improves precision.
- Needs stratum information in advance.
- Too many strata create tiny cells.

## CLUSTER SAMPLING
- Randomly select natural groups, then study units within them.
- Clusters: schools, classes, villages, offices.
- One stage: take every unit in chosen clusters.
- Two stage: sample units within chosen clusters.

## CLUSTER STEPS
- 1. Define clusters that do not overlap.
- 2. List all clusters.
- 3. Randomly select clusters.
- 4. Include all or sample within.
- 5. Record cluster identity for analysis.

## CLUSTER VERSUS STRATA
- Strata: sample from every group; groups ideally alike inside.
- Clusters: sample only some groups; each ideally a small copy of the population.
- Confusing them is a frequent method error.

## CLUSTER COSTS
- People in a group tend to resemble each other.
- This raises sampling error compared with a simple random sample of equal size.
- Use the design effect.
- More clusters usually help more than more people per cluster.

## FEW CLUSTERS
- Selecting two sections cannot represent many sections well.
- Variance between clusters is hard to estimate.
- Report the number of clusters and be cautious.

## PROBABILITY PROPORTIONAL TO SIZE
- Larger clusters get a higher chance of selection.
- Taking a fixed number within each then gives roughly equal overall chances.
- Needs size information for every cluster.

## MULTISTAGE SAMPLING
- Selection in two or more levels, with chance at each.
- Example: divisions, then schools, then classes, then students.
- A list is needed only for selected units at the next stage.

## MULTISTAGE STEPS
- 1. Define each stage and unit.
- 2. State the technique per stage.
- 3. State the number per stage.
- 4. Draw in order.
- 5. Multiply stage probabilities for the overall chance.

## MULTIPHASE IS DIFFERENT
- Multiphase collects basic data from a large sample, then more from a subsample of the same unit type.

## DISPROPORTIONATE SAMPLING
- Strata are sampled at different rates.
- Used to study small groups with adequate precision.
- It is still probability sampling when selection is random.

## WEIGHTING
- Base weight = 1 / selection probability = N_h / n_h.
- Use weights for overall population estimates.
- Group-specific results use that group's data.
- Adjustments for nonresponse come after base weights.
- Unequal weights can reduce precision.

## EFFECTIVE SAMPLE SIZE
- Kish: (sum of weights) squared / sum of squared weights.
- In the example: (900 + 100) squared / (90 x 100 + 50 x 4) = 1,000,000 / 9,200, about 109.
- The 140 responses carry the precision of about 109 for overall estimates.

## COMBINING TECHNIQUES
- Stratify schools by type, then sample clusters within strata.
- Name the full design, such as stratified two-stage cluster sampling.

## ANALYSIS MUST MATCH DESIGN
- Account for weights, strata and clusters.
- Use survey-analysis tools where possible.
- Treating clustered data as independent makes results look too certain.

## REPLACEMENT OF NONRESPONDENTS
- Do not replace with friends or whoever is present.
- Draw a larger initial sample or a random reserve.
- Record every replacement and reason.

## WRITING THE TECHNIQUE
- State type, frame, strata or clusters, numbers, chance mechanism and date.
- Weak: "Random sampling was used."
- Strong: "Proportionate stratified random sampling by year level was used; names were drawn from the registrar list using a seeded random function."
- Write only what was done.

## DOING A DRAW FOR THE PERSON
- Use code with a stated seed, not numbers made up in text.
- Work with codes rather than names when possible.
- Give the method so they can repeat it.

## COMMON MISTAKES
- Calling convenience selection random.
- Using strata as clusters.
- Ignoring periodic order.
- Oversampling without weighting.
- Reporting no numbers per stratum.
- Picking classes by choice and calling it cluster sampling.

## CONDITIONS TO VERIFY BEFORE DRAWING
- Frame is final.
- n is fixed.
- Seed or random source is recorded.
- Reserve rule is written.
- Someone can witness or repeat the draw.

## LOTTERY METHOD
- Equal slips, one per unit.
- Mix thoroughly in a container.
- Draw without looking.
- Acceptable for small classes; record the process.

## RANDOM NUMBER TABLE
- Choose a starting point without looking at outcomes.
- Read fixed digit groups.
- Skip numbers out of range and repeats.

## CONTACTING SELECTED UNITS
- Try at several times.
- Set the number of attempts.
- Do not substitute a neighbour for convenience.

## STRATIFYING ON SEVERAL VARIABLES
- Cross them only if cells stay large enough.
- Implicit stratification: sort the list by a trait, then sample systematically.

## POST-STRATIFICATION
- Weighting by known groups after data collection.
- It is not the same as stratified selection.
- Needs reliable population totals.

## STRATIFIED CLUSTER DESIGNS
- Stratify schools into public and private.
- Select schools within each.
- Then select students.
- Name strata, clusters and stages in analysis.

## DESIGN EFFECT BELOW AND ABOVE ONE
- Good stratification can give a value below 1.
- Clustering and unequal weights usually push it above 1.

## SOFTWARE FOR ANALYSIS
- R: survey package.
- Stata: svy commands.
- SPSS: Complex Samples module.
- Python: check support for your design before relying on it.

## DECIDING BETWEEN DESIGNS
- Full list and one campus: stratified random.
- No student list but a section list: cluster or two-stage.
- Many towns, limited travel: multistage.
- Rare program that must be compared: disproportionate stratified.

## DOCUMENTING THE DRAW
- Frame version and date.
- Number of units.
- Tool, function and seed.
- Person who drew and witness.
- Output list of codes.
- Reserve list and order of use.

## RESERVE LIST RULE
- Draw reserves randomly at the same time.
- Use them in order and only under stated conditions.
- Count original and reserve cases in response reporting.

## AUDITING A CLAIMED RANDOM DESIGN
- Ask to see the list.
- Ask how numbers were generated.
- Ask what happened when someone was absent.
- Ask whether analysis used the design.
- Gaps mean the wording must be weakened.

## WHEN PROBABILITY SAMPLING IS NOT FEASIBLE
- Say why: no list, no permission or no resources.
- Use a suitable non-probability method.
- Do not keep random wording in the paper.

## FINAL CHECK
- Chance selection really occurred or is planned.
- Probabilities can be stated.
- Allocations sum correctly.
- Weights and clustering are addressed.
- The draw can be reproduced.
