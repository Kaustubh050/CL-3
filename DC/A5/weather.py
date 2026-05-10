from collections import defaultdict
import requests
import csv
from io import StringIO

# Weather data from internet
url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/daily-min-temperatures.csv"

data = requests.get(url).text

# Read CSV data
file = StringIO(data)
reader = csv.reader(file)

# Print column names
header = next(reader)
print("Columns:", header)

print("\nSample Data:")
rows = []

# Store rows
for i, row in enumerate(reader):
    rows.append(row)

    # Print first 20 rows
    if i < 20:
        print(row)

# MAP step
mapped = []

for row in rows:
    year = row[0][:4]      # Extract year
    temp = float(row[1])   # Temperature
    mapped.append((year, temp))

# REDUCE step
temps = defaultdict(list)

for year, temp in mapped:
    temps[year].append(temp)

# Average temperature per year
avg_temp = {}

for year in temps:
    avg_temp[year] = sum(temps[year]) / len(temps[year])

# Find hottest and coolest year
hottest = max(avg_temp, key=avg_temp.get)
coolest = min(avg_temp, key=avg_temp.get)

print("\nHottest Year:", hottest, "Average Temp:", avg_temp[hottest])
print("Coolest Year:", coolest, "Average Temp:", avg_temp[coolest])