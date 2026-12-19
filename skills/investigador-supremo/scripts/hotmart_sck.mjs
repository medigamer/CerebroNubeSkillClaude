// hotmart_sck.mjs — baja las ventas de Hotmart (APPROVED + COMPLETE) de los últimos DIAS días con su sck y el neto en USD.
// Uso:  node --env-file=<ruta al .env con HOTMART_CLIENT_ID, HOTMART_CLIENT_SECRET, HOTMART_BASIC> hotmart_sck.mjs --dir <carpeta de la corrida> [--dias 31]
// Escribe <dir>/ventas/hotmart/ventas.json: {desde, hasta, ventas:[{tx, product_id, product_name, fecha_ms, status, precio, moneda, sck, neto, neto_prod, neto_coprod, order_bump}]}
// Las credenciales van en el .env del usuario; este script no las imprime ni las escribe en ningún lado.
import { writeFileSync, mkdirSync, renameSync } from 'node:fs';
import { join } from 'node:path';

const args = Object.fromEntries(process.argv.slice(2).map((a, i, arr) => a.startsWith('--') ? [a.slice(2), arr[i + 1]] : []).filter(x => x.length));
if (!args.dir) { console.error('falta --dir'); process.exit(2); }
const DIAS = Number(args.dias || 31);
const OFFSET_H = Number(process.env.UTC_OFFSET || args.offset || -4);
for (const k of ['HOTMART_CLIENT_ID', 'HOTMART_CLIENT_SECRET', 'HOTMART_BASIC']) if (!process.env[k]) { console.error(`falta ${k} en el .env`); process.exit(2); }

const AUTH = 'https://api-sec-vlc.hotmart.com/security/oauth/token';
const HIST = 'https://developers.hotmart.com/payments/api/v1/sales/history';
const COMM = 'https://developers.hotmart.com/payments/api/v1/sales/commissions';

async function fetchJson(url, opt) {
  let r = await fetch(url, opt);
  if (r.status === 429 || r.status >= 500) { await new Promise(res => setTimeout(res, 2000)); r = await fetch(url, opt); }
  if (!r.ok) throw new Error(`hotmart ${new URL(url).pathname} falló ${r.status}`);
  return r.json();
}
async function token() {
  const body = new URLSearchParams({ grant_type: 'client_credentials', client_id: process.env.HOTMART_CLIENT_ID, client_secret: process.env.HOTMART_CLIENT_SECRET });
  const j = await fetchJson(AUTH, { method: 'POST', headers: { Authorization: process.env.HOTMART_BASIC, 'Content-Type': 'application/x-www-form-urlencoded' }, body: body.toString() });
  return j.access_token;
}
async function paginar(base, tk, params) {
  const items = []; let page; let n = 0;
  for (;;) {
    const u = new URL(base); for (const [k, v] of Object.entries(params)) u.searchParams.set(k, v);
    if (page) u.searchParams.set('page_token', page);
    const j = await fetchJson(u, { headers: { Authorization: `Bearer ${tk}` } });
    items.push(...(j.items ?? [])); n++;
    const nx = j.page_info?.next_page_token;
    if (!nx || nx === page || n > 200) break;
    page = nx;
  }
  return items;
}
// ventana: desde la medianoche (en el huso del negocio) de hace DIAS-1 días hasta ahora
const end = Date.now();
const diaInicio = new Date(end - (DIAS - 1) * 86400000 + OFFSET_H * 3600000).toISOString().slice(0, 10);
const start = Date.parse(diaInicio + 'T00:00:00.000Z') - OFFSET_H * 3600000;

const tk = await token();
const hist = await paginar(HIST, tk, { start_date: start, end_date: end, max_results: 500 });
const coms = await paginar(COMM, tk, { start_date: start, end_date: end, max_results: 500 });
const neto = new Map();
for (const c of coms) {
  let p = 0, cp = 0;
  for (const x of c.commissions || []) { if (x.source === 'PRODUCER') p += Number(x.commission?.value || 0); if (x.source === 'COPRODUCER') cp += Number(x.commission?.value || 0); }
  neto.set(c.transaction, { p, cp });
}
const ventas = hist.map(it => {
  const n = neto.get(it.purchase.transaction);
  return {
    tx: it.purchase.transaction, product_id: String(it.product.id), product_name: it.product.name,
    fecha_ms: it.purchase.approved_date || it.purchase.order_date, status: it.purchase.status,
    precio: it.purchase.price?.value, moneda: it.purchase.price?.currency_code,
    sck: it.purchase?.tracking?.source_sck || '',
    neto: n ? n.p + n.cp : null, neto_prod: n ? n.p : null, neto_coprod: n ? n.cp : null,
    order_bump: it.purchase?.order_bump?.is_order_bump ?? null,
  };
});
const dir = join(args.dir, 'ventas', 'hotmart'); mkdirSync(dir, { recursive: true });
const out = join(dir, 'ventas.json');
writeFileSync(out + '.tmp', JSON.stringify({ desde: new Date(start).toISOString(), hasta: new Date(end).toISOString(), dias: DIAS, ventas }));
renameSync(out + '.tmp', out);
console.log('hotmart: ventas', ventas.length, '| sin neto', ventas.filter(v => v.neto == null).length, '| sin sck', ventas.filter(v => !v.sck).length, '→', out);
