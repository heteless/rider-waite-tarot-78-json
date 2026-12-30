// Zero-dependency example (Node 18+ or browser)
const DATASET_URL = 'https://tarot-wisdom.com/data/tarot-78-cards.json';

async function main() {
  const res = await fetch(DATASET_URL);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const deck = await res.json();
  const card = deck.cards[Math.floor(Math.random() * deck.cards.length)];

  console.log(`${card.numeral} — ${card.name}`);
  console.log(`Arcana: ${card.arcana} | Element: ${card.element} | Yes/No: ${card.yesNo}`);
  console.log(`Keywords: ${card.keywords}`);
  console.log(`Meaning guide: ${card.url}`);
}

main().catch(console.error);
