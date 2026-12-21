#!/usr/bin/env node
// veredicto.mjs — la aritmética del método, determinística.
// Entrada: un JSON (archivo o stdin) con la config del alumno y UNA campaña con sus conjuntos.
// Salida: un veredicto por conjunto + veredicto de campaña, en JSON (--json) o tabla.
//
//   node scripts/veredicto.mjs input.json
//   cat input.json | node scripts/veredicto.mjs --json
//
// Esquema de entrada (ver plantillas/entrada.example.json):
// {
//   "config": { "precio": 17, "mercado": "europa|latam|francia|anglo", "tracker": false, "pasarela_externa": true },
//   "campana": {
//     "nombre": "...", "tipo": "abo|cbo|pocket|costcap", "dias": 1,
//     "conjuntos": [ {
//        "nombre": "AD1 G7", "estado": "ACTIVE|PAUSED",
//        "gasto": 2.10, "impresiones": 98, "clics": 7, "cpm": 21.4, "ctr": 7.14, "cpc": 0.30,
//        "lpv": 5, "ic": 0, "compras": 1, "valor": 18.5,
//        "roas_amplio": 8.8,                // ROAS en la ventana más amplia que exista (opcional si hay dias)
//        "permiso_previo": 4,               // techo ya concedido en una corrida anterior (opcional)
//        "dias": [ {"fecha":"2026-09-04","gasto":3.2,"compras":1,"valor":17}, ... ]   // día por día (opcional)
//     } ]
//   }
// }

import { readFileSync } from "node:fs";

// ---------- bandas ----------
const BANDAS = {
  latam:   { piso: 2.0,  cpm: { bueno: 4,  flojo: 10, roto: 15, catastrofico: 15 } },
  europa:  { piso: 2.0,  cpm: { bueno: 20, flojo: 30, roto: 30, catastrofico: 40 } },
  anglo:   { piso: 2.0,  cpm: { bueno: 20, flojo: 30, roto: 30, catastrofico: 40 } },
  francia: { piso: 2.0,  cpm: { bueno: 25, flojo: 30, roto: 30, catastrofico: 65 } },
};
const CTR = { bueno: 1.8, roto: 1.0 };
const CPC = { bueno: 0.55, roto: 0.90 };
const ROAS_CORTE = 2.0, ROAS_RAYA = 2.2, ROAS_OSCILADOR = 2.5;

const num = (v) => {
  if (v === null || v === undefined || v === "") return 0;
  if (typeof v === "number") return v;
  const s = String(v).replace(/[^0-9,.\-]/g, "").replace(/\.(?=\d{3}(\D|$))/g, "").replace(",", ".");
  const n = parseFloat(s);
  return Number.isFinite(n) ? n : 0;
};

function clasificar(c, b) {
  const fallas = [];   // {metrica, nivel: 'flojo'|'roto'|'catastrofico'}
  const impr = num(c.impresiones), clics = num(c.clics);
  const ctr = c.ctr !== undefined ? num(c.ctr) : (impr ? (clics / impr) * 100 : 0);
  const cpm = num(c.cpm), cpc = clics ? (c.cpc !== undefined ? num(c.cpc) : num(c.gasto) / clics) : null;

  if (cpm >= b.cpm.catastrofico) fallas.push({ metrica: "CPM", nivel: "catastrofico", valor: cpm });
  else if (cpm >= b.cpm.roto) fallas.push({ metrica: "CPM", nivel: "roto", valor: cpm });
  else if (cpm >= b.cpm.bueno) fallas.push({ metrica: "CPM", nivel: "flojo", valor: cpm });

  if (clics === 0 && impr >= 80) fallas.push({ metrica: "CTR", nivel: "catastrofico", valor: 0 });
  else if (ctr < CTR.roto && impr >= 100) fallas.push({ metrica: "CTR", nivel: "catastrofico", valor: ctr });
  else if (ctr < CTR.roto) fallas.push({ metrica: "CTR", nivel: "roto", valor: ctr });
  else if (ctr < CTR.bueno) fallas.push({ metrica: "CTR", nivel: "flojo", valor: ctr });

  if (cpc !== null) {
    if (cpc >= CPC.roto) fallas.push({ metrica: "CPC", nivel: "roto", valor: cpc });
    else if (cpc >= CPC.bueno) fallas.push({ metrica: "CPC", nivel: "flojo", valor: cpc });
  }
  return { fallas, ctr, cpm, cpc, impr, clics };
}

