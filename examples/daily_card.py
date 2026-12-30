"""Zero-dependency Python 3 example: deterministic daily card from Tarot Wisdom JSON."""

import datetime
import json
import urllib.request

DATASET_URL = "https://tarot-wisdom.com/data/tarot-78-cards.json"


def daily_card():
    with urllib.request.urlopen(DATASET_URL, timeout=10) as resp:
        deck = json.load(resp)
    today = datetime.date.today()
    seed = today.year * 10000 + today.month * 100 + today.day
    idx = abs((seed * 2654435761) & 0xFFFFFFFF) % len(deck["cards"])
    return deck["cards"][idx]


if __name__ == "__main__":
    card = daily_card()
    print(f"{card['numeral']} — {card['name']} ({card['element']} · {card['yesNo']})")
    print(f"Keywords: {card['keywords']}")
    print(f"Full guide: {card['url']}")
