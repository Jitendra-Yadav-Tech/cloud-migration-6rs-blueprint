"""Validate wave-plan CSV completeness, RTO/RPO thresholds, and 6Rs values."""

import argparse
import csv
import sys

VALID_6RS = {"Foundation", "Rehost", "Replatform", "Refactor", "Retire", "Retain", "Repurchase"}


def validate_wave_plan(csv_path: str) -> int:
    """Validate every row in the migration wave plan CSV."""
    errors = []
    with open(csv_path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for idx, row in enumerate(reader, start=2):
            if row["strategy_6r"] not in VALID_6RS:
                errors.append(f"Line {idx}: invalid 6R strategy '{row['strategy_6r']}'")
            rto = int(row["rto_minutes"])
            rpo = int(row["rpo_minutes"])
            if rpo > rto:
                errors.append(f"Line {idx}: RPO ({rpo}m) cannot exceed RTO ({rto}m)")
            if not row["owner"].strip():
                errors.append(f"Line {idx}: missing business/technical owner")

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"Migration wave readiness PASSED for '{csv_path}'.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate migration wave CSV.")
    parser.add_argument("--wave-file", default="wave-planning/wave-plan-template.csv")
    args = parser.parse_args()
    return validate_wave_plan(args.wave_file)


if __name__ == "__main__":
    raise SystemExit(main())
