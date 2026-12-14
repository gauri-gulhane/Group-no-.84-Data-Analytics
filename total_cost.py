
import csv
import os

print("STEP 4 PROGRAM STARTED")

folder = os.path.dirname(os.path.abspath(__file__))
data_folder = os.path.join(folder, "data")

aws_total = 0
azure_total = 0
overall_total = 0

print("\n===== STEP 4: TOTAL BILLING COST =====")

files = ["aws_billing.csv", "azure_billing.csv"]

for filename in files:
    path = os.path.join(data_folder, filename)

    if not os.path.exists(path):
        print("File not found:", path)
        raise SystemExit

    with open(path, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            cost = float(row["Cost"])

            overall_total += cost

            if row["Provider"].strip() == "AWS":
                aws_total += cost

            elif row["Provider"].strip() == "Azure":
                azure_total += cost

print("\nAWS Total Cost:", aws_total)
print("Azure Total Cost:", azure_total)
print("Overall Billing Cost:", overall_total)

# Create output folder
output_folder = os.path.join(folder, "output")
os.makedirs(output_folder, exist_ok=True)

# Save results
with open(os.path.join(output_folder, "billing_summary.csv"),
          "w", newline="") as file:

    writer = csv.writer(file)
    writer.writerow(["Provider", "Total Cost"])
    writer.writerow(["AWS", aws_total])
    writer.writerow(["Azure", azure_total])
    writer.writerow(["Overall", overall_total])

print("\nBilling summary saved successfully!")
print("STEP 4 COMPLETED SUCCESSFULLY!")
