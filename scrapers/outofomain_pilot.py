from google_play_scraper import reviews, Sort
import json
from datetime import datetime

apps = {
    "sharechat":      "in.sharechat.sharechatapp",
    "sharechat_lite": "in.mohalla.sharechatlite",
    "moj":            "in.mohalla.video",
    "dailyhunt":      "com.eterno.dailyhunt",
    "josh":           "com.josh.android"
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
            count=50
        )
        count = 0
        for r in result:
            if r["content"] and len(r["content"].strip()) > 10:
                all_items.append({
                    "item_id": f"{name}_{r['reviewId']}",
                    "source": name,
                    "stratum": "B",
                    "raw_text": r["content"],
                    "url": f"https://play.google.com/store/apps/details?id={app_id}",
                    "scraped_at": datetime.utcnow().isoformat()
                })
                count += 1
        print(f"  Got {count} reviews")
    except Exception as e:
        print(f"  Error: {e}")

with open("raw_data/outofomain_pilot.json", "w", encoding="utf-8") as f:
    json.dump(all_items[:200], f, ensure_ascii=False, indent=2)

print(f"\nDone! Saved {min(len(all_items), 200)} items")