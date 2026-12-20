import argparse
import csv
from collections import defaultdict
from datetime import datetime, time, timedelta
from pathlib import Path
from xml.etree import ElementTree
from zipfile import BadZipFile

from prepare_steps import LOCAL_TIME, STUDY_END, STUDY_START, SURGERY_DAY, load_steps


def daily_totals(records):
    day = timedelta(days=1)
    window_start = datetime.combine(STUDY_START, time.min, tzinfo=LOCAL_TIME)
    window_end = datetime.combine(STUDY_END + day, time.min, tzinfo=LOCAL_TIME)
    totals = defaultdict(float)
    covered_until = window_start

    for record in records:
        duration = (record.end - record.start).total_seconds()
        if duration == 0:
            if window_start <= record.start < window_end:
                totals[record.start.date()] += record.steps
            continue

        start = max(record.start, covered_until)
        end = min(record.end, window_end)
        if start >= end:
            continue
        covered_until = end

        while start < end:
            next_midnight = datetime.combine(start.date() + day, time.min, tzinfo=LOCAL_TIME)
            stop = min(end, next_midnight)
            totals[start.date()] += record.steps * (stop - start).total_seconds() / duration
            start = stop

    return totals


def write_daily_csv(path, totals):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)
        writer.writerow(["date", "steps", "period"])
        for offset in range((STUDY_END - STUDY_START).days + 1):
            day = STUDY_START + timedelta(days=offset)
            if day < SURGERY_DAY:
                period = "before_surgery"
            elif day == SURGERY_DAY:
                period = "surgery_day"
            else:
                period = "after_surgery"
            steps = round(totals[day]) if day in totals else ""
            writer.writerow([day.isoformat(), steps, period])


def main():
    parser = argparse.ArgumentParser(description="Build daily iPhone step totals.")
    parser.add_argument("export", type=Path, help="Path to the private Apple Health export")
    parser.add_argument("output", type=Path, help="Path to the daily CSV")
    args = parser.parse_args()
    try:
        records, _ = load_steps(args.export)
        if not records:
            parser.error("No iPhone step records were found in the study window.")
        totals = daily_totals(records)
        write_daily_csv(args.output, totals)
    except (OSError, ValueError, KeyError, BadZipFile, ElementTree.ParseError) as error:
        parser.error(str(error))
    print(f"Wrote daily totals for {len(totals)} recorded days to {args.output}")


if __name__ == "__main__":
    main()
