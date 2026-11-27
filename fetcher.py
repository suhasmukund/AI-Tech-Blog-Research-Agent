import feedparser
from datetime import datetime, timedelta, timezone
from time import mktime
import re

# Verify these URLs in your browser first; feed addresses can change
FEEDS = {
    "Google Developers": "https://developers.googleblog.com/feeds/posts/default",
    "Cloudflare": "https://blog.cloudflare.com/rss/",
    "Netflix Tech": "https://netflixtechblog.com/feed",
}

KEYWORDS = {
    "ai": ["ai", "llm", "agent", "gemini", "genai", "generative"],
    "ml": ["machine learning", "ml", "model", "training", "inference"],
    "cloud": ["cloud", "kubernetes", "serverless", "infrastructure", "edge"],
}

def get_latest_blogs(topic="ai", days=1):
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    words = KEYWORDS.get(topic.lower(), [])
    results = []

    for source, url in FEEDS.items():
        feed = feedparser.parse(url)
        print(f"{source}: {len(feed.entries)} entries fetched")  # debug line
        for entry in feed.entries:
            if not getattr(entry, "published_parsed", None):
                continue
            published = datetime.fromtimestamp(mktime(entry.published_parsed), timezone.utc)
            if published < cutoff:
                continue
            text = (entry.title + " " + entry.get("summary", "")).lower()
            if any(re.search(rf"\b{re.escape(w)}\b", text) for w in words):
                results.append({
                    "source": source,
                    "title": entry.title,
                    "link": entry.link,
                    "summary": entry.get("summary", "")[:800],
                })
    return results

if __name__ == "__main__":
    for b in get_latest_blogs("ai", days=7):
        print(b["source"], "|", b["title"])