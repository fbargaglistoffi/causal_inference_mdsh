# Classroom results

Use these estimates to check your analysis after choosing your comparison and adjustment variables. Each difference is group 1 minus group 0. Brackets show a 95% confidence interval. A percentage point is the difference between two percentages.

1. **Air pollution.** In 2,940 counties, the adjusted gap was **+1.33 [0.71, 1.96]** annual deaths per 1,000 residents aged 65 or older. In the 2,934 counties with both periods, the gap was +1.57 in 2009 and +1.32 in 2013–2015. It predates the exposure window.

2. **Wildfire smoke.** Across 1,224 San Francisco days, the adjusted gap was **+0.83 [−0.71, 2.36]** unscheduled respiratory encounters per day. Excluding windows that overlapped the Camp Fire reduced the estimate to +0.43. Both intervals include zero.

3. **Extreme heat.** Across 2,142 Chicago days, the adjusted gap was **+12.10 [1.51, 22.68]** nonaccidental deaths the following day. Excluding pairs that touched July 1995 reduced the estimate to +6.57.

4. **Preterm birth.** Across 5,166 county-years, the within-county estimate was **+0.083 [−0.053, 0.218]** percentage points. Of 574 counties, 205 crossed the exposure cutoff. A county average cannot establish exposure during an individual pregnancy.

5. **Primary care.** Across 3,059 counties, the adjusted 2019 gap was **+56 [−43, 155]** preventable stays per 100,000 eligible Medicare enrollees. The unadjusted gap was already +694 in 2015. Adding state indicators changed the 2019 estimate to −22.

6. **Camden.** Among 782 patients with linked records, readmissions were 62.34% with the offer and 61.70% with usual care. The difference was **+0.64 [−6.17, 7.46]** percentage points. Both groups used less hospital care after enrollment.

7. **CARES.** Among 1,043 participants in the classroom sample, 11.50% of the offer group and 8.49% of controls passed the 12-month test. The difference was **+3.01 [−0.63, 6.65]** percentage points. We do not know the smoking status of participants who missed the test.

8. **SUPPORT.** Among 2,737 adults aged 65 or older, 30-day mortality was 43.43% with early catheterization and 33.20% without it. The adjusted gap was **+12.70 [8.86, 16.54]** percentage points. Differences in severity could still explain part of the gap.

**How to reproduce the estimates**

Use the default adjustment groups in Tracks 1–3. Track 4 includes county and birth-year indicators. For Track 5, include counties reporting zero physicians and use the row that adds the 2015 stay rate. Tracks 6–7 compare randomized offers without adjustment. Track 8 uses all 15 classroom covariates.

Intervals account for clustering by state in Tracks 1, 4 and 5 and for serial correlation through 14 calendar days in Tracks 2–3. Tracks 6–8 use robust standard errors (HC1). To cross-check the app and calculator, use the same sample, covariates and method.

[Optional R script](https://github.com/fbargaglistoffi/causal_inference_mdsh/blob/main/research-incubator/check_results.R) for all eight tracks. Install the `sandwich` package once before running it.
