// Lógica pura del montador de las plantillas 3 y 4 (voz en off + clips generados).
// Sin red, sin disco, sin ffmpeg: todo lo delicado vive acá para poder testearlo.

// Defaults de montaje por estilo. Medidos sobre anuncios reales de cada estilo:
//  - claymation: 1,15x le da el ritmo nervioso que el stop-motion generado no tiene solo; más de
//    ~1,25x se pierde la cadencia. Música al 10 %.
//  - zack: 1,12x, porque las tomas de mecanismo son planos lentos a propósito y acelerar de más les
//    come la respiración. La pista fija del estilo está masterizada fuerte (−11,6 LUFS): 0.141 son
//    los −17 dB que la dejan como colchón debajo de la voz.
export const ESTILOS = {
  claymation: { speed: 1.15, gap: 0.20, volMusica: 0.10, musicaFija: null },
  zack:       { speed: 1.12, gap: 0.18, volMusica: 0.141, musicaFija: "public/musica/zack-d-films.mp3" },
};
export const DEFAULTS = {
  volWhoosh: 0.40, volPop: 0.30, sfxCorte: "whoosh", sfxPlano: "pop",
  ancho: 1080, alto: 1920, fps: 30, cola: 0.6, maxPlano: 3.0, inicioClip: 0.3,
};

export function configDeEstilo(estilo) {
  const e = ESTILOS[estilo];
  if (!e) throw new Error(`estilo desconocido "${estilo}": usa ${Object.keys(ESTILOS).join(" | ")}`);
  return { ...DEFAULTS, ...e };
}

const norm = (t) => String(t).toLowerCase().normalize("NFD")
  .replace(/[̀-ͯ]/g, "").replace(/[^\p{L}\p{N}]/gu, "");

// Whisper devuelve «17» donde el guion dice «diecisiete» y las dos no casan: el alineador descarta
// esas palabras EN SILENCIO y la cobertura no aborta. En un anuncio real eso dejó mudos el precio y
// la garantía, justo lo que el espectador tiene que leer. Acá ninguna palabra del guion se queda
// sin caption: a las que no casaron se les interpola el tiempo entre sus vecinas.
export function rellenarHuecos(tokens, casadas) {
  const slots = new Array(tokens.length).fill(null);
  let p = 0;
  for (let i = 0; i < tokens.length && p < casadas.length; i++) {
    if (norm(tokens[i]) === norm(casadas[p].texto)) { slots[i] = { ...casadas[p] }; p++; }
  }
  for (let i = 0; i < slots.length; i++) {
    if (slots[i]) continue;
    let j = i; while (j < slots.length && !slots[j]) j++;
    const antes = i > 0 ? slots[i - 1] : null;
    const desp = j < slots.length ? slots[j] : null;
    const desde = antes ? antes.end : (desp ? Math.max(0, desp.start - 0.35 * (j - i)) : 0);
    const hasta = desp ? desp.start : (antes ? antes.end + 0.35 * (j - i) : 0.35);
    const paso = (hasta - desde) / (j - i);
    for (let k = i; k < j; k++) {
      slots[k] = { texto: tokens[k], start: desde + paso * (k - i), end: desde + paso * (k - i + 1) };
    }
    i = j - 1;
  }
  return slots.filter(Boolean);
}

