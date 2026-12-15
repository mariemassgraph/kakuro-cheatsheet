import csv
from pathlib import Path

from constants import (
    MIN_SCORE,
    MAX_SCORE,
    MIN_COMBINATION_SIZE,
    MAX_COMBINATION_SIZE,
)


def export_to_csv(data, filename="kakuro_table.csv"):
    """Export the lookup table to a CSV file using Excel-friendly settings."""
    output_path = Path("output") / filename
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Use UTF-8 with BOM, so Excel detects the encoding correctly.
    with open(output_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f, delimiter=";")

        # Header: score followed by combination sizes from 2 to 9.
        header = ["Score"] + [
            str(k) for k in range(MIN_COMBINATION_SIZE, MAX_COMBINATION_SIZE + 1)
        ]
        writer.writerow(header)

        # One row per possible score.
        for score in range(MIN_SCORE, MAX_SCORE + 1):
            row: list[str] = [str(score)]  # Keep row values as strings for consistent CSV output.
            for k in range(MIN_COMBINATION_SIZE, MAX_COMBINATION_SIZE + 1):
                combos = data.get((score, k), [])
                cell_value = " | ".join(
                    "+".join(map(str, combo)) for combo in combos
                ) or "-"
                row.append(cell_value)
            writer.writerow(row)