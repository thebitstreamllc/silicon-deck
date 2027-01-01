import { readFileSync } from "node:fs";
import { join } from "node:path";
import { parse } from "yaml";

export function loadYaml<T>(fileName: string): T {
  const path = join(process.cwd(), "src/data", fileName);
  return parse(readFileSync(path, "utf8")) as T;
}
