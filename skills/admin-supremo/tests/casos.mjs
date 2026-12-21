// Casos reales de las sesiones dictadas por Franco, como tests de la calculadora.
//   node tests/casos.mjs
import { veredictos } from "../scripts/veredicto.mjs";

let fallos = 0;
const ok = (nombre, cond, detalle) => { if (!cond) { fallos++; console.log(`  ✗ ${nombre}  ${detalle || ""}`); } else console.log(`  ✓ ${nombre}`); };
const estado = (res, n) => res.conjuntos.find((c) => c.conjunto === n)?.estado;

// --- Caso 1: el ejemplo de la línea base (Francia, día 1, IC roto por AD1) ---
{
  const r = veredictos({
    config: { precio: 17, mercado: "francia", tracker: false, pasarela_externa: true },
    campana: { nombre: "CURSO FRA G7", tipo: "abo", dias: 1, conjuntos: [
      { nombre: "AD1 G7", gasto: 2.10, impresiones: 98, clics: 7, cpm: 21.4, ctr: 7.14, cpc: 0.30, lpv: 5, ic: 0, compras: 1, valor: 18.5 },
      { nombre: "AD2 G7", gasto: 3.50, impresiones: 103, clics: 3, cpm: 34, ctr: 2.9, cpc: 1.17, lpv: 4, ic: 1, compras: 0 },
      { nombre: "AD3 G7", gasto: 2.40, impresiones: 83, clics: 1, cpm: 29, ctr: 1.2, cpc: 2.4, lpv: 1, ic: 0, compras: 0 },
      { nombre: "AD4 G7", gasto: 3.03, impresiones: 233, clics: 4, cpm: 13, ctr: 1.72, cpc: 0.76, lpv: 4, ic: 0, compras: 0 },
      { nombre: "AD5 G7", gasto: 1.73, impresiones: 115, clics: 0, cpm: 15, ctr: 0, cpc: null, lpv: 0, ic: 0, compras: 0 },
      { nombre: "AD6 G7", gasto: 1.40, impresiones: 78, clics: 4, cpm: 18, ctr: 5.13, cpc: 0.35, lpv: 2, ic: 0, compras: 0 },
    ] } });
  console.log("Caso 1 — línea base FRA día 1");
  ok("IC roto detectado (AD1 vendió sin IC)", r.ic_roto === true);
  ok("AD1 mantener (venta)", estado(r, "AD1 G7") === "MANTENER", estado(r, "AD1 G7"));
  ok("AD2 off (CPM 34 + CPC 1,17; 1 IC no salva)", estado(r, "AD2 G7") === "OFF", estado(r, "AD2 G7"));
  ok("AD3 off (CTR 1,2 + CPC 2,40)", estado(r, "AD3 G7") === "OFF", estado(r, "AD3 G7"));
  ok("AD4 off (dos flojas: CTR 1,72 + CPC 0,76)", estado(r, "AD4 G7") === "OFF", estado(r, "AD4 G7"));
  ok("AD5 off antes del piso (CTR 0 % con 115 impr)", estado(r, "AD5 G7") === "OFF", estado(r, "AD5 G7"));
  ok("AD6 esperar (no llegó al piso)", estado(r, "AD6 G7") === "ESPERAR", estado(r, "AD6 G7"));
  ok("orden por gasto", r.conjuntos[0].conjunto === "AD2 G7" && r.conjuntos[1].conjunto === "AD4 G7");
}

// --- Caso 2: Sesión 8 — el IC como desempate (Europa, IC sano) ---
{
  const r = veredictos({
    config: { precio: 15, mercado: "europa" },
    campana: { nombre: "PEPTIDI ITA G6", tipo: "abo", dias: 1, conjuntos: [
      { nombre: "AD8 G6", gasto: 2.00, impresiones: 105, clics: 7, cpm: 19, ctr: 6.77, cpc: 0.28, lpv: 4, ic: 0, compras: 0 },
      { nombre: "AD7 G6", gasto: 2.53, impresiones: 120, clics: 5, cpm: 21, ctr: 4.27, cpc: 0.51, lpv: 5, ic: 0, compras: 0 },
      { nombre: "AD1 G6", gasto: 2.34, impresiones: 100, clics: 4, cpm: 23, ctr: 4.0, cpc: 0.58, lpv: 3, ic: 1, compras: 0 },
      { nombre: "AD3 G6", gasto: 2.06, impresiones: 108, clics: 2, cpm: 19, ctr: 1.87, cpc: 1.00, lpv: 1, ic: 0, compras: 0 },
    ] } });
  console.log("Caso 2 — PEPTIDI ITA G6 (IC como desempate)");
  ok("AD8 tramo (todo sano, 0 IC pero sin fallas)", estado(r, "AD8 G6") === "TRAMO", estado(r, "AD8 G6"));
  ok("AD7 off (CPM 21 flojo + 0 IC)", estado(r, "AD7 G6") === "OFF", estado(r, "AD7 G6"));
  ok("AD1 tramo (una floja + 1 IC)", estado(r, "AD1 G6") === "TRAMO", estado(r, "AD1 G6"));
  ok("AD3 off (CPC 1,00 roto)", estado(r, "AD3 G6") === "OFF", estado(r, "AD3 G6"));
}

