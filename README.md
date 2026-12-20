# dsa-course-project

DSA 210 Course Project by Mustafa Okan 34393

## Research question

After my knee surgery on January 17, 2026, did my average daily step count and the regularity of my walking return to their pre-surgery levels at the same time?

## Exploratory hypotheses

- **H₁:** After surgery, my average daily step count first meets its return criterion earlier than my walking regularity does.
- **H₀:** After surgery, my average daily step count first meets its return criterion in the same week as, or later than, my walking regularity does.

## Preliminary findings

At the primary 90% threshold, my average daily step count met its return criterion eight weeks before my walking regularity did. At 95% and 100%, both measures first met their criteria in the same two-week period. The observed gap depends on the step-volume threshold.

## Timeline and data

I was diagnosed with a meniscus tear in April 2025 and had knee surgery on January 17, 2026. The reference period describes my recorded walking activity after the diagnosis and before surgery.

| Period | Dates | Days with an iPhone step record |
| --- | --- | ---: |
| Before surgery | February 17, 2025 – January 16, 2026 | 334 |
| Surgery day | January 17, 2026 | 1 |
| After surgery | January 18 – December 17, 2026 | 334 |

The study uses iPhone step records from my Apple Health export. Apple Watch records appear alongside iPhone records on 104 days and are excluded from the main analysis to avoid double-counting. My phone may miss steps when I do not carry it.

## Method

### Weeks and data preparation

- Use Saturday–Friday weeks for both periods. The reference period consists of the eight complete weeks from November 22, 2025 through January 16, 2026.
- The first complete week after surgery begins January 24, 2026. January 17–23 stays outside the weekly return calculation.
- Group records by local date in the `Europe/Istanbul` time zone. Remove exact duplicates with the same start time, end time, and step count.
- Check for overlapping records. The iPhone overlaps found in the audit occur on December 8, 2026, after both measures first met their criteria.
- For records that cross midnight, allocate steps to each day in proportion to the time spent on that day.

### Step volume and walking regularity

- **Step volume:** Calculate the weekly average number of steps per day. The reference is the median of the eight pre-surgery weekly averages, approximately **8,165 steps/day**. A week qualifies if its average reaches at least **90%** of that reference, approximately **7,349 steps/day**.
- **Walking regularity:** Define a low-step day as a day below the 25th percentile of daily steps in the reference period, approximately **5,859 steps**. The median reference week had 1.5 low-step days, so a week qualifies if it has **at most one low-step day**.
- **Return date:** For each measure, take the first day of the first pair of consecutive complete weeks in which both weeks qualify.
- **Additional checks:** Use the weekly interquartile range (IQR) as a secondary measure of day-to-day variability. Compare matching months from March through November in 2025 and 2026 to reduce seasonal differences.

## Preliminary results

| Measure | First qualifying two-week period |
| --- | --- |
| Step volume at the primary 90% threshold | February 28 – March 13, 2026 |
| Walking regularity | April 25 – May 8, 2026 |

| Step-volume threshold | First qualifying two-week period | Lead over walking regularity |
| --- | --- | --- |
| 85% | February 28 – March 13, 2026 | 8 weeks |
| **90% (primary)** | **February 28 – March 13, 2026** | **8 weeks** |
| 95% | April 25 – May 8, 2026 | 0 weeks |
| 100% | April 25 – May 8, 2026 | 0 weeks |

The observed dates are consistent with H₁ at the primary 90% threshold. At the stricter thresholds, the two measures first qualify in the same period. The eight-week lead therefore depends on how close the step average must be to the pre-surgery reference.

## Limitations

This is an exploratory, descriptive analysis of one person's recorded activity. The comparison of dates is descriptive. A qualifying two-week period shows when the criterion was first met. The measures can fall below their thresholds again in later weeks.

The repository will contain analysis code, aggregated step data, and figures. My original Apple Health export stays private.
