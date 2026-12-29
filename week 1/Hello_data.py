import csv
from pathlib import Path
from collections import Counter

# Step 1: Define the CSV file path
file_path = Path(__file__).resolve().parent.parent / "airports.csv"


# Step 2: Function to find top countries
def top_countries(rows, n=10):
    country_counts = Counter()

    for row in rows:
        country = row["iso_country"]

        if country:
            country_counts[country] += 1

    return country_counts.most_common(n)


# Step 3: Initialize variables
total_rows = 0
first_five_rows = []
airport_types = Counter()
all_rows = []

# Step 4: Read CSV file
with open(file_path, newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    print("Column Names:")
    print(reader.fieldnames)

    for row in reader:
        total_rows += 1

        all_rows.append(row)

        if len(first_five_rows) < 5:
            first_five_rows.append(row)

        airport_type = row["type"]
        airport_types[airport_type] += 1


# Step 5: Print existing results
print("\nTotal Rows:", total_rows)

print("\nFirst 5 Rows:")
for row in first_five_rows:
    print(row)

print("\nAirport Counts by Type:")
for airport_type, count in airport_types.items():
    print(f"{airport_type}: {count}")


# Step 6: Print top 10 countries
print("\nTop 10 Countries by Airport Count:")

top_10 = top_countries(all_rows, 10)

for rank, (country, count) in enumerate(top_10, start=1):
    print(f"{rank}. {country}: {count}")


# Step 7: Count large airports in India
india_large_airports = 0

for row in all_rows:
    if row["iso_country"] == "IN" and row["type"] == "large_airport":
        india_large_airports += 1

print("\nLarge Airports in India:", india_large_airports)