// Los planos de un beat se ajustan a la duración REAL de su línea de voz. Es lo que evita el pozo de
// calcular el montaje a mano: «palabras ÷ 2,4» es una estimación para escribir el guion, y la voz
// real casi nunca coincide (en un anuncio la fórmula daba 47,6 s y la locución 42,3 s).
//
//   planos: [["t01", 2.2], ["b01"]]  → los que traen segundos se respetan en proporción; los que no,
//   se reparten lo que queda. Si ninguno trae segundos, se reparte parejo. Ningún plano supera
//   maxPlano: si hace falta, se cicla la lista de ids hasta que entren.
export function ajustarPlanos(planos, duracion, { maxPlano = DEFAULTS.maxPlano } = {}) {
  if (!Array.isArray(planos) || !planos.length) throw new Error("un beat necesita al menos un plano");
  const ids = planos.map((p) => (Array.isArray(p) ? p[0] : p));
  const fijos = planos.map((p) => (Array.isArray(p) && Number.isFinite(p[1]) ? Number(p[1]) : null));
  const sumaFijos = fijos.reduce((s, d) => s + (d ?? 0), 0);
  const libres = fijos.filter((d) => d === null).length;
  let out;
  if (libres === 0) {
    // todos explícitos: se escalan para que cierren exacto con la voz
    const k = duracion / sumaFijos;
    out = ids.map((id, i) => [id, fijos[i] * k]);
  } else {
    const resto = duracion - sumaFijos;
    if (resto <= 0.15) throw new Error(`los planos fijos (${sumaFijos.toFixed(2)} s) no dejan lugar a los libres en un beat de ${duracion.toFixed(2)} s`);
    out = ids.map((id, i) => [id, fijos[i] ?? resto / libres]);
  }
  // un plano largo se parte ciclando los ids del beat (toma, b-roll, toma…)
  const largo = out.some(([, d]) => d > maxPlano + 0.01);
  if (largo && out.length === 1) {
    const n = Math.ceil(duracion / maxPlano);
    return Array.from({ length: n }, () => [ids[0], duracion / n]);
  }
  if (largo) {
    const n = Math.max(out.length, Math.ceil(duracion / maxPlano));
    return Array.from({ length: n }, (_, i) => [ids[i % ids.length], duracion / n]);
  }
  return out;
}

// Duración de cada beat: la voz real + el silencio de respiro; el último lleva la cola del CTA.
export function duracionesDeBeats(duracionesVoz, { gap, cola }) {
  return duracionesVoz.map((d, i) => d + (i < duracionesVoz.length - 1 ? gap : cola));
}

// Detección del letterbox oculto. Si la imagen de origen no era 9:16 exacto, Veo devuelve 720×1280
// con el área activa en 720×1080 y 100 px de barra negra arriba y abajo — y ffprobe informa 720×1280
// igual. cropdetect da falsos negativos. Lo que funciona es medir el escalón de brillo a la altura
// donde termina la barra: se recibe un cuadro en gris escalado a `ancho`×`alto` y se compara la
// franja de arriba de la línea contra la de abajo.
export function detectarLetterbox(gris, ancho, alto, { bandaRel = 100 / 1280 } = {}) {
  const fila = (y) => { let s = 0; for (let x = 0; x < ancho; x++) s += gris[y * ancho + x]; return s / ancho; };
  const media = (y0, y1) => { let s = 0, n = 0; for (let y = Math.max(0, y0); y < Math.min(alto, y1); y++) { s += fila(y); n++; } return n ? s / n : 0; };
  const b = Math.round(alto * bandaRel);
  const franja = Math.max(2, Math.round(b * 0.4));
  const arribaBanda = media(b - franja, b), arribaAdentro = media(b, b + franja);
  const abajoBanda = media(alto - b, alto - b + franja), abajoAdentro = media(alto - b - franja, alto - b);
  const escalon = (banda, adentro) => banda < 40 && adentro - banda > 25;
  const hay = escalon(arribaBanda, arribaAdentro) && escalon(abajoBanda, abajoAdentro);
  return { hay, arriba: [Math.round(arribaBanda), Math.round(arribaAdentro)], abajo: [Math.round(abajoBanda), Math.round(abajoAdentro)] };
}

