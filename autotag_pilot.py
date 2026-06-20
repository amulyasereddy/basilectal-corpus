import json, csv, os

with open("raw_data/combined_pilot.json", encoding="utf-8") as f:
    data = json.load(f)

# Simple rule-based auto-tagger for pilot annotation
def is_english(text):
    hindi_words = ["hai", "nahi", "karo", "wala", "mera", "tera", "aap", "hum",
                   "yeh", "voh", "bhi", "aur", "par", "se", "ke", "ka", "ki",
                   "ho", "hua", "thi", "tha", "nhi", "h ", "hoga", "karke",
                   "bahot", "bohot", "bilkul", "abhi", "kya", "kyun", "kab",
                   "kaise", "kitna", "milta", "milti", "deta", "deti", "lena",
                   "dena", "jana", "aana", "rahega", "rahegi", "chahiye"]
    text_lower = text.lower()
    hindi_count = sum(1 for w in hindi_words if f" {w} " in f" {text_lower} ")
    return "no" if hindi_count >= 2 else "yes"

def is_health(text):
    health_words = ["medicine", "doctor", "hospital", "pain", "fever", "disease",
                    "treatment", "health", "blood", "test", "prescription", "tablet",
                    "capsule", "syrup", "injection", "surgery", "diagnosis", "symptom",
                    "allergy", "infection", "diabetes", "bp", "pressure", "cough",
                    "cold", "stomach", "liver", "kidney", "heart", "lung", "skin",
                    "ayurveda", "ayurvedic", "herbal", "remedy", "cure", "medical",
                    "pharmacy", "pharma", "lab", "clinic", "consultation", "consult",
                    "patient", "nurse", "dr.", "physician", "specialist", "checkup",
                    "dawa", "dawai", "dard", "bimari", "ilaj", "nuskha", "upay",
                    "acidity", "digestion", "weight", "fitness", "nutrition", "diet",
                    "vitamin", "supplement", "protein", "calcium", "iron", "glucose"]
    text_lower = text.lower()
    return "yes" if any(w in text_lower for w in health_words) else "no"

def has_basilectal(text):
    features = ["very very", "very worst", "very bad", "only", "itself",
                "since", "itself", "isn't it", "na ", " na?", "bhai",
                "sir ", "mam ", "madam", "ji ", " ji,", " ji.",
                "kindly do the needful", "do the needful",
                "prepone", "out of station", "revert back",
                "good name", "native place", "passing out",
                "karo", "hai ", "nahi", "aap ", "hum ", "bahot",
                "bohot", "accha", "theek", "bilkul", "zaroor",
                "please ", "pls ", "plz ", "kindly "]
    text_lower = text.lower()
    return "yes" if any(f in text_lower for f in features) else "no"

# Load existing tagged IDs to avoid duplicates
existing_ids = set()
csv_path = "annotations/pilot_tagging.csv"
if os.path.exists(csv_path):
    with open(csv_path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            existing_ids.add(row["item_id"])

# Tag new items
new_rows = []
from collections import defaultdict
source_counts = defaultdict(int)

for item in data:
    if item["item_id"] in existing_ids:
        continue
    src = item["source"]
    if source_counts[src] >= 20:
        continue
    text = item["raw_text"]
    if len(text.strip()) < 5:
        continue
    row = {
        "item_id": item["item_id"],
        "source": src,
        "stratum": item["stratum"],
        "raw_text": text[:150].replace('"', "'"),
        "is_english": is_english(text),
        "is_health": is_health(text),
        "has_basilectal_features": has_basilectal(text),
        "notes": "auto-tagged"
    }
    new_rows.append(row)
    source_counts[src] += 1

# Append to CSV
with open(csv_path, "a", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["item_id","source","stratum",
                                            "raw_text","is_english","is_health",
                                            "has_basilectal_features","notes"])
    writer.writerows(new_rows)

print(f"Added {len(new_rows)} new rows")
from collections import Counter
sources = Counter(r["source"] for r in new_rows)
for src, cnt in sorted(sources.items()):
    print(f"  {src}: {cnt}")