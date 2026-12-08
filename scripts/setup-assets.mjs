import { cpSync, mkdirSync } from "node:fs";
import { fileURLToPath } from "node:url";
const root = new URL("../", import.meta.url);
const source = fileURLToPath(
  new URL("node_modules/monaco-editor/min/vs", root),
);
const target = fileURLToPath(new URL("public/monaco/vs", root));
mkdirSync(target, { recursive: true });
cpSync(source, target, { recursive: true });
console.log("Prepared local Monaco assets.");
