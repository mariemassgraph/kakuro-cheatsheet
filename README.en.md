# Kakuro – Cheatsheet

---

## Introduction

To play kakuro, you have to decompose numbers into distinct digits. The same calculations are repeated over and over again. If, like me, you prefer to focus on the logic by observing the patterns, then creating a table of possible combinations becomes necessary.

Unfortunately, writing this table by hand is tedious and error-prone. How can you be certain that everything is correct? That you haven’t forgotten anything? That's the reason for this project: two Python scripts – two different algorithms – each generates a table of possible combinations. By cross-checking the two tables, we can verify that there are no mistakes.

Then, if everything is correct, we can export the table as CSV (folder [output/](./output/)). The folder [docs/](./docs/) contains a proposed booklet for printing and screen.

---

## Files

| File                  | Role                                        |
| :-------------------- | :------------------------------------------ |
| `itertools_solver.py` | Algorithm based on `itertools.combinations` |
| `odometer_solver.py`  | Odometer counting algorithm                 |
| `csv_exporter.py`     | Formatting for export                       |
| `verified_export.py`  | Cross-check the two tables + CSV export     |
| `constants.py`        | Shared constants                            |
| `output/`             | Contains the generated CSV file             |
| `docs/`               | PDF (print & screen)                        |

---

## Usage

Run the command `python verified_export.py` to generate the CSV table.

---

## Reminder of kakuro rules

Kakuro is a logic puzzle game similar to crossword puzzles. At the head of columns and rows are sums to be found by decomposing them into digits from 1 to 9. No digit can appear twice in the same row or column, as in sudoku.

### Example

|    ⬛    | ⬇ 11 | ⬇ 17 |
| :------: | :--: | :--: |
| **➡ 12** |      |  8   |
| **➡ 16** |      |  9   |

We know that 16 can't be 8+8 since duplicates are forbidden. Meanwhile, 17 can only be 8+9. The 8 can't go in row 16, so the 9 takes its place. All that's left is to complete the reasoning.

|    ⬛    | ⬇ 11 | ⬇ 17 |
| :------: | :--: | :--: |
| **➡ 12** |  4   |  8   |
| **➡ 16** |  7   |  9   |

---

## Contribute

If you spot a mistake or have a suggestion for improving layout, please open an [issue](../../issues).
