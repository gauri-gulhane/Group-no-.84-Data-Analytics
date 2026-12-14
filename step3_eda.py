
import csv
import os
from collections import defaultdict

print("STEP 3 PROGRAM STARTED")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "billing_data.csv")

print("\n===== STEP 3: EXPLORATORY DATA ANALYSIS =====")

if not os.path.exists(FILE_PATH):
    print("ERROR: billing_data.csv not found!")
    print("Save your Excel Billing Data sheet as billing_data.csv.")
    raise SystemExit

records = []

# Read the billing CSV file
with open(FILE_PATH, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    required = [
        "ProviderName",
        "BilledCost",
        "ServiceName",
        "ChargePeriodStart"
    ]

    if not reader.fieldnames or any(
        col not in reader.fieldnames for col in required
    ):
        print("ERROR: Required columns are missing.")
        print("Available columns:", reader.fieldnames)
        raise SystemExit

    for row in reader:
        try:
            cost = float(row["BilledCost"])
            provider = row["ProviderName"].strip()
            service = row["ServiceName"].strip()
            date = row["ChargePeriodStart"].strip()

            if provider and service and date:
                records.append({
                    "Provider": provider,
                    "Cost": cost,
                    "Service": service,
                    "Date": date
                })

        except (ValueError, AttributeError, TypeError):
            continue

if not records:
    print("No valid billing records found.")
    raise SystemExit

# 1. First five records
print("\n1. FIRST 5 RECORDS")

for row in records[:5]:
    print(row)

# 2. Total records
print("\n2. TOTAL RECORDS")
print(len(records))

# 3. Cost statistics
costs = [row["Cost"] for row in records]

print("\n3. COST STATISTICS")
print("Total Billed Cost:", round(sum(costs), 8))
print("Average Billed Cost:", round(sum(costs) / len(costs), 8))
print("Minimum Billed Cost:", min(costs))
print("Maximum Billed Cost:", max(costs))

# 4. Provider-wise spending
print("\n4. PROVIDER-WISE SPENDING")

provider_cost = defaultdict(float)

for row in records:
    provider_cost[row["Provider"]] += row["Cost"]

for provider, total in sorted(provider_cost.items()):
    print(provider, ":", round(total, 8))

# 5. Service-wise spending
print("\n5. SERVICE-WISE SPENDING")

service_cost = defaultdict(float)

for row in records:
    service_cost[row["Service"]] += row["Cost"]

for service, total in sorted(
    service_cost.items(), key=lambda item: item[1], reverse=True
):
    print(service, ":", round(total, 8))

# 6. Daily spending
print("\n6. DAILY SPENDING")

daily_cost = defaultdict(float)

for row in records:
    date = row["Date"][:10]
    daily_cost[date] += row["Cost"]

for date, total in sorted(daily_cost.items()):
    print(date, ":", round(total, 8))

print("\n===== STEP 3 COMPLETED SUCCESSFULLY! =====")
