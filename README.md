# dsa-course-project

DSA 210 Course Project by Mustafa Okan 34393

## Research question

After my knee surgery on January 17, 2026, did my average daily step count and the regularity of my walking return to their pre-surgery levels at the same time?

## Exploratory hypothesis

- **H₁:** After surgery, my average daily step count first meets its return criterion earlier than my walking regularity does.
- **H₀:** After surgery, my average daily step count first meets its return criterion in the same week as, or later than, my walking regularity does.

## Timeline

I was diagnosed with a meniscus tear in April 2025 and had knee surgery on January 17, 2026. The pre-surgery period includes months after the diagnosis, so the reference period represents my activity before surgery.

## Personal data

I use step records from my Apple Health export. Every day in the study period has at least one iPhone step record.

| Period | Dates | Days with an iPhone step record |
| --- | --- | ---: |
| Before surgery | February 17, 2025 – January 16, 2026 | 334 |
| Surgery day | January 17, 2026 | 1 |
| After surgery | January 18 – December 17, 2026 | 334 |

Apple Watch records appear alongside iPhone records on 104 days. The analysis uses iPhone records to avoid counting activity recorded by both devices. The phone may miss steps when I do not carry it.

## Analysis

1. Extract iPhone step records, remove exact duplicates, and check partially overlapping intervals before calculating daily totals.
2. Compare weekly average daily steps and the number of low-step days per week. Use the weekly interquartile range (IQR) as an additional measure of day-to-day variability.
3. Highlight the first eight weeks after surgery. Compare matching months from March through November in 2025 and 2026 to reduce seasonal differences.

## Definition of return

The reference period is the last eight complete weeks before surgery, from November 22, 2025 through January 16, 2026. A low-step day is a day when my step count falls below the 25th percentile of daily steps during that reference period.

- **Step volume:** The first two consecutive complete weeks after surgery in which each week's daily step average reaches at least 90% of the median weekly daily average in the reference period.
- **Walking regularity:** The first two consecutive complete weeks after surgery in which each week's low-step day count is at or below the median weekly count in the reference period.

The return date for each measure is the start of its first qualifying pair of weeks. The surgery day is kept separate.

## Preliminary results

| Measure | First qualifying two-week period |
| --- | --- |
| Step volume | March 1–14, 2026 |
| Walking regularity | April 26–May 9, 2026 |

**The preliminary results support H₁.** Average daily step count met its return criterion eight weeks before walking regularity did. Under the definitions used in this project, my step volume approached its pre-surgery level before my walking became as regular as it had been in the reference period.

## Scope

This analysis describes my recorded walking activity. The repository will contain analysis code and aggregated step data. The original Apple Health export stays private.
