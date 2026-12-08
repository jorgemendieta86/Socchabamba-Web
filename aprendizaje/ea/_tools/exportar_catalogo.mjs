import { readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";

const here = dirname(fileURLToPath(import.meta.url));
const src = readFileSync(resolve(here, "..", "catalogo.js"), "utf8");
const factory = new Function(`${src}\nreturn catalogoEA;`);
const cat = factory();
writeFileSync(
    resolve(here, "catalogo.json"),
    JSON.stringify(cat, null, 2) + "\n",
    "utf8"
);
console.log(
    `Áreas: ${cat.areas.length} · Fichas: ${Object.keys(cat.fichas).length}`
);
