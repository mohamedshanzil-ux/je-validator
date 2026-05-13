"""Read the sample JE file and print totals."""

import csv
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "sample_journal_entries.csv"


def load_entries(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def main():
    rows = load_entries(DATA_FILE)
    total_dr = sum(float(r["debit"]) for r in rows)
    total_cr = sum(float(r["credit"]) for r in rows)
    print(f"Rows read:     {len(rows):>15,}")
    print(f"Total debits:  {total_dr:>15,.2f}")
    print(f"Total credits: {total_cr:>15,.2f}")
    print(f"Difference:    {total_dr - total_cr:>15,.2f}")


if __name__ == "__main__":
    main()
