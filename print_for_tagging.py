import json

with open("raw_data/combined_pilot.json", encoding="utf-8") as f:
    data = json.load(f)

from collections import defaultdict
by_source = defaultdict(list)
for item in data:
    by_source[item["source"]].append(item)

for source, items in sorted(by_source.items()):
    print(f"\n{'='*60}")
    print(f"SOURCE: {source} ({len(items)} items)")
    print(f"{'='*60}")
    for i, item in enumerate(items[:25]):
        print(f"\n[{i+1}] ID: {item['item_id']}")
        print(f"     {item['raw_text'][:200]}")