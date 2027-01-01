# Silicon Deck

A static prototype of Silicon Deck, an FPGA education site from Joey Reed of The Bitstream LLC. Boards are shown as collectible 8-bit cards.

## Stack

Astro builds a static site. Board, tool, glossary, path, quiz, and getting-started content lives in `src/data/*.yaml`, so the cards can change without rewriting pages.

## Develop

```bash
npm install
npm run dev
```

```bash
npm run build
npm run preview
```

## Data

`src/data/boards.yaml` is the source of truth for the 15 boards. Keep `check seller` and `unverified` values as written. Stat scores, including Value, are stored in that file and are not recalculated by the site. A null Value is shown as n/a.

Price bands on the Deck are filters only. They use a verified USD amount when the board file has one. Boards marked `check seller` stay in the check-seller band. ULX3S is listed in euros, so it uses the other-currency band.

## Art and fonts

Board pictures are original SVG pixel art in `public/art`. Fonts are self-hosted in `public/fonts`, with OFL texts in `public/licenses`.
