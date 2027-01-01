import { terms } from "../lib/catalog";

export function GET() {
  return new Response(JSON.stringify(terms), {
    headers: { "Content-Type": "application/json" },
  });
}
