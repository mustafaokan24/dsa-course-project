import argparse
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from pathlib import Path
import re
from xml.etree import ElementTree
from zipfile import BadZipFile, ZipFile
from zoneinfo import ZoneInfo


STUDY_START = date(2025, 2, 14)
STUDY_END = date(2026, 12, 14)
SURGERY_DAY = date(2026, 1, 14)
LOCAL_TIME = ZoneInfo("Europe/Istanbul")
STEP_TYPE = "HKQuantityTypeIdentifierStepCount"
IPHONE_MODEL = re.compile(r"\bmodel:\s*iPhone\b")


@dataclass(frozen=True, order=True)
class StepRecord:
    start: datetime
    end: datetime
    steps: int


@contextmanager
def open_export(path):
    if path.suffix.lower() == ".zip":
        with ZipFile(path) as archive:
            exports = [name for name in archive.namelist() if Path(name).name == "export.xml"]
            if len(exports) != 1:
                raise ValueError("The ZIP must contain exactly one export.xml file.")
            with archive.open(exports[0]) as source:
                yield source
    else:
        with path.open("rb") as source:
            yield source


def load_steps(path):
    window_start = datetime.combine(STUDY_START, time.min, tzinfo=LOCAL_TIME)
    window_end = datetime.combine(STUDY_END + timedelta(days=1), time.min, tzinfo=LOCAL_TIME)
    records = set()
    rows_in_window = 0

    with open_export(path) as source:
        events = ElementTree.iterparse(source, events=("start", "end"))
        _, root = next(events)
        depth = 1
        for event, element in events:
            if event == "start":
                depth += 1
                continue
            if (
                element.tag == "Record"
                and element.get("type") == STEP_TYPE
                and IPHONE_MODEL.search(element.get("device", ""))
            ):
                start = datetime.fromisoformat(element.attrib["startDate"]).astimezone(LOCAL_TIME)
                end = datetime.fromisoformat(element.attrib["endDate"]).astimezone(LOCAL_TIME)
                steps = int(element.attrib["value"])
                if end < start or steps < 0:
                    raise ValueError("The export contains an invalid iPhone step interval.")
                if start < window_end and (end > window_start or start == window_start):
                    rows_in_window += 1
                    records.add(StepRecord(start, end, steps))

            if depth == 2:
                root.clear()
            depth -= 1

    return sorted(records), rows_in_window - len(records)


def find_overlaps(records):
    overlaps = []
    latest_end = None
    for record in records:
        if record.start == record.end:
            continue
        if latest_end is not None and record.start < latest_end:
            overlaps.append(record)
        if latest_end is None or record.end > latest_end:
            latest_end = record.end
    return overlaps


def main():
    parser = argparse.ArgumentParser(description="Extract and audit iPhone step records.")
    parser.add_argument("export", type=Path, help="Path to export.zip or export.xml")
    args = parser.parse_args()

    try:
        records, duplicates = load_steps(args.export)
    except (OSError, ValueError, KeyError, BadZipFile, ElementTree.ParseError) as error:
        parser.error(str(error))

    if not records:
        parser.error("No iPhone step records were found in the study window.")

    overlaps = find_overlaps(records)
    days_with_starts = {
        record.start.date()
        for record in records
        if STUDY_START <= record.start.date() <= STUDY_END
    }
    print(f"Study window: {STUDY_START} through {STUDY_END}")
    print(f"iPhone records after exact deduplication: {len(records):,}")
    print(f"Exact duplicates removed: {duplicates:,}")
    print(f"Days with an iPhone record starting that day: {len(days_with_starts)}")
    print(f"Distinct records flagged for interval overlap: {len(overlaps)}")
    if overlaps:
        dates = ", ".join(str(day) for day in sorted({record.start.date() for record in overlaps}))
        print(f"Overlap start dates: {dates}")


if __name__ == "__main__":
    main()
