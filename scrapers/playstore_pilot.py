from google_play_scraper import reviews, Sort
import json
from datetime import datetime

apps = {
    "1mg":      "com.aranoah.healthkart.plus",
    "pharmeasy":"com.phonegap.rxpal",
    "practo":   "com.practo.fabric",
    "apollo":   "com.apollo.patientapp",
    "netmeds":  "com.NetmedsMarketplace.Netmeds"
}

all_items = []

for name, app_id in apps.items():
    print(f"Scraping {name} ({app_id})...")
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
                    "stratum": "A",
                    "raw_text": r["content"],
                    "url": f"https://play.google.com/store/apps/details?id={app_id}",
                    "scraped_at": datetime.utcnow().isoformat()
                })
                count += 1
        print(f"  Got {count} reviews")
    except Exception as e:
        print(f"  Error: {e}")

with open("raw_data/playstore_pilot.json", "w", encoding="utf-8") as f:
    json.dump(all_items[:200], f, ensure_ascii=False, indent=2)

print(f"\nDone! Saved {min(len(all_items), 200)} items to raw_data/playstore_pilot.json")