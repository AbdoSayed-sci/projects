"""Generate a concise numerical summary from a CSV data file."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Iterable


def numeric_summary(values: Iterable[str]) -> tuple[int, float, float, float]:
    """Return count, minimum, maximum, and mean for numeric text values."""
    parsed = [float(value) for value in values if value.strip()]
    if not parsed:
        return 0, 0.0, 0.0, 0.0
    return len(parsed), min(parsed), max(parsed), sum(parsed) / len(parsed)


def summarize_csv(path: Path) -> None:
    """Print a compact summary of numeric columns in a CSV file."""
    with path.open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("CSV file has no header row")

        columns = {name: [] for name in reader.fieldnames}
        for row in reader:
            for name in reader.fieldnames:
                raw_value = row.get(name, "")
                if raw_value is not None:
                    try:
                        float(raw_value)
                    except ValueError:
                        continue
                    columns[name].append(raw_value)

    print(f"{path.name}")
    for name, values in columns.items():
        count, minimum, maximum, mean = numeric_summary(values)
        if count:
            print(
                f"- {name}: count={count}, min={minimum:.6g}, "
                f"max={maximum:.6g}, mean={mean:.6g}"
            )


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Summarize numeric columns in a CSV file."
    )
    parser.add_argument("csv_file", type=Path, help="Path to a CSV file")
    return parser.parse_args()


def main() -> None:
    """Run the CSV summary utility."""
    args = parse_args()
    summarize_csv(args.csv_file)


if __name__ == "__main__":
    main()
