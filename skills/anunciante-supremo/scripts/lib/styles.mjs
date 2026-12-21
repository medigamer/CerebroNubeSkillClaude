// Preset de estilo visual para las imágenes generadas con gpt-image-2.
// Ilustración editorial premium, líneas definidas, colores planos, acento = color de marca
// (leído de src/brand.json), sobre papel crema. Tono profesional/educativo, no infantil.
import { readFileSync } from "node:fs";
import { resolve } from "node:path";

function brandColors() {
  try {
    const b = JSON.parse(readFileSync(resolve("src/brand.json"), "utf8"));
    const c = b?.colores || {};
    return { acento: c.acento || "#FF5A1F", fondo: c.fondo || "#F4ECD6" };
  } catch {
    return { acento: "#FF5A1F", fondo: "#F4ECD6" };
  }
}
const { acento: ACCENT, fondo: PAPER } = brandColors();

// Tono de marca: editorial premium. El color de acento sale de src/brand.json (colores.acento),
// así que el mismo preset sirve para cualquier nicho y cualquier paleta.
const BRAND_STYLE =
  `clean modern professional editorial illustration, bold confident outlines, flat vibrant colors, ` +
  `the brand accent color ${ACCENT} as the main accent with neutral supporting tones, ` +
  `premium educational infoproduct look, authoritative and trustworthy, sophisticated not childish, ` +
  `simple clean shapes, strong readable silhouette`;

const CARTOON_SUFFIX =
  `${BRAND_STYLE}, centered composition, ` +
  `plain warm cream paper background (${PAPER}) with subtle paper texture, ` +
  `no text, no words, no letters, high quality`;

const CUTOUT_SUFFIX =
  `${BRAND_STYLE}, single isolated subject, fully transparent background, ` +
  `no scene, no floor, no shadow on ground, cut-out sticker style, PNG with alpha, ` +
  `no text, no words, high quality`;


// Preset "lineart" — Plantilla 3 "Chiave d'Oro": ícono lineal minimalista que va
// DENTRO de un círculo de color sólido (brand book §4: outline simple, sin sombreados).
// Se pide trazo NEGRO sobre BLANCO puro a propósito: el alfa se deriva después por
// luminancia (scripts/lineart-alpha.py) y se tinta en crema. Pedirlo ya en crema
// sobre transparente no funciona: el trazo fino no sobrevive al recorte.
const LINEART_SUFFIX =
  `minimalist line icon, pure black ink outline strokes on a plain solid pure white background, ` +
  `uniform medium-thick strokes, no fill, no color, no grey, no shading, no gradient, no 3d, ` +
  `flat simple outline pictogram, elegant editorial style, one centered single subject, ` +
  `generous margin around the subject, no circle, no frame, no border, no background shape, ` +
  `no text, no words, no letters, high quality`;

/** Envuelve el sujeto con el estilo elegido. preset: 'cartoon' | 'cutout' | 'lineart' | 'none' */
export function stylePrompt(subject, preset = "cartoon") {
  if (preset === "none") return subject;
  const suffix =
    preset === "lineart" ? LINEART_SUFFIX : preset === "cutout" ? CUTOUT_SUFFIX : CARTOON_SUFFIX;
  return `${subject}. ${suffix}`;
}
