# dsa-course-project

DSA 210 Course Project by Mustafa Okan 34393

## Research question

After my knee surgery on January 17, 2026, did my average daily step count and the regularity of my walking return to their pre-surgery levels at the same time?

## Exploratory hypothesis

My average daily step count will meet its return criterion earlier than my walking regularity.

## Timeline

I was diagnosed with a meniscus tear in April 2025 and had knee surgery on January 17, 2026. The analysis marks the diagnosis month and the surgery date. The pre-surgery period includes months after the diagnosis.

## Personal data

I use my Apple Health step records. Each day in the study period has at least one iPhone step record.

| Period | Dates | Days with an iPhone step record |
| --- | --- | ---: |
| Before surgery | February 17, 2025 – January 16, 2026 | 334 |
| Surgery day | January 17, 2026 | 1 |
| After surgery | January 18 – December 17, 2026 | 334 |

Apple Watch records appear alongside iPhone records on 104 days. I will use iPhone records throughout to avoid counting activity recorded by both devices. The phone may miss steps when I do not carry it.

## Analysis plan

1. Extract iPhone step records and remove exact duplicates with the same start time, end time, and step count. Check partially overlapping records before calculating daily totals.
2. Plot the weekly average number of steps per day and the number of low-step days per week. Highlight the first eight weeks after surgery. Use the weekly interquartile range (IQR) as an additional measure of day-to-day variability.
3. Compare the same calendar months from March through November in 2025 and 2026 to reduce seasonal differences.

## Definition of return

The reference period is the last eight complete weeks before surgery, from November 22, 2025 through January 16, 2026. A low-step day is a day when my step count falls below the 25th percentile of daily steps during that reference period.

- **Step volume:** The first two consecutive complete weeks after surgery in which each week's daily step average reaches at least 90% of the median weekly daily average in the reference period.
- **Walking regularity:** The first two consecutive complete weeks after surgery in which each week's low-step day count is at or below the median weekly count in the reference period.

I will compare the start dates of the first qualifying pairs of weeks. The surgery day is kept separate from the before-and-after comparisons.

This project describes my recorded walking activity. The repository will contain analysis code and aggregated step data. The original Apple Health export stays private.
