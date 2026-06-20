import json, os, glob
from collections import Counter

all_items = []

for filepath in glob.glob("raw_data/*_pilot.json"):
    with open(filepath, encoding="utf-8") as f:
        data = json.load(f)
        all_items.extend(data)
    print(f"Loaded {len(data)} items from {os.path.basename(filepath)}")

# Remove duplicates by item_id
seen = set()
unique_items = []
for item in all_items:
    if item["item_id"] not in seen:
        seen.add(item["item_id"])
        unique_items.append(item)

with open("raw_data/combined_pilot.json", "w", encoding="utf-8") as f:
    json.dump(unique_items, f, ensure_ascii=False, indent=2)

print(f"\nTotal combined: {len(unique_items)} unique items")
print("\nBreakdown by source:")
sources = Counter(item["source"] for item in unique_items)
for source, count in sorted(sources.items()):
    print(f"  {source:<20} {count} items")

print("\nBreakdown by stratum:")
strata = Counter(item["stratum"] for item in unique_items)
for stratum, count in sorted(strata.items()):
    print(f"  Stratum {stratum}: {count} items")