"""
Built-in skill: Web Search via DuckDuckGo (no API key needed).
"""

import urllib.request
import urllib.parse
import json
from src.skills.engine import BaseSkill


class WebSearchSkill(BaseSkill):
    name = "web_search"
    description = "Search the web using DuckDuckGo"
    triggers = ["search for", "look up", "google", "find out", "what is the latest", "search the web"]

    def run(self, input: str) -> str:
        # Extract query
        query = input
        for trigger in self.triggers:
            query = query.lower().replace(trigger, "").strip()

        encoded = urllib.parse.quote(query)
        url = f"https://api.duckduckgo.com/?q={encoded}&format=json&no_html=1&skip_disambig=1"

        try:
            with urllib.request.urlopen(url, timeout=10) as resp:
                data = json.loads(resp.read())

            abstract = data.get("AbstractText", "")
            if abstract:
                return f"Web search result: {abstract[:500]}"

            related = data.get("RelatedTopics", [])
            if related:
                first = related[0]
                text = first.get("Text", "") if isinstance(first, dict) else ""
                if text:
                    return f"Web search result: {text[:500]}"

            return "No results found."

        except Exception as e:
            return f"Search failed: {e}"
