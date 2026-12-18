# dsa-course-project

DSA 210 Course Project by Mustafa Okan 34393

At the project's 90% step-volume threshold, my recorded step volume first met its return criterion eight weeks before my walking regularity did. When the step-volume threshold was raised to 95%, both measures first met their criteria in the same week.

## Research question

After my knee surgery on January 17, 2026, did my average daily step count and the regularity of my walking return to their pre-surgery levels at the same time?

## Exploratory hypothesis

- **H₁.** After surgery, my average daily step count first meets its return criterion earlier than my walking regularity does.
- **H₀.** After surgery, my average daily step count first meets its return criterion in the same week as, or later than, my walking regularity does.

## Timeline and data

I was diagnosed with a meniscus tear in April 2025 and had knee surgery on January 17, 2026. The reference period describes my recorded activity before surgery and falls after the diagnosis.

| Period | Dates | Days with an iPhone step record |
| --- | --- | ---: |
| Before surgery | February 17, 2025 – January 16, 2026 | 334 |
| Surgery day | January 17, 2026 | 1 |
| After surgery | January 18 – December 17, 2026 | 334 |

The study uses iPhone step records from Apple Health. Apple Watch records coincide with iPhone records on 104 days and are excluded from the analysis to avoid double-counting. A day with an iPhone record can still have gaps if I did not carry the phone.

## Method

- Use Saturday–Friday weeks for both periods. The reference period consists of the eight complete weeks from November 22, 2025 through January 16, 2026. The first complete week after surgery begins January 24. Keep January 17–23 separate from the weekly return calculation.
- Group records by local date, remove exact duplicates with the same start time, end time, and step count, and check for overlapping intervals. Allocate steps from intervals that cross midnight in proportion to the time on each day. The overlapping iPhone intervals identified in the audit occur on December 8, after the first qualifying periods for both measures.
- Define a low-step day as a day below the 25th percentile of the reference daily step totals, approximately 5,859 steps. The median reference week had 1.5 low-step days, so a qualifying week has at most one.
- The reference for step volume is the median of the eight reference weekly daily averages, approximately 8,165 steps per day. The primary threshold is 90% of that value, approximately 7,349 steps per day.
- For each measure, find its first pair of consecutive complete weeks in which both weeks meet the criterion. Report the first day of that pair as the return date. Plot weekly step averages and low-step day counts, with the IQR of daily steps as a secondary measure of variability. Use matching months from March through November to check for seasonal differences.

## Preliminary results

| Measure | First qualifying two-week period |
| --- | --- |
| Step volume at the 90% threshold | February 28–March 13, 2026 |
| Walking regularity | April 25–May 8, 2026 |

The observed dates are consistent with H₁ at the 90% threshold. The eight-week gap also appears at 85%. At 95% and 100%, the two measures first qualify in the same two-week period. Whether an eight-week lead is observed therefore depends on how closely the step average must approach the reference level.

## Limitations

This is a descriptive analysis of one person's recorded activity. The phone may miss steps, the reference period follows the diagnosis, and the first qualifying pair of weeks does not establish that the criteria were met in every later week. The date comparison does not provide a formal significance test.

## Repository contents

The project will include Python scripts, aggregated step data, and figures. The original Apple Health export stays private.