// Coletillas fijas por estilo. Son lo que evita que Veo devuelva CGI liso en vez de stop-motion, o
// 3D de videojuego en vez del look Pixar. Van tal cual, sin parafrasear.
export const COLETILLAS = {
  claymation: {
    imagen: "handmade stop-motion claymation miniature set, tactile plasticine material with refined controlled sculpting marks, matte surface finish, high-budget studio diorama craftsmanship, every object sculpted in matte plasticine including objects that would normally be glass or metal, soft diffused studio lighting, macro lens feel, shallow depth of field, not CGI, no text, no captions, no letters, no watermark, no user interface. Vertical 9:16 portrait format, a tall vertical composition framed for a mobile phone screen, taller than it is wide.",
    video: "Stop-motion claymation animation. Ensure handmade stop-motion clay animation throughout the video. Non CGI. Non cinematic. Animation must start at the first frame. Non-disney. Non cartoon. Keep character facial consistency. No character redesign. No facial feature changes. No text, no captions, no subtitles, no watermark, no user interface elements anywhere in the frame.",
    videoFrame: "Stop-motion claymation animation transitioning from the first frame to the last frame. Ensure handmade stop-motion clay animation throughout the video. Non CGI. Non cinematic. Animation must start at the first frame. Non-disney. Non cartoon. Keep character facial consistency. No character redesign. No text, no captions, no watermark, no user interface elements.",
  },
  zack: {
    imagen: "stylized 3D animation render in the Pixar-Disney tradition, clearly not a photograph, warm cinematic lighting, expressive detail, shallow depth of field, subsurface scattering, vibrant warm color palette, octane render, ultra-detailed, no added captions, subtitles, watermarks or overlaid graphics, no interface elements. Vertical 9:16 portrait format, a tall vertical composition framed for a mobile phone screen, taller than it is wide.",
    imagenMecanismo: "Semi-3D soft plastic-like animation style, smooth matte-to-satin material, rounded simplified geometry, no micro-detail, no pores, no realism noise, stylized realism only, never photorealistic, the subject resting naturally in the space with a soft contact shadow, background evenly and brightly lit edge to edge with uniform saturation and no falloff toward the corners, flat clinical even lighting, no added text, captions, watermark or interface elements. Vertical 9:16 portrait format, a tall vertical composition framed for a mobile phone screen, taller than it is wide.",
    video: "Pixar-Disney style 3D animation. Warm cinematic lighting, expressive character animation, shallow depth of field. Animation must start at the first frame. No text, no captions, no subtitles, no watermark, no user interface elements anywhere in the frame.",
    videoFrame: "Semi-3D soft plastic-like animation, smooth matte-to-satin material, flat clinical even lighting, camera locked off. Only the physical state of the subject changes between the first and last frame — same angle, same framing, same background, same palette. No text, no captions, no watermark, no user interface elements.",
  },
};

export function promptImagen(toma, estilo) {
  const c = COLETILLAS[estilo];
  const base = toma.mecanismo && c.imagenMecanismo ? c.imagenMecanismo : c.imagen;
  return `${String(toma.imagen).trim().replace(/\s*--ar\s+\S+/g, "").replace(/\s*--v\s+\S+/g, "")}. ${base}`;
}
export function promptVideo(toma, estilo) {
  const c = COLETILLAS[estilo];
  const mov = String(toma.video || "slow gentle camera push-in, one subtle motion").trim().replace(/\s*--ar\s+\S+/g, "");
  return `${mov}. ${toma.fin ? c.videoFrame : c.video}`;
}

// Borrador del plan de montaje a partir del guion: un beat por línea, con la toma y el b-roll que
// la línea declara; las duraciones se resuelven en el montaje contra la voz real.
export function planBorrador(guion, { clips, voz }) {
  const beats = guion.lineas.map((l, i) => {
    const planos = [];
    if (l.toma) planos.push([l.toma]);
    if (l.broll) planos.push([l.broll]);
    if (!planos.length) throw new Error(`la línea ${i + 1} no declara "toma" ni "broll"`);
    return { linea: l.texto, voz: `l${String(i + 1).padStart(2, "0")}.mp3`, planos };
  });
  const plan = {
    title: guion.title || guion.slug, slug: `${guion.slug}-ad1`, estilo: guion.estilo,
    clips, voz, idioma: guion.idioma, beats,
  };
  if (guion.musica) plan.musica = guion.musica;
  return plan;
}
