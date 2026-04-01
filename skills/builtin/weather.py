"""Built-in skill: weather lookup via wttr.in (no API key needed)."""

import urllib.request
import json
from src.skills.engine import BaseSkill


class WeatherSkill(BaseSkill):
    name = "weather"
    description = "Gets current weather for any city"
    triggers = ["weather in", "weather for", "how is the weather", "temperature in", "is it raining"]

    def run(self, input: str) -> str:
        # Extract city name
        city = input
        for trigger in self.triggers:
            city = city.lower().replace(trigger, "").strip()
        city = city.strip("?").strip()

        if not city:
            city = "Islamabad"  # Default

        encoded_city = urllib.request.quote(city)
        url = f"https://wttr.in/{encoded_city}?format=j1"

        try:
            with urllib.request.urlopen(url, timeout=8) as resp:
                data = json.loads(resp.read())

            current = data["current_condition"][0]
            temp_c = current["temp_C"]
            feels_like = current["FeelsLikeC"]
            desc = current["weatherDesc"][0]["value"]
            humidity = current["humidity"]

            return (
                f"Weather in {city.title()}: {desc}, {temp_c}°C "
                f"(feels like {feels_like}°C), humidity {humidity}%"
            )
        except Exception as e:
            return f"Couldn't fetch weather for {city}: {e}"
