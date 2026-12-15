from csv_exporter import export_to_csv
from itertools_solver import generate_combinations
from odometer_solver import build_combinations


def run_verified_export():
    """Verify both solvers before exporting the CSV file."""
    data_itertools = generate_combinations()
    data_odometer = build_combinations()

    # Stop the export if the solvers produce different results.
    if data_itertools != data_odometer:
        raise ValueError("Solvers produced different results.")

    print("Cross-check passed: both solvers produced identical data.")

    # Export the verified data to a CSV file.
    export_to_csv(data_odometer, filename="kakuro_table.csv")
    print("CSV file successfully generated.")


# Run the verified export only when this file is executed directly.
if __name__ == "__main__":
    run_verified_export()