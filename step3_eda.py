
import csv
import os

# Create data folder
os.makedirs("data", exist_ok=True)

# Sample AWS and Azure billing data
header = ["Date", "Provider", "Service", "Resource", "Cost"]

aws_data = [
    ["2026-12-01", "AWS", "EC2", "EC2-001", 120],
    ["2026-12-01", "AWS", "S3", "S3-001", 50],
    ["2026-12-02", "AWS", "EC2", "EC2-002", 150],
    ["2026-12-02", "AWS", "RDS", "RDS-001", 70],
    ["2026-12-03", "AWS", "EC2", "EC2-003", 90]
]

azure_data = [
    ["2026-12-01", "Azure", "Virtual Machines", "VM-001", 100],
    ["2026-12-01", "Azure", "Storage", "ST-001", 40],
    ["2026-12-02", "Azure", "Virtual Machines", "VM-002", 130],
    ["2026-12-02", "Azure", "SQL Database", "DB-001", 60],
    ["2026-12-03", "Azure", "Virtual Machines", "VM-003", 80]
]

# Create CSV files
for filename, data in [
    ("aws_billing.csv", aws_data),
    ("azure_billing.csv", azure_data)
]:
    with open(os.path.join("data", filename), "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(data)

print("Billing data created successfully!")

# Read both CSV files
records = []

for filename in ["aws_billing.csv", "azure_billing.csv"]:
    path = os.path.join("data", filename)

    with open(path, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["Cost"] = float(row["Cost"])
            records.append(row)

# STEP 3: EDA
print("\n===== STEP 3: EXPLORATORY DATA ANALYSIS =====")

print("\n1. FIRST 5 RECORDS")
for row in records[:5]:
    print(row)

print("\n2. TOTAL RECORDS")
print(len(records))

costs = [row["Cost"] for row in records]

print("\n3. COST STATISTICS")
print("Total Cost:", sum(costs))
print("Average Cost:", sum(costs) / len(costs))
print("Minimum Cost:", min(costs))
print("Maximum Cost:", max(costs))

print("\n4. PROVIDER-WISE SPENDING")
provider_cost = {}

for row in records:
    provider = row["Provider"]
    provider_cost[provider] = provider_cost.get(provider, 0) + row["Cost"]

for provider, cost in provider_cost.items():
    print(provider, ":", cost)

print("\n5. SERVICE-WISE SPENDING")
service_cost = {}

for row in records:
    service = row["Service"]
    service_cost[service] = service_cost.get(service, 0) + row["Cost"]

for service, cost in service_cost.items():
    print(service, ":", cost)

print("\n6. DAILY SPENDING")
daily_cost = {}

for row in records:
    date = row["Date"]
    daily_cost[date] = daily_cost.get(date, 0) + row["Cost"]

for date, cost in daily_cost.items():
    print(date, ":", cost)

print("\n===== STEP 3 COMPLETED SUCCESSFULLY! =====")
print("STEP 3 PROGRAM STARTED")
