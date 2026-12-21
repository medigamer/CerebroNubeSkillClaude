// Subtítulos ASS: una palabra por vez, blanca con contorno negro, en el centro exacto.
//
// PURO. Las constantes salen de medir los anuncios de referencia (spec §2.3): centro 50%/50%, contorno 6,
// sombra 3, cuerpo 88 sobre 1920 (4,58% del alto).
//
// ⚠️ Las dos líneas `Format:` van COMPLETAS. libass no valida el conteo de campos: si falta
// una coma, no da error, renderiza mal. Con un Format corto en [Events] el campo Text se come
// la coma que separa Style de Name y cada palabra sale como ",palabra".
const CUERPO_REL = 88 / 1920;

export function tiempoASS(s) {
  const cs = Math.max(0, Math.round(Number(s) * 100));
  const h = Math.floor(cs / 360000);
  const m = Math.floor((cs % 360000) / 6000);
  const seg = Math.floor((cs % 6000) / 100);
  const c = cs % 100;
  const p2 = (n) => String(n).padStart(2, "0");
  return `${h}:${p2(m)}:${p2(seg)}.${p2(c)}`;
}

// Las comillas que envuelven una cita en el brief NO van a la pantalla: el alineador las
// normaliza para matchear, pero el texto de la caption sale del brief tal cual, así que una
// frase entre comillas angulares salía como `tutto».`. Se sacan solo las comillas —la coma, el
// punto y los puntos suspensivos SÍ van, como en el piloto ("mesi...", "blocco.").
// Estas nunca son parte de una palabra.
const COMILLAS = /[«»“”„‟"‘‚‛]/g;
// El apóstrofo SÍ puede serlo: en italiano y francés es elisión (`all'esame`, `l'atlante`).
// Solo se saca cuando NO tiene letra a los dos lados, que es cuando abre o cierra una cita.
const APOSTROFO_SUELTO = /(?<!\p{L})['’]|['’](?!\p{L})/gu;

const escaparTexto = (t) =>
  String(t).replace(COMILLAS, "").replace(APOSTROFO_SUELTO, "")
    .replace(/\\/g, "\\\\").replace(/\{/g, "\\{").replace(/\}/g, "\\}").replace(/\r?\n/g, " ");

export function generarASS(palabras, {
  ancho = 1080, alto = 1920, fuente = "Arial", cuerpo = null,
  contorno = 6, sombra = 3, hold = 0.15,
} = {}) {
  const size = cuerpo ?? Math.round(alto * CUERPO_REL);
  const cab = [
    "[Script Info]",
    "ScriptType: v4.00+",
    `PlayResX: ${ancho}`,
    `PlayResY: ${alto}`,
    "WrapStyle: 2",
    "ScaledBorderAndShadow: yes",
    "",
    "[V4+ Styles]",
    "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour," +
      "Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow," +
      "Alignment,MarginL,MarginR,MarginV,Encoding",
    `Style: W,${fuente},${size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,` +
      `-1,0,0,0,100,100,0,0,1,${contorno},${sombra},5,0,0,0,1`,
    "",
    "[Events]",
    "Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text",
  ];

  const eventos = palabras.map((p, i) => {
    const sig = palabras[i + 1];
    // Se puentea el hueco hasta la siguiente palabra solo si es chico; así no parpadea entre
    // palabras seguidas, pero un silencio real (o una palabra recortada) queda sin caption.
    const fin = sig ? Math.min(sig.start, p.end + hold) : p.end + hold;
    return `Dialogue: 0,${tiempoASS(p.start)},${tiempoASS(Math.max(fin, p.start + 0.05))},` +
      `W,,0,0,0,,${escaparTexto(p.texto)}`;
  });

  return [...cab, ...eventos].join("\n") + "\n";
}
