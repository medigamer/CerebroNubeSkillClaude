// Ayudas para el canvas del funnel post-compra de Impultienda (pegar en la consola del navegador o en una herramienta de ejecutar JavaScript,
// en la página .../marketing/post-compra/<funnel_id>?tab=upsells). Una acción por llamada; sleeps cortos.
// 1) Definir helpers (una vez por carga de página):
window.__grp = () => {                       // agrupa los <select> libres por nodo ("DownSell 2", "UpSell 3"...)
  const all = [...document.querySelectorAll('main select')].slice(1);   // el 1.º es el filtro de estadísticas
  const m = {};
  all.forEach(s => {
    let n = s.parentElement, ctx = '';
    for (let k = 0; k < 8 && n; k++) {
      let p = n.previousElementSibling;
      while (p && !/aceptado|rechazado/.test(p.innerText || '')) p = p.previousElementSibling;
      if (p) { ctx = (p.innerText || '').split('\n')[0].replace(' aceptado', ''); break; }
      n = n.parentElement;
    }
    (m[ctx] = m[ctx] || []).push(s);
  });
  return m;   // cada rama libre = 2 selects: [Conectar…, Copiar…]; orden: aceptado primero, rechazado después
};
window.__pick = (s, text, idPrefix) => {     // elige una opción por texto exacto o por prefijo del id (value)
  const o = [...s.options].find(o => idPrefix ? o.value.startsWith(idPrefix) : o.text.trim() === text);
  if (!o) return 'NO OPTION ' + (text || idPrefix) + ' en ' + [...s.options].map(o => o.text).join('|');
  Object.getOwnPropertyDescriptor(HTMLSelectElement.prototype, 'value').set.call(s, o.value);
  s.dispatchEvent(new Event('change', { bubbles: true }));
  return 'ok ' + (text || idPrefix);
};
// 2) Ejemplos (cada uno en SU llamada; tras un «Copiar» el panel navega a /offer/<id>: volver a la URL del funnel):
//   Copiar un downsell en su propia rama «rechazado» (4.º select del grupo = «Copiar…» de la rama rechazada):
//     const g = window.__grp()['DownSell 1']; window.__pick(g[3], 'DownSell 1');
//   Conectar ramas al upsell siguiente (siempre g[0] = «Conectar…» de la 1.ª rama libre; se recalcula tras cada cambio):
//     const sleep = ms => new Promise(r => setTimeout(r, ms));
//     for (const [nodo, destino] of [['DownSell 1','UpSell 2'],['DownSell 4','UpSell 2'],['DownSell 4','UpSell 2']]) {
//       const g = window.__grp()[nodo]; if (!g) continue; window.__pick(g[0], destino); await sleep(1500); }
//   Con nombres duplicados usar el prefijo del id de la oferta: window.__pick(sel, null, 'a2401f7e')
// 3) Descuento de la 2.ª oferta, DENTRO de /offer/<id> (abrir el widget «Descuento» con clics y luego):
window.__setDiscount = async (pct) => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const find = () => [...document.querySelectorAll('*')].find(e => e.children.length === 0 && e.textContent.trim() === 'Descuento');
  for (let i = 0; i < 4 && !/Descuento autom/.test(document.body.innerText); i++) {
    const el = find(); if (el) (el.closest('[class*=cursor],button,div') || el).click(); await sleep(700);
  }
  const inp = [...document.querySelectorAll('input')].find(i => /^\d+(\.\d+)?$/.test(i.value) && i.value !== '0' && /Descuento autom/.test((i.closest('div')?.parentElement?.innerText) || ''));
  if (!inp) return 'sin input';
  const antes = inp.value;
  Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(inp, String(pct));
  inp.dispatchEvent(new Event('input', { bubbles: true })); inp.dispatchEvent(new Event('change', { bubbles: true }));
  await sleep(600);
  const g = [...document.querySelectorAll('button')].find(b => b.textContent.trim() === 'Guardar'); if (g) g.click();
  await sleep(1500);
  return antes + ' -> ' + inp.value + ' | guardar:' + (g ? (g.disabled ? 'disabled(ok)' : 'enabled') : 'sin boton');
};
// Verificar SIEMPRE con impultienda_ver_postcompra (el panel guarda intermitente).
