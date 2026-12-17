import { existsSync, readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";

const here = dirname(fileURLToPath(import.meta.url));
const eaDir = resolve(here, "..");
const catalogPath = resolve(eaDir, "catalogo.js");
const requireAll = process.argv.includes("--require-all");

const src = readFileSync(catalogPath, "utf8");
const cat = new Function(`${src}\nreturn catalogoEA;`)();

const ACTIVIDADES_POR_GRADO = ["01", "02", "03", "04", "05"];
const ESTADOS = ["lista", "borrador", "prevista"];

function estadoReal(id) {
    const ficha = cat.fichas[id];
    if (!ficha) return "prevista";
    if (ficha.state !== "lista") return ficha.state;
    const archivos = ficha.archivos || {};
    const rutas = [];
    for (const aud of ["estudiante", "docente"]) {
        for (const fmt of ["docx", "pdf"]) {
            const ruta = archivos[aud]?.[fmt];
            if (!ruta) return "borrador";
            rutas.push(ruta);
        }
    }
    const faltan = rutas.filter((r) => !existsSync(resolve(eaDir, r)));
    return faltan.length ? "borrador" : "lista";
}

function revisarRecursos(id) {
    const ficha = cat.fichas[id] || {};
    const imagen = ficha.imagen || {};
    const enlaces = Array.isArray(ficha.externos) ? ficha.externos : [];
    const errores = [];
    if (!imagen.svg || !existsSync(resolve(eaDir, imagen.svg))) errores.push(`sin SVG de imagen: ${id}`);
    if (!imagen.png || !existsSync(resolve(eaDir, imagen.png))) errores.push(`sin PNG de imagen: ${id}`);
    if (!imagen.alt || imagen.alt.trim().length < 12) errores.push(`sin texto alternativo: ${id}`);
    if (enlaces.length < 2) errores.push(`menos de 2 enlaces: ${id}`);
    for (const [i, enlace] of enlaces.entries()) {
        const ok = enlace.titulo && enlace.autor && enlace.tipo && enlace.anioOriginal &&
            /^\d{4}-\d{2}-\d{2}$/.test(enlace.verificadoEl || "") &&
            ["estudiante", "docente", "ambos"].includes(enlace.destinatario) &&
            /^https:\/\//i.test(enlace.url || "");
        if (!ok) errores.push(`enlace ${i + 1} incompleto: ${id}`);
    }
    return errores;
}

const totales = { lista: 0, borrador: 0, prevista: 0 };
const porArea = {};
const problemas = [];
let totalActividades = 0;

for (const area of cat.areas) {
    const areaTot = { lista: 0, borrador: 0, prevista: 0, total: 0 };
    const porComp = {};
    for (const comp of area.competencias) {
        const compTot = { lista: 0, borrador: 0, prevista: 0, total: 0 };
        for (const grade of Object.keys(comp.grados)) {
            for (const slot of ACTIVIDADES_POR_GRADO) {
                const id = `${area.id}-${comp.id}-${grade}-${slot}`;
                if (!comp.grados[grade].actividades[slot]) continue;
                totalActividades += 1;
                const estado = estadoReal(id);
                totales[estado] += 1;
                areaTot[estado] += 1;
                areaTot.total += 1;
                compTot[estado] += 1;
                compTot.total += 1;
                if (estado === "borrador" && cat.fichas[id]?.state === "lista") {
                    problemas.push(`Ficha lista con archivos faltantes: ${id}`);
                }
                problemas.push(...revisarRecursos(id));
            }
        }
        porComp[`${area.id}/${comp.id}`] = compTot;
    }
    porArea[area.nombre] = { ...areaTot, competencias: porComp };
}

const pct = ((totales.lista / totalActividades) * 100).toFixed(1);
console.log(`Actividades: ${totalActividades}`);
console.log(
    `Cobertura: ${totales.lista} lista · ${totales.borrador} borrador · ${totales.prevista} prevista (${pct} %)`
);

for (const [nombre, tot] of Object.entries(porArea)) {
    console.log(
        `  ${nombre}: ${tot.lista}/${tot.total} (borrador ${tot.borrador}, prevista ${tot.prevista})`
    );
}

const incompletas = Object.entries(porArea).flatMap(([area, tot]) =>
    Object.entries(tot.competencias)
        .filter(([, c]) => c.lista < c.total)
        .map(([comp, c]) => `${comp}: ${c.lista}/${c.total}`)
);
if (incompletas.length) {
    console.log(`Competencias incompletas (${incompletas.length}):`);
    for (const linea of incompletas) console.log(`  - ${linea}`);
}

if (problemas.length) {
    console.error(`\nProblemas (${problemas.length}):`);
    for (const p of problemas) console.error(`  - ${p}`);
    process.exit(1);
}

if (requireAll && totales.lista !== totalActividades) {
    console.error(
        `\nFaltan ${totalActividades - totales.lista} actividades para cobertura total.`
    );
    process.exit(1);
}

console.log("\nIntegridad de archivos: OK");