const fmt = (n, d = 2) => (n === null || n === undefined ? "—" : Number(n).toFixed(d));

function veredictoConjunto(c, ctx) {
  const { b, precio, icRoto, tipo, dias } = ctx;
  const gasto = num(c.gasto), compras = num(c.compras), valor = num(c.valor);
  const lpv = num(c.lpv), ic = num(c.ic);
  const m = clasificar(c, b);
  const techoMax = precio ? +(precio * (tipo === "pocket" ? 0.7 : 0.5)).toFixed(2) : null;
  const R = (estado, por_que, extra = {}) => ({ conjunto: c.nombre, estado, gasto, por_que, ...extra,
    metricas: { cpm: fmt(m.cpm), ctr: fmt(m.ctr) + "%", cpc: fmt(m.cpc), lpv, ic, compras, valor } });

  // --- apagados: ¿reactivar? ---
  if ((c.estado || "").toUpperCase() === "PAUSED") {
    const r7 = c.roas_7d !== undefined ? num(c.roas_7d) : (c.roas_amplio !== undefined ? num(c.roas_amplio) : null);
    if (r7 !== null && r7 >= ROAS_CORTE) return R("REACTIVAR A PRUEBA", `apagado con ROAS ${fmt(r7)} en la ventana amplia; re-prender con sentencia de $4 sin venta`, { sentencia: 4 });
    return R("APAGADO", "sin ROAS que justifique re-prenderlo");
  }

  // --- con ventas: solo ROAS ---
  if (compras > 0) {
    const roas = c.roas_amplio !== undefined ? num(c.roas_amplio) : (gasto ? valor / gasto : 0);
    const serie = Array.isArray(c.dias) ? c.dias.map((d) => ({ ...d, roas: num(d.gasto) ? num(d.valor) / num(d.gasto) : 0, compras: num(d.compras) })) : null;
    if (serie && serie.length) {
      const ult = serie.slice(-3);
      if (ult.length >= 3 && ult.every((d) => d.compras === 0)) return R("OFF", "3 días seguidos en cero; el ROAS acumulado es arrastre");
      if (dias && dias <= 2 && serie.every((d) => d.compras === 0)) return R("OFF", "toda su vida en cero");
      const dosDias = serie.length >= 2 && serie.slice(-2).every((d) => d.roas >= ROAS_CORTE);
      const signos = serie.map((d) => d.roas >= ROAS_CORTE);
      const oscila = signos.length >= 4 && signos.slice(1).filter((s, i) => s !== signos[i]).length >= 3;
      if (oscila && roas < ROAS_OSCILADOR) return R("OFF", `oscilador (días alternados) con ventana amplia ${fmt(roas)} < 2,5`);
      if (dosDias && roas >= ROAS_CORTE) {
        const cae = serie.length >= 3 && serie.slice(-3).every((d, i, a) => i === 0 || d.roas < a[i - 1].roas);
        const icDeg = lpv >= 10 && !icRoto && ic / lpv < 0.15;
        if (cae && icDeg) return R("EN OBSERVACIÓN", `pasa el filtro de dos días ≥ 2 pero la curva cae día a día y la intención se degrada (falso ganador)`);
        return R("CANDIDATO A ESCALAR", `ROAS ≥ 2 dos días seguidos (${serie.slice(-2).map((d) => fmt(d.roas)).join(" → ")}); ventana amplia ${fmt(roas)}`, { roas });
      }
    }
    if (roas < ROAS_CORTE) return R("OFF", `vendió pero la ventana amplia da ROAS ${fmt(roas)} < 2`, { roas });
    if (roas < ROAS_RAYA) return R("EN OBSERVACIÓN", `ROAS ${fmt(roas)} a la raya; un día más con sentencia: si baja de 2, off`, { roas });
    return R("MANTENER", `ROAS ${fmt(roas)} en la ventana amplia`, { roas });
  }

  // --- sin ventas ---
  const catastrofico = m.fallas.find((f) => f.nivel === "catastrofico");
  if (catastrofico) return R("OFF", `${catastrofico.metrica} catastrófico (${catastrofico.metrica === "CTR" ? fmt(catastrofico.valor) + "%" : "$" + fmt(catastrofico.valor)}): no se corrige con más gasto, se apaga aunque no llegue al piso`);

  const piso = b.piso;
  if (gasto < piso) return R("ESPERAR", `no llegó al piso de $${fmt(piso, 2)}; releer a los $${fmt(piso)}-$${fmt(piso + 0.5)}`);

  // ROAS implausible por pasarela externa sin tracker
  if (ctx.pasarelaSinTracker && m.fallas.length === 0 && lpv >= 8 && gasto >= (techoMax || 6)) {
    return R("NO DECIDIBLE", `secundarias sanas, ${lpv} visitas y cero compras registradas con pasarela externa sin tracker: el ROAS puede estar incompleto; pedir el conteo de ventas de la pasarela`);
  }

  const rotas = m.fallas.filter((f) => f.nivel === "roto");
  const flojas = m.fallas.filter((f) => f.nivel === "flojo");
  const desc = m.fallas.map((f) => `${f.metrica} ${f.metrica === "CTR" ? fmt(f.valor) + "%" : "$" + fmt(f.valor)} ${f.nivel}`).join(", ");

  if (rotas.length) return R("OFF", `${desc}; una secundaria rota no la salva ni un pago iniciado, solo la venta`);

  // intención: el IC desempata en la zona mediocre (solo si el tracking no está roto)
  let ratio = lpv ? ic / lpv : null;
  const ratioTxt = lpv ? `${ic}/${lpv} = ${fmt(ratio * 100, 0)}%` : `${ic} IC / 0 LPV`;
  const tieneIC = !icRoto && ic >= 1;
  const soloCPC = flojas.length === 1 && flojas[0].metrica === "CPC";
  if (!icRoto && lpv >= 10 && ratio < 0.15) return R("OFF", `tráfico sin intención: ${ratioTxt}`);
  if (flojas.length >= 3) return R("OFF", `tres secundarias fuera de banda (${desc})`);
  if (flojas.length >= 2 && !tieneIC) return R("OFF", `dos secundarias fuera de banda (${desc})${icRoto ? "" : " y ningún pago iniciado"}`);
  if (flojas.length === 1 && !soloCPC && !tieneIC) return R("OFF", `${desc}${icRoto ? " (IC roto, no hay desempate)" : " y ningún pago iniciado: el IC no desempata a favor"}`);

  // tramo: techo renovable, calibrado por métricas, con máximo del 50 % (70 % pocket) del precio
  let tramo = 6;                                   // todo sano
  if (soloCPC && !tieneIC) tramo = 4;              // CPC un poco alto, CTR y CPM sanos → tramo corto
  if (tieneIC && flojas.length >= 1) tramo = 5;    // 1 IC compra tramo con hasta dos flojas
  if (!icRoto && lpv >= 10 && ratio >= 0.15 && ratio < 0.25 && flojas.length === 0) tramo = 5;
  const previo = c.permiso_previo ? num(c.permiso_previo) : null;
  if (previo && gasto < previo) tramo = previo;                        // un permiso concedido no se reabre
  if (previo && gasto >= previo && flojas.length === 0) tramo = previo + 1; // llegó al techo con métricas sanas → un tramo más
  if (previo && gasto >= previo && flojas.length >= 1) return R("OFF", `llegó al techo concedido ($${fmt(previo)}) sin venta y las métricas no compran otro tramo (${desc || "sin fallas graves"})`);
  if (techoMax !== null) tramo = Math.min(tramo, techoMax);
  if (techoMax !== null && gasto >= techoMax) return R("OFF", `gastó $${fmt(gasto)} sin venta, más del ${tipo === "pocket" ? "70" : "50"} % del precio ($${fmt(techoMax)})`);
  if (gasto >= tramo) return R("OFF", `en $${fmt(gasto)} sin venta y sin métricas que compren otro tramo`);
  const razon = [icRoto ? "IC roto en la campaña, se juzga por CPM/CTR/CPC" : `intención ${ratioTxt}`, desc ? `una floja (${desc})` : "secundarias sanas"].join("; ");
  return R("TRAMO", `${razon} → dejar hasta $${fmt(tramo, 0)}`, { techo: tramo });
}

