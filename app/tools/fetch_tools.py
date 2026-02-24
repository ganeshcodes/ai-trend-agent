# app/tools/fetch_tools.py
import feedparser
from email.utils import parsedate_to_datetime
from datetime import datetime

# ----------------------
# Data sources
# ----------------------
SOURCES = [
    {"name": "arxiv_ai", "url": "http://export.arxiv.org/rss/cs.AI"},
    {"name": "openai_blog", "url": "https://openai.com/news/rss.xml"},
]

def fetch_feed(source_url):
    """
    Fetch RSS/Atom feed and return list of dicts:
    {title, link, summary, published}
    """
    feed = feedparser.parse(source_url)
    items = []
    for entry in feed.entries:
        published = entry.get("published", None)
        # convert published date to local timezone
        local_tz = datetime.now().astimezone().tzinfo
        published_in_localtz = parsedate_to_datetime(published).astimezone(local_tz) if published else None
        # get all items from today's date (for source arxiv, get only new announcements to avoid duplicates)
        if published_in_localtz and published_in_localtz.date() == datetime.now().date() and \
            (source_url != "http://export.arxiv.org/rss/cs.AI" or entry.get("arxiv_announce_type", "") == "new"):
            items.append({
                "title": entry.get("title", ""),
                "link": entry.get("link", ""),
                "summary": entry.get("summary", ""),
                "published": entry.get("published", str(datetime.now()))
            })
    return items

def fetch_all_sources():
    all_items = []
    for src in SOURCES:
        items = fetch_feed(src["url"])
        for item in items:
            item["source"] = src["name"]
        all_items.extend(items)
    return all_items