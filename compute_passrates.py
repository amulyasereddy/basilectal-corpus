import csv
from collections import defaultdict

stats = defaultdict(lambda: {"total": 0, "english": 0, "health": 0, "basilectal": 0})

with open("annotations/pilot_tagging.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        src = row["source"]
        stats[src]["total"] += 1
        if row["is_english"].strip().lower() == "yes":
            stats[src]["english"] += 1
        if row["is_health"].strip().lower() == "yes":
            stats[src]["health"] += 1
        if row["has_basilectal_features"].strip().lower() == "yes":
            stats[src]["basilectal"] += 1

print(f"\n{'Source':<20} {'N':>4} {'English%':>9} {'Health%':>8} {'Basilectal%':>12}")
print("-" * 58)
for src, s in sorted(stats.items()):
    t = s["total"]
    if t == 0:
        continue
    print(f"{src:<20} {t:>4} {s['english']/t*100:>8.1f}% {s['health']/t*100:>7.1f}% {s['basilectal']/t*100:>11.1f}%")