import csv
from pathlib import Path
from collections import Counter
file_path = Path(__file__).resolve().parent.parent / "airport-codes.csv"
total_rows = 0
first_five_rows = []
airport_types = Counter()
with open(file_path, newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    print("Column Names:")
    print(reader.fieldnames)
    for row in reader:
        total_rows += 1
        if len(first_five_rows) < 5:
            first_five_rows.append(row)
        airport_type = row['type']
        airport_types[airport_type] += 1
print("\nTotal Rows:", total_rows)
print("\nFirst 5 Rows:")
for row in first_five_rows:
    print(row)
print("\nAirport Counts by Type:")
for airport_type, count in airport_types.items():
    print(f"{airport_type}: {count}")