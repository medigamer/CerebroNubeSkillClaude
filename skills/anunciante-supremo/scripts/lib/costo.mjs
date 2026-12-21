// Precios de referencia (medidos con el campo `cost` de APIMART, 2026-09). La única medida
// válida de lo que costó algo es ese campo: por eso cada script imprime el real al final.
import { createInterface } from "node:readline";

export const PRECIOS = { aroll: 0.14, broll: 0.07, frame: 0.14, lite: 0.07, imagen: 0.0085, musica: 0.05, voz: 0.01 };
const NOMBRE = {
  aroll: "clip(s) A-roll (veo3.1-fast, 8 s)",
  broll: "clip(s) B-roll (veo3.1-lite)",
  frame: "clip(s) en modo frame (veo3.1-fast, 8 s)",
  lite: "clip(s) de una imagen (veo3.1-lite, 8 s)",
  imagen: "imagen(es) gpt-image-2",
  musica: "pista(s) Suno",
  voz: "voz + transcripción",
};

export const fmt = (n) => `$${n < 0.01 ? n.toFixed(4) : n.toFixed(2)}`;

export function estimar(items) {
  let total = 0; const lineas = [];
  for (const { tipo, n } of items) {
    if (!(tipo in PRECIOS)) throw new Error(`tipo de costo desconocido: ${tipo}`);
    const sub = PRECIOS[tipo] * n; total += sub;
    lineas.push(`  ${n} ${NOMBRE[tipo]} → ${fmt(sub)}`);
  }
  return { total, lineas };
}

export async function confirmar({ total, lineas, si = false, entrada = process.stdin }) {
  for (const l of lineas) console.log(l);
  console.log(`  Total estimado: ${fmt(total)} (se cobra de tu cuenta de APIMART)`);
  if (si || process.env.ANUNCIANTE_SI === "1") return true;
  if (!entrada.isTTY) { console.log("  ⏹ sin terminal interactiva: pasa --si (o ANUNCIANTE_SI=1) para confirmar el gasto"); return false; }
  const rl = createInterface({ input: entrada, output: process.stdout });
  const resp = await new Promise((r) => rl.question("  ¿Continuar? [s/N] ", r));
  rl.close();
  return /^(s|si|sí|y|yes)$/i.test(String(resp).trim());
}

export class Contador {
  #t = 0;
  sumar(c) { this.#t += Number(c) || 0; }
  get total() { return this.#t; }
  resumen(estimado) { return `Facturado real: ${fmt(this.#t)} (estimado ${fmt(estimado)})`; }
}
