import csv
import os

FILE = "expenses.csv"

# Create CSV file
def create_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Type", "Category", "Amount"])


# Add new record
def add_record(date, entry_type, category, amount):
    with open(FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, entry_type, category, amount])


# Read all records
def read_records():
    with open(FILE, "r") as file:
        reader = csv.reader(file)
        return list(reader)