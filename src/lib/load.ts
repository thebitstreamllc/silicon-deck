import { readFileSync } from "node:fs";
import { join } from "node:path";
import { parse } from "yaml";

export function loadYaml<T>(fileName: string, folder = "src/data"): T {
  const path = join(process.cwd(), folder, fileName);
  return parse(readFileSync(path, "utf8")) as T;
}
