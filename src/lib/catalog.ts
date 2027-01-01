import { loadYaml } from "./load";

export type VendorId = "AMD" | "Lattice" | "Gowin" | "Efinix";

export type Price = {
  display: string;
  amount?: number;
  currency?: string;
  source?: string;
  date?: string;
  verified?: boolean;
  status?: string;
  note?: string;
  academic?: {
    amount: number;
    currency: string;
    source: string;
    date: string;
  };
  reference_price?: {
    amount: number;
    currency: string;
    source?: string;
    seller?: string;
    date: string;
    note?: string;
  };
  usd_conversion?: {
    approximate_amount: number;
    currency: string;
    status: string;
  };
};

export type BuyLink = {
  seller: string;
  url: string;
  affiliate_url: string;
  price_note: string;
  checked: string;
};

export type Board = {
  buy_links: BuyLink[];
  id: string;
  name: string;
  maker: string;
  vendor: VendorId;
  family: string;
  type: string;
  fpga_part: string;
  logic: { description: string; stat_input: number };
  memory: { description: string; stat_input_mb: number };
  io: string[];
  io_description: string;
  io_points: number;
  toolchain: string[];
  free_tools: boolean;
  free_tools_note: string;
  open_source_flow: string;
  price: Price;
  status: string;
  status_note?: string;
  skill_level: string;
  stats: {
    logic: number;
    memory: number;
    io: number;
    ease: number;
    value: number | null;
  };
  blurb: string;
  official_url: string;
  sources: string[];
  stat_notes?: string[];
};

export type Vendor = {
  main: string;
  dark: string;
  label: string;
};

export type DeckData = {
  researched: string;
  notes: string[];
  vendors: Record<VendorId, Vendor>;
  boards: Board[];
};

export type GlossaryTerm = {
  id: string;
  term: string;
  aliases: string[];
  short: string;
  definition: string;
};

const deck = loadYaml<DeckData>("boards.yaml");
const glossary = loadYaml<{ terms: GlossaryTerm[] }>("glossary.yaml");

export const researched = deck.researched;
export const deckNotes = deck.notes;
export const vendors = deck.vendors;
export const boards = deck.boards;
export const terms = glossary.terms;

export function boardById(id: string): Board | undefined {
  return boards.find((board) => board.id === id);
}

export function statusLabel(status: string): string {
  if (status === "unverified") return "Unverified";
  return status;
}

export function statusKind(status: string): string {
  if (status === "Available") return "available";
  if (status === "Sold out") return "soldout";
  if (status === "Discontinued") return "discontinued";
  return "unverified";
}

export function skillTags(skill: string): string[] {
  const text = skill.toLowerCase();
  const tags: string[] = [];
  if (text.includes("beginner")) tags.push("beginner");
  if (text.includes("intermediate")) tags.push("intermediate");
  if (text.includes("advanced")) tags.push("advanced");
  return tags;
}

export function priceBandLabel(board: Board): string {
  const price = board.price;
  if (price.display === "check seller" || price.status === "unverified" || price.verified === false) {
    return "check seller";
  }
  if (price.currency === "EUR") return "€200+";
  const amount = price.amount;
  if (typeof amount !== "number") return "check seller";
  if (amount < 50) return "Under $50";
  if (amount < 100) return "$50–$100";
  if (amount < 200) return "$100–$200";
  return "$200+";
}

export function checkedDate(board: Board): string {
  return board.price.date || board.buy_links[0]?.checked || "";
}

type AffiliateConfig = {
  programs: Record<string, { tag?: string; param?: string }>;
};

const affiliates = loadYaml<AffiliateConfig>("affiliates.yaml", "src/config");

export function resolveBuyLink(link: BuyLink): { href: string; affiliate: boolean } {
  const explicit = link.affiliate_url?.trim();
  if (explicit) return { href: explicit, affiliate: true };

  const seller = link.seller.toLowerCase();
  const program = seller.includes("amazon")
    ? affiliates.programs.amazon
    : seller.includes("digi-key") || seller.includes("digikey")
      ? affiliates.programs.digikey
      : seller.includes("mouser")
        ? affiliates.programs.mouser
        : affiliates.programs.other;
  const tag = program?.tag?.trim();
  if (!tag) return { href: link.url, affiliate: false };

  const url = new URL(link.url);
  url.searchParams.set(program?.param || "tag", tag);
  return { href: url.toString(), affiliate: true };
}

export function priceBand(board: Board): string {
  const price = board.price;
  if (price.display === "check seller" || price.status === "unverified" || price.verified === false) {
    return "check-seller";
  }
  if (price.currency && price.currency !== "USD") return "other-currency";
  const amount = price.amount;
  if (typeof amount !== "number") return "check-seller";
  if (amount < 50) return "under-50";
  if (amount < 100) return "50-100";
  if (amount < 200) return "100-200";
  return "200-plus";
}

export function statText(value: number | null): string {
  return value === null ? "n/a" : `${value}/10`;
}

const aliasIndex = terms
  .flatMap((term) => term.aliases.map((alias) => ({ alias, term })))
  .sort((a, b) => b.alias.length - a.alias.length);

function escapeHtml(value: string): string {
  return value
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

export function linkTerms(text: string): string {
  const escaped = escapeHtml(text);
  const pattern = new RegExp(
    `\\b(${aliasIndex.map((item) => item.alias.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("|")})\\b`,
    "g",
  );
  return escaped.replace(pattern, (match) => {
    const found = aliasIndex.find((item) => item.alias === match);
    if (!found) return match;
    return `<button type="button" class="term" data-term="${found.term.id}" aria-expanded="false">${match}</button>`;
  });
}
