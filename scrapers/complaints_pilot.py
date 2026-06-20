from google_play_scraper import reviews, Sort
import json
from datetime import datetime

apps = {
    "medibuddy":   "in.medibuddy",
    "mfine":       "com.mfine",
    "healthifyme": "com.healthifyme.basic",
    "vhealth":     "com.aetna.iho.vhealth",
    "cult":        "com.cult.fit"
}

all_items = []

for name, app_id in apps.items():
    print(f"Scraping {name}...")
    try:
        result, _ = reviews(
            app_id,
            lang="en",
            country="in",
            sort=Sort.NEWEST,
            count=40
        )
        count = 0
        for r in result:
            if r["content"] and len(r["content"].strip()) > 10:
                all_items.append({
                    "item_id": f"{name}_{r['reviewId']}",
                    "source": name,
                    "stratum": "C",
                    "raw_text": r["content"],
                    "url": f"https://play.google.com/store/apps/details?id={app_id}",
                    "scraped_at": datetime.utcnow().isoformat()
                })
                count += 1
        print(f"  Got {count} reviews")
    except Exception as e:
        print(f"  Error: {e}")

with open("raw_data/complaints_pilot.json", "w", encoding="utf-8") as f:
    json.dump(all_items[:200], f, ensure_ascii=False, indent=2)

print(f"\nDone! Saved {min(len(all_items), 200)} items")