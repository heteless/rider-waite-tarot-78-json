# 78-Card Rider-Waite-Smith Tarot JSON (CC BY 4.0)

A clean, zero-auth, CORS-enabled JSON reference dataset for all **78 Rider-Waite-Smith tarot cards** — including Major and Minor Arcana, numerals, suits, elements, yes/no lean, core keywords, artwork URLs, and full meaning guides.

- **Live JSON endpoint (CORS `*`)**: https://tarot-wisdom.com/data/tarot-78-cards.json
- **Free zero-tracking Daily Card embed widget** (Notion / WordPress / Webflow / Squarespace): https://tarot-wisdom.com/embed/
- **Full illustrated 78-card library**: https://tarot-wisdom.com/tarot-card-meanings/
- **52-Card Destiny (Cardology) calculator**: https://tarot-wisdom.com/cards-of-destiny-calculator/
- **Tarot Birth Card calculator**: https://tarot-wisdom.com/tarot-birth-card-calculator/

## Dataset Schema

Each entry in `cards` includes:

| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | `number` | Numeric card index (`0`–`77`) |
| `slug` | `string` | Stable URL slug (e.g. `"the-star"`, `"two-of-cups"`) |
| `numeral` | `string` | Roman numeral or rank label |
| `name` | `string` | English card name |
| `arcana` | `"Major Arcana" \| "Minor Arcana"` | Arcana group |
| `suit` | `string \| null` | `"Wands"`, `"Cups"`, `"Swords"`, `"Pentacles"`, or `null` for Major Arcana |
| `element` | `string` | Traditional elemental pairing (`Fire`, `Water`, `Air`, `Earth`) |
| `yesNo` | `"Yes" \| "No" \| "Maybe"` | Quick upright yes/no tendency |
| `keywords` | `string` | Concise upright keywords |
| `hasPaintedArt` | `boolean` | Whether a painted WebP illustration is live (`50` of `78` as of 2026-12-30; remaining cards use crisp SVG placeholders until completed) |
| `imageUrl` | `string` | Direct card image URL |
| `url` | `string` | Full upright & reversed meaning guide |

## Quick Usage

### JavaScript / Browser / Node 18+
```js
const res = await fetch('https://tarot-wisdom.com/data/tarot-78-cards.json');
const deck = await res.json();
const card = deck.cards[Math.floor(Math.random() * deck.cards.length)];
console.log(`${card.name} (${card.element}, ${card.yesNo}): ${card.keywords}`);
```

### Python 3 (zero dependencies)
See [`examples/daily_card.py`](examples/daily_card.py).

### Free Embeddable Daily Tarot Card Widget
Works inside **Notion** (`/embed` with `https://tarot-wisdom.com/embed/daily-card/`), **WordPress**, **Webflow**, **Squarespace**, and plain HTML — zero ads and zero third-party tracking inside the frame:

```html
<iframe
  src="https://tarot-wisdom.com/embed/daily-card/"
  title="Daily Tarot Card"
  width="340"
  height="290"
  loading="lazy"
  style="border:0;border-radius:16px;max-width:100%;overflow:hidden;"
></iframe>
<p style="font-size:12px;margin-top:6px;">
  Daily card by <a href="https://tarot-wisdom.com/daily-tarot/" rel="noopener">Tarot Wisdom</a>
</p>
```

See [`examples/embed.html`](examples/embed.html) or preview live at https://tarot-wisdom.com/embed/.

## License & Attribution

Licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)**.
You are free to use, adapt, and redistribute this dataset for personal, educational, or commercial projects with attribution linking back to **[Tarot Wisdom](https://tarot-wisdom.com)**.