export function veredictos(input) {
  const cfg = input.config || {};
  const camp = input.campana || {};
  const mercado = (cfg.mercado || "europa").toLowerCase();
  const b = BANDAS[mercado] || BANDAS.europa;
  const precio = cfg.precio ? num(cfg.precio) : null;
  const tipo = (camp.tipo || "abo").toLowerCase();
  const conjuntos = camp.conjuntos || [];

  // sanidad: IC roto si algún conjunto vendió sin IC (evidencia a nivel campaña)
  const testigo = conjuntos.find((c) => num(c.compras) > 0 && num(c.ic) === 0 && num(c.lpv) > 0);
  const icRoto = Boolean(testigo);
  const pasarelaSinTracker = Boolean(cfg.pasarela_externa) && !cfg.tracker;
  const ctx = { b, precio, icRoto, tipo, dias: camp.dias, pasarelaSinTracker };

  const ordenados = [...conjuntos].sort((x, y) => num(y.gasto) - num(x.gasto));
  const piso = b.piso;
  const out = ordenados.map((c) => {
    if (tipo !== "abo" && (c.estado || "ACTIVE").toUpperCase() !== "PAUSED" && num(c.gasto) < piso && num(c.compras) === 0) {
      const m = clasificar(c, b);
      if (!m.fallas.find((f) => f.nivel === "catastrofico")) return { conjunto: c.nombre, estado: "ESPERAR", gasto: num(c.gasto), por_que: "CBO: no pasó el piso, ni se juzga ni se apaga" };
    }
    return veredictoConjunto(c, ctx);
  });

  const vivos = out.filter((v) => !["OFF", "APAGADO"].includes(v.estado));
  const avisos = [];
  if (icRoto) avisos.push(`Pagos iniciados ROTOS en esta campaña: ${testigo.nombre} vendió sin ningún pago iniciado. El criterio de intención se desactivó para todos los conjuntos.`);
  if (pasarelaSinTracker) avisos.push("Pasarela externa sin tracker: el ROAS de Meta puede estar incompleto. Antes de apagar por ROAS, cruzar con el conteo de ventas de la pasarela.");
  if (tipo === "pocket" && precio) avisos.push(`Pre-escala: corte propio en el 70 % del precio ($${fmt(precio * 0.7)}) sin venta.`);
  let campana = "SIGUE";
  if (!vivos.length && conjuntos.length) campana = "APAGAR CAMPAÑA (no queda ningún conjunto prendido)";
  const candidatos = out.filter((v) => v.estado === "CANDIDATO A ESCALAR").map((v) => v.conjunto);
  return { campana: camp.nombre, tipo, mercado, precio, techo_sin_venta: precio ? +(precio * (tipo === "pocket" ? 0.7 : 0.5)).toFixed(2) : null, ic_roto: icRoto, avisos, veredicto_campana: campana, candidatos, conjuntos: out };
}

