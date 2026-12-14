
import csv
import os
from collections import defaultdict

print("STEP 4 PROGRAM STARTED")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "billing_data.csv")

print("\n===== STEP 4: TOTAL BILLING COST =====")

if not os.path.exists(FILE_PATH):
    print("ERROR: billing_data.csv not found!")
    raise SystemExit

provider_total = defaultdict(float)
service_total = defaultdict(float)
overall_total = 0.0
record_count = 0

# Read billing data
with open(FILE_PATH, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    required = ["ProviderName", "BilledCost", "ServiceName"]

    if not reader.fieldnames or any(
        col not in reader.fieldnames for col in required
    ):
        print("ERROR: Required columns are missing.")
        raise SystemExit

    for row in reader:
        try:
            cost = float(row["BilledCost"])
            provider = row["ProviderName"].strip()
            service = row["ServiceName"].strip()

            if not provider or not service:
                continue

            overall_total += cost
            provider_total[provider] += cost
            service_total[service] += cost
            record_count += 1

        except (ValueError, AttributeError, TypeError):
            continue

if record_count == 0:
    print("No valid billing records found.")
    raise SystemExit

# Display provider totals
print("\n1. PROVIDER-WISE TOTAL COST")

for provider, total in sorted(provider_total.items()):
    print(provider, ":", round(total, 8), "USD")

# Display service totals
print("\n2. SERVICE-WISE TOTAL COST")

for service, total in sorted(
    service_total.items(), key=lambda item: item[1], reverse=True
):
    print(service, ":", round(total, 8), "USD")

# Display overall total
print("\n3. OVERALL BILLING COST")
print(round(overall_total, 8), "USD")

print("\n4. TOTAL RECORDS")
print(record_count)

# Save summary
output_folder = os.path.join(BASE_DIR, "output")
os.makedirs(output_folder, exist_ok=True)

output_file = os.path.join(output_folder, "billing_summary.csv")

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["Provider", "Total Billed Cost (USD)"])

    for provider, total in sorted(provider_total.items()):
        writer.writerow([provider, round(total, 8)])

    writer.writerow(["Overall", round(overall_total, 8)])

print("\nBilling summary saved successfully!")
print("Location:", output_file)

print("\n===== STEP 4 COMPLETED SUCCESSFULLY! =====")
