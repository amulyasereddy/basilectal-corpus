from googleapiclient.discovery import build
import json, os
from datetime import datetime
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv("YOUTUBE_API_KEY")
youtube = build("youtube", "v3", developerKey=api_key)

# Indian health/home remedy related search queries
queries = [
    "Indian home remedies health tips",
    "ayurveda health tips hindi",
    "Indian diet health advice"
]

items = []

for query in queries:
    print(f"Searching: {query}")
    try:
        search_res = youtube.search().list(
            q=query,
            type="video",
            part="id,snippet",
            maxResults=10,
            relevanceLanguage="en",
            regionCode="IN"
        ).execute()

        for video in search_res.get("items", []):
            video_id = video["id"]["videoId"]
            print(f"  Getting comments for video: {video_id}")
            try:
                comments_res = youtube.commentThreads().list(
                    part="snippet",
                    videoId=video_id,
                    maxResults=15,
                    textFormat="plainText"
                ).execute()

                for c in comments_res.get("items", []):
                    text = c["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
                    if len(text.strip()) > 10:
                        items.append({
                            "item_id": f"youtube_{c['id']}",
                            "source": "youtube",
                            "stratum": "C",
                            "raw_text": text,
                            "url": f"https://youtube.com/watch?v={video_id}",
                            "scraped_at": datetime.utcnow().isoformat()
                        })
            except Exception as e:
                print(f"    Comments disabled or error: {e}")

            if len(items) >= 200:
                break

    except Exception as e:
        print(f"  Search error: {e}")

    if len(items) >= 200:
        break

with open("raw_data/youtube_pilot.json", "w", encoding="utf-8") as f:
    json.dump(items[:200], f, ensure_ascii=False, indent=2)

print(f"\nDone! Saved {min(len(items), 200)} items to raw_data/youtube_pilot.json")