// ---------- CLI ----------
if (import.meta.url === `file://${process.argv[1]}` || process.argv[1]?.endsWith("veredicto.mjs")) {
  const args = process.argv.slice(2);
  const json = args.includes("--json");
  const file = args.find((a) => !a.startsWith("--"));
  const raw = file ? readFileSync(file, "utf8") : readFileSync(0, "utf8");
  const res = veredictos(JSON.parse(raw));
  if (json) { console.log(JSON.stringify(res, null, 2)); process.exit(0); }
  console.log(`\n${res.campana}  [${res.tipo.toUpperCase()} · ${res.mercado} · precio ${res.precio ?? "?"} · techo sin venta $${res.techo_sin_venta ?? "?"}]`);
  for (const a of res.avisos) console.log(`  ⚠ ${a}`);
  console.log("");
  const w = Math.max(8, ...res.conjuntos.map((v) => v.conjunto.length));
  for (const v of res.conjuntos) {
    const mm = v.metricas ? `CPM ${v.metricas.cpm} · CTR ${v.metricas.ctr} · CPC ${v.metricas.cpc} · LPV/IC ${v.metricas.lpv}/${v.metricas.ic} · compras ${v.metricas.compras}` : "";
    console.log(`  ${v.conjunto.padEnd(w)}  $${fmt(v.gasto).padStart(6)}  ${v.estado.padEnd(21)} ${v.por_que}`);
    if (mm) console.log(`  ${"".padEnd(w)}          ${mm}`);
  }
  console.log(`\n  Campaña: ${res.veredicto_campana}`);
  if (res.candidatos.length) console.log(`  Candidatos a escalar: ${res.candidatos.join(", ")}`);
  console.log("");
}
