
import csv
import os
from collections import defaultdict
from html import escape

print("STEP 3 PROGRAM STARTED")

# Find the project folders
folder = os.path.dirname(os.path.abspath(__file__))
data_folder = os.path.join(folder, "data")
output_folder = os.path.join(folder, "output")

os.makedirs(output_folder, exist_ok=True)

# These column names must match the CSV files
required_columns = ["Date", "Provider", "Service", "Resource", "Cost"]

files = ["aws_billing.csv", "azure_billing.csv"]

records = []
seen_records = set()
duplicate_count = 0
missing_values = defaultdict(int)
invalid_cost_count = 0

print("\n===== STEP 3: EXPLORATORY DATA ANALYSIS =====")

# Read and validate both CSV files
for filename in files:
    path = os.path.join(data_folder, filename)

    if not os.path.exists(path):
        print("\nERROR: File not found:", path)
        raise SystemExit

    with open(path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            print("\nERROR: The file is empty:", filename)
            raise SystemExit

        # Remove accidental spaces from column names
        reader.fieldnames = [name.strip() for name in reader.fieldnames]

        if reader.fieldnames != required_columns:
            print("\nERROR: Column names do not match in", filename)
            print("Expected:", required_columns)
            print("Found:", reader.fieldnames)
            raise SystemExit

        for row in reader:
            # Remove extra spaces from values
            row = {
                key.strip(): (value.strip() if value is not None else "")
                for key, value in row.items()
            }

            # Check missing values
            for column in required_columns:
                if row.get(column, "") == "":
                    missing_values[column] += 1

            # Check duplicate records
            record_key = tuple(row.get(column, "") for column in required_columns)

            if record_key in seen_records:
                duplicate_count += 1
                continue

            seen_records.add(record_key)

            # Check and convert Cost
            try:
                row["Cost"] = float(row["Cost"])
            except (ValueError, TypeError):
                invalid_cost_count += 1
                continue

            records.append(row)

# Stop if there are no valid records
if not records:
    print("\nERROR: No valid billing records found.")
    raise SystemExit

# Display first five records
print("\n1. FIRST 5 RECORDS")

for row in records[:5]:
    print(row)

# Display record count
print("\n2. TOTAL VALID RECORDS")
print(len(records))

# Display missing values
print("\n3. MISSING VALUE CHECK")

for column in required_columns:
    print(column, ":", missing_values[column])

# Display duplicate records
print("\n4. DUPLICATE RECORD CHECK")
print("Duplicate records found:", duplicate_count)

# Display invalid costs
print("Records with invalid Cost values:", invalid_cost_count)

# Calculate cost statistics
costs = [row["Cost"] for row in records]

total_cost = sum(costs)
average_cost = total_cost / len(costs)
minimum_cost = min(costs)
maximum_cost = max(costs)

print("\n5. COST STATISTICS")
print("Total Cost:", round(total_cost, 2))
print("Average Cost:", round(average_cost, 2))
print("Minimum Cost:", round(minimum_cost, 2))
print("Maximum Cost:", round(maximum_cost, 2))

# Provider-wise spending
provider_spending = defaultdict(float)

for row in records:
    provider_spending[row["Provider"] or "Missing"] += row["Cost"]

print("\n6. PROVIDER-WISE SPENDING")

for provider, cost in sorted(provider_spending.items()):
    print(provider, ":", round(cost, 2))

# Service-wise spending
service_spending = defaultdict(float)

for row in records:
    service_spending[row["Service"] or "Missing"] += row["Cost"]

print("\n7. SERVICE-WISE SPENDING")

for service, cost in sorted(service_spending.items()):
    print(service, ":", round(cost, 2))

# Daily spending
daily_spending = defaultdict(float)

for row in records:
    daily_spending[row["Date"] or "Missing"] += row["Cost"]

print("\n8. DAILY SPENDING")

for date, cost in sorted(daily_spending.items()):
    print(date, ":", round(cost, 2))

# Create simple bar charts in an HTML file
def create_bar_chart(title, data):
    if not data:
        return "<p>No data available.</p>"

    largest = max(data.values())

    if largest <= 0:
        largest = 1

    chart = f"<h2>{escape(title)}</h2>"
    chart += '<div style="font-family:Arial;">'

    for label, value in sorted(data.items()):
        width = max(1, (value / largest) * 500)

        chart += f"""
        <p><b>{escape(str(label))}</b> -
        {value:.2f}</p>
        <div style="background:#e5e7eb;width:500px;max-width:90%;">
            <div style="background:#2563eb;height:22px;
                        width:{width}px;max-width:100%;"></div>
        </div>
        """

    chart += "</div>"
    return chart


html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>FinOpsFlow - EDA Visualizations</title>
</head>
<body style="font-family:Arial;margin:30px;">
    <h1>FinOpsFlow - EDA Visualizations</h1>
    <p>Total valid records: {len(records)}</p>
    <p>Total billing cost: {total_cost:.2f}</p>

    {create_bar_chart("Provider-wise Spending", provider_spending)}
    {create_bar_chart("Service-wise Spending", service_spending)}
    {create_bar_chart("Daily Spending", daily_spending)}
</body>
</html>
"""

chart_path = os.path.join(output_folder, "eda_visualizations.html")

with open(chart_path, "w", encoding="utf-8") as file:
    file.write(html_content)

print("\n9. VISUALIZATIONS")
print("Charts saved to:", chart_path)

print("\n===== STEP 3 COMPLETED SUCCESSFULLY! =====")
