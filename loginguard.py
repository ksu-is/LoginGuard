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
# Count successful and failed login attempts
successful = 0
failed = 0

for record in records:
    if record["status"] == "success":
        successful += 1
    elif record["status"] == "failed":
        failed += 1

print("Successful logins:", successful)
print("Failed logins:", failed)
# Track failed login attempts by username
failed_by_user = {}

for record in records:
    if record["status"] == "failed":
        username = record["username"]

        if username in failed_by_user:
            failed_by_user[username] += 1
        else:
            failed_by_user[username] = 1

print("\nFailed attempts by username:")

for username, count in failed_by_user.items():
    print(username, ":", count)
 # Flag accounts with three or more failed attempts
print("\nSuspicious accounts:")

for username, count in failed_by_user.items():
    if count >= 3:
        print("ALERT:", username, "-", count, "failed attempts")   
       # Track failed login attempts by IP address
failed_by_ip = {}

for record in records:
    if record["status"] == "failed":
        ip = record["ip_address"]

        if ip in failed_by_ip:
            failed_by_ip[ip] += 1
        else:
            failed_by_ip[ip] = 1

print("\nFailed attempts by IP address:")

for ip, count in failed_by_ip.items():
    print(ip, ":", count)
 # Display security summary report
suspicious_count = 0

for count in failed_by_user.values():
    if count >= 3:
        suspicious_count += 1

failure_rate = 0

if len(records) > 0:
    failure_rate = (failed / len(records)) * 100

print("\n--- Security Summary Report ---")
print("Total login attempts:", len(records))
print("Failed login rate:", round(failure_rate, 2), "%")
print("Suspicious accounts:", suspicious_count)

if suspicious_count > 0:
    print("Security status: Suspicious activity detected")
else:
    print("Security status: No suspicious activity detected")
        