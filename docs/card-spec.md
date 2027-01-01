# Silicon Deck card design spec

Source: [Silicon Deck prototype board research](https://cursor.com/canvas/store-d3c1a887-4471-43fd-a3b8-70a352fe068a/66aaa608-1f3c-4a2e-b784-8751a8735f54), researched Dec 31, 2026. Board data is in `boards.yaml`. The site name stays **Silicon Deck**.

The look is NES-era 8-bit: a limited palette, hard pixel edges, and blocky borders, all drawn from scratch. Cards are portrait, like a collectible card, and every stat has a plain-language label. Use original art only. No Nintendo characters, logos, fonts, or trade dress.

## Layout

From top to bottom:

| Part | Spec |
| --- | --- |
| Name bar | Board name in the pixel display font, with the vendor badge on the right, filled with the vendor's dark color |
| Illustration | Original pixel-art board, about 96 × 64 pixels scaled up by whole numbers, with the chip tinted in the vendor color |
| Type badge | Vendor family, for example "Lattice · ECP5" |
| Stat bars | Five rows of ten blocks: Logic, Memory, I/O, Ease, Value, each with its number out of 10 |
| Flavor text | One or two sentences in our own words, separated by a dashed pixel rule |
| Footer | Skill-level badge and a "Board page" link to the detail page and official page |

The sample cards also show the FPGA part and family directly below the illustration.

Type is the vendor family, shown as a colored badge: AMD/Xilinx red, Lattice green, Gowin amber, Efinix purple. Rarity can come later from availability and price: Common for boards that are easy to buy and cheap, Rare for discontinued or hard-to-find boards. Keep rarity separate from stats so a rare card is not read as a better card.

Show Sold out, Discontinued, or unverified availability as a separate tag.

## Palette

| Role | Hex |
| --- | --- |
| Outline / shadow | #0C0C14 |
| Card background | #181828 |
| Card border and light text | #F4F0E0 |
| Muted text | #B8B8C8 |
| Screen background | #0C2A3A |
| Board PCB green | #1F7A3A |
| AMD / Xilinx | #D84848 |
| Lattice | #4C9A4C |
| Gowin | #F0B428 |
| Efinix | #9C5CD0 |
| Link blue | #7CC4F0 |
| Empty stat block | #3A3A4A |

Additional colors used in the sample cards:

| Vendor | Name bar | Badge |
| --- | --- | --- |
| AMD / Xilinx | #8C2020 | #D84848 |
| Lattice | #245C24 | #4C9A4C |
| Gowin | #9C6C10 | #F0B428 |
| Efinix | #5C2C8C | #9C5CD0 |

- Vendor badge text: #0C0C14.
- Illustration and flavor-text divider: #5C5C78.
- Sample stat bars: the first three blocks are green (#4C9A4C), blocks four through seven are amber (#F0B428), and blocks eight through ten are red (#D84848). Unfilled blocks are #3A3A4A. Each block has a 1 px border in #0C0C14.

## Fonts

| Font | Use | License | Source |
| --- | --- | --- | --- |
| Press Start 2P | Card names and headings | SIL Open Font License 1.1 | https://fonts.google.com/specimen/Press+Start+2P/about |
| Silkscreen | Stat labels, badges, body text on cards | SIL Open Font License 1.1 | https://fonts.google.com/specimen/Silkscreen/about |
| Pixelify Sans | Longer reading text where a pixel feel is wanted | SIL Open Font License 1.1 | https://github.com/eifetx/Pixelify-Sans |
| VT323 | Terminal-style numbers and code snippets | SIL Open Font License 1.1 | https://fonts.google.com/specimen/VT323 |

Self-host these fonts. Fallback in the sample cards: Courier New, monospace.

## Borders and shadow

- 4 px solid light border (#F4F0E0), 4 px dark outline (#0C0C14), and a hard 8 px offset shadow with no blur.
- Corners stay square.
- Use crisp pixel rendering (`image-rendering: pixelated`, or `shape-rendering: crispEdges` for SVG). Scale illustrations by whole-number factors so pixels stay sharp.
- Sample CSS: `border: 4px solid #F4F0E0; outline: 4px solid #0C0C14; box-shadow: 8px 8px 0 #0C0C14;`
- Name bar: 3 px solid #F4F0E0. Illustration: 3 px solid #5C5C78. Flavor text: separated by `2px dashed #5C5C78`.

## Animation

- Hover: the card lifts 4 px up and left and the shadow grows, in stepped motion.
- Optional flip reveals specs, toolchain, and the official link on the back.
- Keyboard focus gets the same highlight.
- Reduced-motion settings turn animation off.

## Responsive and mobile rules

- One card per row on phones, two on tablets, three or four on desktop.
- Sample cards use a wrapping layout: each card is `flex: 1 1 250px`, with `max-width: 320px` and `box-sizing: border-box`. Leave room for the offset shadow.
- Allow the header, stat rows, and footer to wrap on narrow screens.
- Keep illustrations crisp by scaling by whole-number factors.

## Readability

- Stat labels are words, not icons, and each bar shows its number.
- A glossary popover explains LUTs, block RAM, and Pmod.
- Every bar reads the same way: more is better. For Value, a higher score means a lower price.

## Stat calculation

Each stat is a whole number from 1 to 10, drawn as ten pixel blocks. Logic and Memory use fixed bands so scores stay stable as boards are added.

Use the `stats` stored in `boards.yaml`, especially for Value, because the research Page describes Value in two conflicting ways (see below).

### Logic — How much logic fits

Use the LUT-equivalent count. AMD parts have 4 LUTs per slice. Other vendors are scored on the counts they publish.

| Score | Count |
| --- | --- |
| 1 | below 6,000 |
| 2 | from 6,000 |
| 3 | from 10,000 |
| 4 | from 16,000 |
| 5 | from 24,000 |
| 6 | from 36,000 |
| 7 | from 50,000 |
| 8 | from 70,000 |
| 9 | from 90,000 |
| 10 | from 120,000 |

### Memory — Room for data

On-chip RAM plus board RAM, stored as `memory.stat_input_mb`.

| Score | Memory (MB) |
| --- | --- |
| 1 | below 0.125 |
| 2 | from 0.125 |
| 3 | from 0.5 |
| 4 | from 2 |
| 5 | from 8 |
| 6 | from 16 |
| 7 | from 32 |
| 8 | from 128 |
| 9 | from 256 |
| 10 | from 512 |

Both Logic and Memory start at 1 and add 1 for every threshold the value is greater than or equal to.

### I/O — Things to plug in and press

Feature points out of 9: Pmod, Arduino header, video, Ethernet, audio, storage slot, many switches/LEDs, USB host, camera/display. The score is:

`clamp(round(io_points × 10 / 9), 1, 10)`

### Ease — Beginner friendly

Editorial score from 1 to 10, considering built-in switches and LEDs, an onboard programmer, free tools, tutorials, and a Python option. Skill levels are also editorial.

### Value — Easier on the wallet

The research Page is inconsistent here. The values shown in its stats table and sample cards were produced by the code below, and those are the values exported to `boards.yaml`.

Code used for the displayed scores: start at 1 and add 1 for each threshold in `[250, 175, 125, 90, 60, 40, 25, 15]` where the USD price is below that threshold. This produces scores from 1 to 9:

| Score | USD price |
| --- | --- |
| 9 | below $15 |
| 8 | from $15, below $25 |
| 7 | from $25, below $40 |
| 6 | from $40, below $60 |
| 5 | from $60, below $90 |
| 4 | from $90, below $125 |
| 3 | from $125, below $175 |
| 2 | from $175, below $250 |
| 1 | from $250 |

The written table on the same Page instead says: 10 below $15; 9 below $25; 8 below $40; 7 below $60; 6 below $90; 5 below $125; 4 below $175; 3 below $250; 2 below $330; 1 from $330. Which rule to adopt is still open; do not silently recompute the exported values.

An unknown price shows n/a (`stats.value: null`). Where the current price is unverified, display `price.display` ("check seller") rather than an older reference price. Some of these boards still carry a Value score derived from an older or converted price, noted in `stat_notes`.

## Compliance notes

Build the prototype with hand-curated static specs, our own descriptions, original pixel art, and plain links to official product pages. Show price only as a rough band with the source and date. Add live prices later only through a program whose terms allow it.

| Source | Store or cache | Show prices publicly | Build a database | Limits and attribution | Commercial use |
| --- | --- | --- | --- | --- | --- |
| Digi-Key API | No storage right is granted beyond display for the permitted purpose | Only on pages whose principal purpose is driving Digi-Key sales | No: section 5.1(e) bars using the data to update or create your own database | Per-day and per-minute limits are reported in response headers; the agreement states no fixed number. Must attribute Digi-Key clearly | Only for the permitted purposes; not for competing uses |
| Mouser API | Unverified: terms page returned an access-denied response | Unverified | Unverified | Unverified | Unverified |
| Nexar / Octopart API | Cache or store for at most 24 hours; no self-hosting datasheets or images | Allowed in your application, with attribution | Mass aggregation for predictive analytics needs written consent; historical price trends are prohibited | Followable link to Octopart or the Octopart part page on search-indexed pages | Allowed within the license; free evaluation returns up to 100 matched parts, paid plans above that |
| Amazon Associates | Non-image content up to 24 hours, then refresh; images may not be stored | Only via Amazon-served links or the PA API, with a timestamp and disclaimer | Only ASINs may be stored indefinitely | Must state "As an Amazon Associate I earn from qualifying purchases." Sites directed at children under 13 are not allowed | Yes, as an affiliate |
| Digilent affiliate | Not a data feed | Not applicable | Not applicable | Third-party directories list 5% commission through CJ; not confirmed on a Digilent page | Likely, unverified |
| Mouser affiliate | Not checked | Not applicable | Not applicable | No official program page found | Unverified |

Digi-Key's agreement prohibits building a database from its data. The earlier figure of 1,000 calls per day could not be re-confirmed, because the FAQ describes the limit headers without giving a number. Silicon Deck teaches and compares boards rather than mainly driving Digi-Key sales, so Digi-Key API data is a poor fit. Mouser's terms could not be loaded and remain unverified; do not use Mouser data until they are reviewed.

### Photos, text, trademarks, and disclosure

- Specs such as LUT counts and connector lists are facts, but product photos and marketing descriptions are protected by copyright. Write every blurb ourselves and draw every board as original pixel art.
- Use board and vendor names only to identify the product, in plain text. Do not use vendor logos, and do not imply endorsement or sponsorship.
- The card style is an original 8-bit look. Do not use Nintendo characters, logos, fonts, or the look of its trading cards or game screens.
- Once affiliate links are added, put a clear disclosure next to the links, such as "We may earn a commission from links on this page." The FTC asks for disclosures that are clear, conspicuous, and close to the recommendation.
- The audience includes young people. If the site collects any personal data from children under 13, COPPA applies, so the prototype should have no accounts, comments, or tracking.

### Later path to live prices

1. Start with price bands checked by hand once a month, with the source and date shown.
2. If live prices are wanted, ask Digi-Key or Mouser in writing whether display on an education site is allowed, or use an affiliate program's approved links and widgets.
3. Nexar can show current prices with attribution, but its 24-hour cache limit and ban on price history rule out stored price tracking.
4. Amazon Associates is a weaker fit for a site aimed partly at children under 13.

### Compliance sources

- Digi-Key API User Agreement: https://developer.digikey.com/api-user-agreement
- Digi-Key API FAQ: https://developer.digikey.com/faq
- Mouser API terms (could not be loaded): https://www.mouser.com/apiterms/
- Nexar API license terms: https://nexar.com/api/legal
- Nexar API plans: https://nexar.com/compare-plans
- Amazon Associates Operating Agreement: https://affiliate-program.amazon.com/help/operating/agreement
- Amazon Associates Program Policies: https://affiliate-program.amazon.com/help/operating/policies
- Digilent affiliate program directory listing: https://www.postaffiliatepro.com/affiliate-program-directory/digilent-affiliate-program/
- FTC Endorsement Guides: https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking

## Suggested build

Static site, with Hugo or Astro still open. Use YAML data, SVG pixel art, and self-hosted OFL fonts. Prototype pages: home deck grid with vendor and level filters, one page per board, a first kit quiz, a tools page, and a glossary. Add-ons and daughter boards are out of scope for the prototype.
