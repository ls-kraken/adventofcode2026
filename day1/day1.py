from collections import defaultdict

import heapq

counts = {}

with open("day1-input.csv", mode="r", encoding="utf-8") as file:
    for line in file:
        item = line.strip()
        counts[item] = counts.get(item, 0) + 1

# Single O(N log 3) pass over unique items at the end
top_3 = heapq.nlargest(3, counts.items(), key=lambda x: x[1])

for rank, (item, count) in enumerate(top_3, start=1):
    print(f"#{rank}: {item} ({count})")



# Single O(N log 3) pass over unique items at the end
bot_3 = heapq.nsmallest(3, counts.items(), key=lambda x: x[1])

for rank, (item, count) in enumerate(bot_3, start=1):
    print(f"#{rank}: {item} ({count})")