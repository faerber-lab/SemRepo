import json
from collections import defaultdict

with open("competency_questions_v2.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Overall statistics
total = len(data)
status_counts = defaultdict(int)
category_stats = defaultdict(lambda: defaultdict(int))

for question in data:
    status = question["status"]
    category = question["category"]

    status_counts[status] += 1
    category_stats[category][status] += 1
    category_stats[category]["total"] += 1

print("=== Overall Statistics ===")
print(f"Total questions: {total}")

for status in ["fully answerable", "partially answerable"]:
    count = status_counts[status]
    percentage = (count / total * 100) if total else 0
    print(f"{status.title()}: {count} ({percentage:.2f}%)")

# Results per category
print("\n=== Statistics per Category ===")

for category, stats in sorted(category_stats.items()):
    category_total = stats["total"]
    print(f"\n{category} (Total: {category_total})")

    for status in ["fully answerable", "partially answerable"]:
        count = stats[status]
        percentage = count / category_total * 100
        print(f"  {status.title()}: {count} ({percentage:.2f}%)")
