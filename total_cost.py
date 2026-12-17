
import csv
import os
from collections import defaultdict

print("STEP 4 PROGRAM STARTED")

folder = os.path.dirname(os.path.abspath(__file__))
data_folder = os.path.join(folder, "data")
output_folder = os.path.join(folder, "output")

os.makedirs(output_folder, exist_ok=True)

files = ["aws_billing.csv", "azure_billing.csv"]

provider_totals = defaultdict(float)
service_totals = defaultdict(float)
overall_total = 0.0

CURRENCY = "USD"

print("\n===== STEP 4: TOTAL BILLING COST =====")
print("Billing Currency:", CURRENCY)

for filename in files:

    path = os.path.join(data_folder, filename)

    if not os.path.exists(path):
        print("ERROR: File not found:", path)
        raise SystemExit

    with open(path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.DictReader(file)

        required_columns = [
            "Date", "Provider", "Service", "Resource", "Cost"
        ]

        if reader.fieldnames is None:
            print("ERROR: Empty file:", filename)
            raise SystemExit

        reader.fieldnames = [name.strip() for name in reader.fieldnames]

        if not all(column in reader.fieldnames for column in required_columns):
            print("ERROR: Incorrect column names in", filename)
            print("Required columns:", required_columns)
            raise SystemExit

        for row in reader:

            provider = row["Provider"].strip()
            service = row["Service"].strip()

            try:
                cost = float(row["Cost"])
            except (ValueError, TypeError):
                print("Invalid cost in", filename)
                raise SystemExit

            provider_totals[provider] += cost
            service_totals[service] += cost
            overall_total += cost

# Display provider totals
print("\n1. PROVIDER-WISE BILLING TOTALS")

for provider, total in sorted(provider_totals.items()):
    print(provider, ": $", format(total, ".2f"), CURRENCY)

# Display service totals
print("\n2. SERVICE-WISE BILLING TOTALS")

for service, total in sorted(service_totals.items()):
    print(service, ": $", format(total, ".2f"), CURRENCY)

# Display overall total
print("\n3. OVERALL BILLING COST")
print("Overall Cost: $", format(overall_total, ".2f"), CURRENCY)

# Save summary CSV
output_path = os.path.join(output_folder, "billing_summary.csv")

with open(output_path, "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Summary Type",
        "Name",
        "Currency",
        "Total Cost"
    ])

    for provider, total in sorted(provider_totals.items()):
        writer.writerow([
            "Provider", provider, CURRENCY, round(total, 2)
        ])

    for service, total in sorted(service_totals.items()):
        writer.writerow([
            "Service", service, CURRENCY, round(total, 2)
        ])

    writer.writerow([
        "Overall", "All Providers", CURRENCY, round(overall_total, 2)
    ])

print("\nBilling summary saved successfully!")
print("Output file:", output_path)

print("\n===== STEP 4 COMPLETED SUCCESSFULLY! =====")