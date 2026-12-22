import csv

import matplotlib.pyplot as plt

prices = {"curry": 7, "ramen": 8, "salad": 4, "soup": 3, "sandwich": 6}

counts = {}
for item in prices:
    counts[item] = 0
with open("week.csv", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        item = row["item"]
        counts[item] = counts[item] + 1

names = []
numbers = []
for item in counts:
    names.append(item)
    numbers.append(counts[item])

plt.bar(names, numbers)
plt.title("Orders this week")
plt.xlabel("item")
plt.ylabel("orders")
plt.savefig("report.png")
print("Saved: report.png")
