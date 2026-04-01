"""
Example custom skill: Daily News Digest
Fetches top headlines from BBC RSS and summarizes them.

Usage in chat: "news digest" or "today's news"
"""

import urllib.request
import xml.etree.ElementTree as ET
from src.skills.engine import BaseSkill


class NewDigestSkill(BaseSkill):
    name = "news_digest"
    description = "Fetches today's top headlines"
    triggers = ["news digest", "today's news", "latest news", "top headlines"]

    RSS_FEEDS = {
        "world": "http://feeds.bbci.co.uk/news/world/rss.xml",
        "tech": "http://feeds.bbci.co.uk/news/technology/rss.xml",
    }

    def run(self, input: str) -> str:
        feed_key = "tech" if "tech" in input.lower() else "world"
        url = self.RSS_FEEDS[feed_key]

        try:
            with urllib.request.urlopen(url, timeout=8) as resp:
                content = resp.read()

            root = ET.fromstring(content)
            items = root.findall(".//item")[:5]

            headlines = []
            for item in items:
                title = item.findtext("title", "").strip()
                if title:
                    headlines.append(f"• {title}")

            if not headlines:
                return "No headlines found."

            label = "Tech" if feed_key == "tech" else "World"
            return f"📰 Top {label} Headlines:\n\n" + "\n".join(headlines)

        except Exception as e:
            return f"Could not fetch news: {e}"
