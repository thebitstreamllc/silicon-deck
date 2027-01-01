# Silicon Deck

A static FPGA board directory from Joey Reed of The Bitstream LLC.

## Stack

Astro builds a static site. Board, tool, glossary, and getting-started content lives in YAML.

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

`src/data/boards.yaml` is the source of truth for the 15 boards. Specs and stat values are stored there and are not recalculated. Keep `check seller` and `unverified` values as written.

Each board has a `buy_links` list. A button uses `affiliate_url` when that field is set, and otherwise uses `url`. Affiliate program tags live in `src/config/affiliates.yaml` and start empty.

The home page shows price bands with the checked date. It does not show live prices.

Find My Kit and the learning paths remain in the repo, but they are not linked from the site.
