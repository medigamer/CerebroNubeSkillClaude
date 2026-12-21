// Lo puro del A-roll UGC: cómo se escriben los prompts (retrato forense), cómo se juzga un
// clip (cobertura del diálogo) y cómo se arma el brief borrador de la plantilla 2.
import { alinear } from "./alinear.mjs";

const REGLAS_FRAME = "Fotografía realista estilo UGC vertical 9:16, sin texto, sin subtítulos, sin marca de agua, sin logotipos.";

// El retrato forense va palabra por palabra IDÉNTICO en cada frame: es lo que sostiene la
// consistencia de personaje sin imagen de referencia. Solo cambia el párrafo final (acción).
export function promptFrame({ personaje, escenario, encuadre, accion }) {
  return `${REGLAS_FRAME}\nPersonaje (exactamente igual en todas las tomas): ${personaje}.\nEscenario (exactamente igual en todas las tomas): ${escenario}.\nEncuadre: ${encuadre}.\nEn este cuadro: ${accion}.`;
}

// El `dice: "..."` con dos puntos y comillas es el disparador del lip-sync. La regla estricta
// baja la deriva del modelo (agrega muletillas, cambia registro, se calla antes del final).
export function promptVideo({ escena, personaje }) {
  return `${personaje}. ${escena.accion || "Mira a cámara"}. La persona mira a cámara y dice: "${escena.dialogo}". ` +
    `Dice exactamente esa frase, sin agregar, quitar ni repetir palabras y sin cambiar de registro; ` +
    `dice la frase completa y nunca se queda en silencio antes de terminarla; si le sobran segundos los llena con respiración y gesto natural. ` +
    `${escena.final ? "Termina así: " + escena.final + ". " : ""}Sin texto en pantalla.`;
}

export function qcCobertura(wordsWhisper, dialogo) {
  const r = alinear(wordsWhisper, dialogo);
  return { cobertura: r.cobertura, sinCaption: r.sinCaption, descartadas: r.descartadas, ok: r.cobertura >= 0.8 };
}

const primeraPalabraLarga = (s) => (String(s).split(/\s+/).find((w) => w.replace(/[^\p{L}\p{N}]/gu, "").length >= 5) || String(s).split(/\s+/)[0]);

export function briefBorradorT2(guion, { clipsDir }) {
  return {
    title: guion.title || guion.slug,
    slug: guion.slug,
    clips: clipsDir,
    idioma: guion.idioma,
    velocidad: 1.18,
    escenas: guion.escenas.map((e) => ({ clip: `escena${e.n}.mp4`, dialogo: e.dialogo })),
    // Un inserto por escena. Si hay menos B-roll que escenas, se rotan los que existen
    // (repetir un clip es normal en la plantilla 2); sin B-roll, sin insertos.
    insertos: !guion.broll?.length ? [] : guion.escenas.map((e, i) => ({
      broll: `broll${guion.broll[i % guion.broll.length].n}.mp4`, sobre: primeraPalabraLarga(e.dialogo), escena: e.n, dur: 3.0 })),
    musica: { id: guion.musica || "REEMPLAZAR" },
  };
}
