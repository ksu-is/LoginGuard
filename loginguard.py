import csv

# Read login records from the CSV file
def read_login_records(filename):
    records = []

    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            records.append(row)

    return records


# Load and display login records
records = read_login_records("login_records.csv")

print("Welcome to LoginGuard")
print("Total login records:", len(records))