// --- Caso 3: una floja compra tramo, dos apagan (mismo CPC 0,71) ---
{
  const r = veredictos({
    config: { precio: 15, mercado: "europa" },
    campana: { nombre: "X", tipo: "abo", dias: 1, conjuntos: [
      { nombre: "CHECO AD1 G7", gasto: 2.13, impresiones: 160, clics: 3, cpm: 13.31, ctr: 2.08, cpc: 0.71, lpv: 2, ic: 0, compras: 0 },
      { nombre: "FRA AD5 G7",   gasto: 3.10, impresiones: 110, clics: 4, cpm: 28, ctr: 3.97, cpc: 0.71, lpv: 5, ic: 0, compras: 0 },
    ] } });
  console.log("Caso 3 — CPC 0,71 gemelos");
  ok("CHECO AD1 G7 tramo (solo CPC flojo) — Franco: hasta $4", estado(r, "CHECO AD1 G7") === "TRAMO", estado(r, "CHECO AD1 G7"));
  ok("FRA AD5 G7 off (CPC flojo + CPM 28 flojo)", estado(r, "FRA AD5 G7") === "OFF", estado(r, "FRA AD5 G7"));
}

// --- Caso 4: ventanas — 3d detecta, 7d ejecuta; ayer+hoy en campaña de 2 días ---
{
  const r = veredictos({
    config: { precio: 15, mercado: "europa" },
    campana: { nombre: "ventanas", tipo: "abo", dias: 7, conjuntos: [
      { nombre: "G3 (3d 0,87 / 7d 1,50)", gasto: 30, compras: 2, valor: 45, roas_amplio: 1.5 },
      { nombre: "G1 (3d 1,0 / 7d 2,3)",   gasto: 30, compras: 4, valor: 69, roas_amplio: 2.3 },
      { nombre: "raya (2,1)",              gasto: 30, compras: 4, valor: 63, roas_amplio: 2.1 },
    ] } });
  console.log("Caso 4 — ventanas");
  ok("7d 1,50 → off", estado(r, "G3 (3d 0,87 / 7d 1,50)") === "OFF");
  ok("7d 2,3 → mantener", estado(r, "G1 (3d 1,0 / 7d 2,3)") === "MANTENER");
  ok("2,1 → observación con sentencia", estado(r, "raya (2,1)") === "EN OBSERVACIÓN");
}
{
  const r = veredictos({
    config: { precio: 15, mercado: "europa" },
    campana: { nombre: "C4P ITA G6", tipo: "abo", dias: 2, conjuntos: [
      { nombre: "AD1 G6", gasto: 8, compras: 1, valor: 15, roas_amplio: 1.9, dias: [ { fecha: "d1", gasto: 4, compras: 0, valor: 0 }, { fecha: "d2", gasto: 4, compras: 0, valor: 0 } ] },
      { nombre: "AD3 G6", gasto: 8, compras: 2, valor: 39, roas_amplio: 4.89, dias: [ { fecha: "d1", gasto: 4, compras: 1, valor: 19.5 }, { fecha: "d2", gasto: 4, compras: 1, valor: 19.5 } ] },
    ] } });
  console.log("Caso 5 — campaña de 2 días");
  ok("AD1 toda su vida en cero → off", estado(r, "AD1 G6") === "OFF", estado(r, "AD1 G6"));
  ok("AD3 dos días ≥ 2 → candidato", estado(r, "AD3 G6") === "CANDIDATO A ESCALAR", estado(r, "AD3 G6"));
}

// --- Caso 6: permiso renovable y techo del 50 % ---
{
  const r = veredictos({
    config: { precio: 17, mercado: "francia" },
    campana: { nombre: "C4P FRA G3", tipo: "cbo", dias: 1, conjuntos: [
      { nombre: "AD9 G3", gasto: 5.22, impresiones: 200, clics: 9, cpm: 24, ctr: 4.44, cpc: 0.58, lpv: 10, ic: 0, compras: 0, permiso_previo: 6 },
      { nombre: "AD2 G3", gasto: 3.00, impresiones: 120, clics: 3, cpm: 25, ctr: 2.5, cpc: 1.0, lpv: 3, ic: 0, compras: 1, valor: 17 },
      { nombre: "AD7 G3", gasto: 1.10, impresiones: 50, clics: 2, cpm: 22, ctr: 4, cpc: 0.55, lpv: 1, ic: 0, compras: 0 },
      { nombre: "AD8 G3", gasto: 9.00, impresiones: 400, clics: 15, cpm: 22, ctr: 3.75, cpc: 0.60, lpv: 6, ic: 0, compras: 0 },
    ] } });
  console.log("Caso 6 — CBO, permiso, techo");
  ok("AD9 respeta el permiso a $6 (5,22 < 6)", estado(r, "AD9 G3") === "TRAMO" && r.conjuntos.find((c) => c.conjunto === "AD9 G3").techo === 6, JSON.stringify(r.conjuntos.find((c) => c.conjunto === "AD9 G3")));
  ok("AD2 mantener (vendió)", estado(r, "AD2 G3") === "MANTENER");
  ok("AD7 CBO debajo del piso → esperar", estado(r, "AD7 G3") === "ESPERAR");
  ok("AD8 en $9 sin venta > 50 % de 17 → off", estado(r, "AD8 G3") === "OFF", estado(r, "AD8 G3"));
  ok("IC roto (AD2 vendió sin IC)", r.ic_roto === true);
}

console.log(fallos ? `\n${fallos} caso(s) fallan` : "\nTodos los casos pasan");
process.exit(fallos ? 1 : 0);
