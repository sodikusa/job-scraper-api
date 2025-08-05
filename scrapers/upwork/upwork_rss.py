import feedparser, time, logging
from urllib.parse import quote
from typing import List
from scrapers.base import ScraperBase
from .models import JobPost

class UpworkRSSScraper(ScraperBase):
    def __init__(self, keywords: List[str], category: str = "web-development", max_entries: int = 50):
        self.keywords = keywords
        self.category = category
        self.max_entries = max_entries
        logging.basicConfig(filename="upwork_rss.log", level=logging.INFO)

    def build_url(self, keyword: str) -> str:
        return f"https://www.upwork.com/ab/feed/jobs/rss?q={quote(keyword)}&category2={self.category}"

    def fetch_feed(self, url: str):
        for _ in range(3):
            feed = feedparser.parse(url)
            if not feed.bozo:
                return feed
            time.sleep(1)
        return None

    def scrape(self) -> List[JobPost]:
        jobs = []
        for kw in self.keywords:
            feed = self.fetch_feed(self.build_url(kw))
            if not feed:
                continue
            for entry in feed.entries[:self.max_entries]:
                jobs.append(JobPost(
                    title=entry.title,
                    link=entry.link,
                    summary=entry.summary,
                    published=entry.get("published", ""),
                    author=entry.get("author", ""),
                ))
        return jobs

    def scrape_job_page(self, url: str) -> dict:
        return {"url": url, "detail": "Not implemented in RSS"}
