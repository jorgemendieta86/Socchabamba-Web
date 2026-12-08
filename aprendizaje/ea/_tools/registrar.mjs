import { readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";

const here = dirname(fileURLToPath(import.meta.url));
const catalogPath = resolve(here, "..", "catalogo.js");
const nuevasPath = resolve(here, "nuevas_fichas.json");

const src = readFileSync(catalogPath, "utf8");
const cat = new Function(`${src}\nreturn catalogoEA;`)();
const nuevas = JSON.parse(readFileSync(nuevasPath, "utf8"));

let reemplazadas = 0;
for (const [id, ficha] of Object.entries(nuevas)) {
    if (cat.fichas[id]) reemplazadas += 1;
    cat.fichas[id] = ficha;
}

const salida = `const catalogoEA = ${JSON.stringify(cat, null, 2)};\n`;
writeFileSync(catalogPath, salida, "utf8");

const estados = {};
for (const ficha of Object.values(cat.fichas)) {
    estados[ficha.state] = (estados[ficha.state] || 0) + 1;
}
console.log(
    `Fichas: ${Object.keys(cat.fichas).length} · nuevas: ${Object.keys(nuevas).length} · reemplazadas: ${reemplazadas}`
);
console.log(
    `Estados: ${Object.entries(estados)
        .map(([k, v]) => `${k}=${v}`)
        .join(" · ")}`
);
