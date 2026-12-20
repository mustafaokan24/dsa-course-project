# dsa-course-project

DSA 210 Course Project by Mustafa Okan 34393

## Research question

After my knee surgery on January 14, 2026, did my average daily step count and the regularity of my walking return to their pre-surgery levels at the same time?

## Exploratory hypotheses

- **H₁:** After surgery, my average daily step count first meets its return criterion earlier than my walking regularity does.
- **H₀:** After surgery, my average daily step count first meets its return criterion in the same week as, or later than, my walking regularity does.

## Preliminary findings

At the primary 90% threshold, my walking regularity met its return criterion four weeks before my average daily step count did. At 85%, the order reverses. The observed sequence depends on the step-volume threshold.

## Timeline and data

I was diagnosed with a meniscus tear in April 2025 and had knee surgery on January 14, 2026. The reference period describes my recorded walking activity after the diagnosis and before surgery.

| Period | Dates | Days with an iPhone step record |
| --- | --- | ---: |
| Before surgery | February 14, 2025 – January 13, 2026 | 334 |
| Surgery day | January 14, 2026 | 1 |
| After surgery | January 15 – December 14, 2026 | 334 |

The study uses iPhone step records from my Apple Health export. Apple Watch records appear alongside iPhone records on 104 days and are excluded from the main analysis to avoid double-counting. My phone may miss steps when I do not carry it.

## Method

### Weeks and data preparation

- Use Saturday–Friday weeks for both periods. The reference period consists of the eight complete weeks from November 15, 2025 through January 9, 2026.
- The week containing surgery, January 10–16, 2026, stays outside the weekly return calculation. The first complete week after surgery begins January 17, 2026.
- Group records by local date in the `Europe/Istanbul` time zone and remove exact duplicates. For overlapping iPhone records, count the shared interval using the earlier-starting record. Count only the non-overlapping time from the later record, in proportion to its duration. The overlaps found were on December 8, after both return dates.
- Split records that cross midnight in proportion to the time on each day. Round the final daily totals to whole steps.

### Step volume and walking regularity

- **Step volume:** Calculate the weekly average number of steps per day. The reference is the median of the eight reference weekly averages, approximately **8,690 steps per day**. A week qualifies if its daily average reaches at least **90%** of that reference, approximately **7,821 steps per day**.
- **Walking regularity:** Define a low-step day as a day below the 25th percentile of reference daily steps, approximately **6,634 steps**. The median reference week had **two low-step days**, so a week qualifies if it has **at most two**.
- **Return date:** For each measure, use the first day of the first pair of consecutive complete weeks in which both weeks qualify.
- **Additional checks:** Use the weekly interquartile range (IQR) as a secondary measure of variability. Compare matching months from March through November in 2025 and 2026 to reduce seasonal differences.

## Preliminary results

| Measure | First qualifying two-week period |
| --- | --- |
| Walking regularity | March 28 – April 10, 2026 |
| Step volume at the primary 90% threshold | April 25 – May 8, 2026 |

| Step-volume threshold | First qualifying two-week period for step volume | Which measure qualifies first? |
| --- | --- | --- |
| 85% | February 28 – March 13, 2026 | Step volume, by 4 weeks |
| **90% (primary)** | **April 25 – May 8, 2026** | **Walking regularity, by 4 weeks** |
| 95% | April 25 – May 8, 2026 | Walking regularity, by 4 weeks |
| 100% | May 2 – May 15, 2026 | Walking regularity, by 5 weeks |

At the primary 90% threshold, the observed dates run opposite to H₁. Walking regularity qualified first. The 85% sensitivity check reverses that order, so the finding depends on the selected threshold.

## Limitations

This is an exploratory, descriptive analysis of one person's recorded activity. The reference period follows the diagnosis, and having a record on a day does not establish full-day coverage. Meeting a criterion in two consecutive weeks identifies the first qualifying period. The measures may fall below their thresholds again later. The date comparison does not provide a formal significance test.

## Repository contents

- `scripts/prepare_steps.py` extracts and audits iPhone step records.
- `scripts/build_daily_steps.py` creates the daily totals.
- `data/daily_steps.csv` contains the aggregated data used for analysis.

To recreate the CSV locally, run:

```bash
python3 scripts/build_daily_steps.py /path/to/export.zip data/daily_steps.csv
```

My original Apple Health export stays private.
