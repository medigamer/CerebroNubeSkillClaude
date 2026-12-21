// Construcción y validación del EDL de la plantilla 2.
//
// PURO. Traduce "escenas recortadas + insertos del brief" al timeline FINAL (ya dividido por
// la velocidad), que es el único sistema de coordenadas que entiende ffmpeg.
import { normalizar } from "./alinear.mjs";

export function construirEDL({ escenas, insertos = [], velocidad = 1.18, maxCaraSinInserto = 4.8,
                               modo = "normal", pisoImagen = 1.5, pisoBroll = 0.5 }) {
  // En "solo-broll" no hay cara: el A-roll aporta solo el audio y los visuales SON la pista de
  // video. Cambian dos reglas. La de "máximo 4,8 s de cara sin inserto" no aplica, y la
  // reemplaza una más dura: los visuales tienen que TAPAR la línea de tiempo entera, porque un
  // hueco no muestra la cara, muestra negro. Y un visual puede durar más que su propio clip:
  // se loopea en el ensamblado, que es lo que permite cubrir 45 s con 8 b-roll de 4,9 s.
  const soloBroll = modo === "solo-broll";
  if (!Array.isArray(escenas) || !escenas.length) throw new Error("El EDL necesita al menos una escena");
  if (!(velocidad > 0.5 && velocidad <= 3)) throw new Error(`Velocidad fuera de rango: ${velocidad}`);

  const avisos = [];
  const outEscenas = [];
  const palabras = [];
  let off = 0;

  escenas.forEach((e, i) => {
    if (!(e.finEscena > 0)) throw new Error(`Escena ${i + 1} (${e.clip}): finEscena tiene que ser > 0`);
    outEscenas.push({
      clip: e.clip, ruta: e.ruta, fin: e.finEscena, escena: i + 1,
      tIni: off / velocidad, tFin: (off + e.finEscena) / velocidad,
    });
    for (const p of e.palabras)
      palabras.push({ texto: p.texto, start: (off + p.start) / velocidad, end: (off + p.end) / velocidad, escena: i + 1 });
    off += e.finEscena;
  });

  const duracionFinal = off / velocidad;

  const outIns = insertos.map((ins, k) => {
    const n = k + 1;
    const tieneSobre = ins.sobre != null, tieneEn = ins.en != null;
    if (tieneSobre && tieneEn) throw new Error(`Inserto ${n}: "sobre" y "en" son excluyentes`);
    if (!tieneSobre && !tieneEn) throw new Error(`Inserto ${n}: falta "sobre" o "en"`);

    let t;
    if (tieneEn) t = Number(ins.en);
    else {
      const objetivo = normalizar(ins.sobre);
      const cands = palabras.filter((p) => normalizar(p.texto) === objetivo &&
        (ins.escena == null || p.escena === ins.escena));
      if (!cands.length)
        throw new Error(`Inserto ${n}: la palabra "${ins.sobre}" no está en el diálogo` +
          (ins.escena ? ` de la escena ${ins.escena}` : ""));
      if (cands.length > 1)
        avisos.push(`Inserto ${n}: "${ins.sobre}" aparece ${cands.length} veces; uso la primera ` +
          `(acota con "escena" o pasa a "en")`);
      t = cands[0].start;
    }

    t += Number(ins.desfase || 0);
    // En solo-broll `dur` puede omitirse: el visual se estira hasta donde arranca el siguiente
    // (y el último hasta el final). Es lo que hace escribible un brief anclado por palabra —
    // si no, para que los visuales tapen la línea de tiempo exacta habría que calcular a mano
    // cada duración contra el arranque del que sigue, que es tedioso y se rompe al mover uno.
    const durAuto = soloBroll && ins.dur == null;
    let dur = durAuto ? null : Number(ins.dur);
    if (!durAuto && !(dur > 0)) throw new Error(`Inserto ${n}: "dur" tiene que ser > 0`);
    // overlay repite el último cuadro cuando se queda sin material: el inserto se congela
    // y nada lo avisa. Mejor abortar.
    if (!durAuto && !soloBroll && !ins.esImagen && ins.duracionArchivo != null && dur > ins.duracionArchivo + 1e-6)
      throw new Error(`Inserto ${n}: dur ${dur}s supera la duración del clip (${ins.duracionArchivo}s)`);
    if (t < 0) { avisos.push(`Inserto ${n}: arrancaba en ${t.toFixed(2)}s, lo llevo a 0`); t = 0; }
    // Un inserto que termina después del final del video deja a ffmpeg estirando la cola de
    // ese b-roll más allá de "duracionFinal" (overlay no se corta solo). Se recorta ACÁ, no
    // en el ensamblador: este módulo es el dueño del EDL, y así el edl.json que queda
    // archivado ya cuenta lo que realmente se va a renderizar.
    if (!durAuto && t + dur > duracionFinal + 1e-6) {
      const recortado = Math.max(0, duracionFinal - t);
      // Si no queda margen (t ya está en o después de duracionFinal), el recorte da 0. Un
      // trim=duration=0 / -loop 1 -t 0 no es "un inserto cortito": es un inserto que le
      // entregamos a ffmpeg pidiéndole 0 segundos de nada. Se descarta, no se renderiza.
      if (recortado <= 0) {
        avisos.push(`Inserto ${n}: descartado — arranca en ${t.toFixed(2)}s, ` +
          `no queda tiempo antes del final (${duracionFinal.toFixed(2)}s)`);
        return null;
      }
      avisos.push(`Inserto ${n}: se pasaba del final, recorto dur de ${dur.toFixed(2)} a ${recortado.toFixed(2)}`);
      dur = recortado;
    }

    return { ...ins, t, dur, durAuto };
  }).filter(Boolean).sort((a, b) => a.t - b.t);

  // Resolución de las duraciones automáticas: cada visual se estira hasta donde arranca el
  // siguiente, y el último hasta el final. Va DESPUÉS del sort porque "el siguiente" es el
  // siguiente en la línea de tiempo, no en el orden en que se escribió el brief.
  // El primer visual siempre arranca en 0: anclado por palabra caería en el 0,07 de la primera
  // sílaba y dejaría un parpadeo negro al inicio, justo sobre el hook. Nadie quiere eso, así que
  // en vez de abortar por un hueco de centésimas se lo corre al cero.
  if (soloBroll && outIns.length && outIns[0].t > 0) {
    if (outIns[0].t > 0.5)
      avisos.push(`El primer visual arrancaba en ${outIns[0].t.toFixed(2)}s; lo llevo a 0 ` +
        `para que no se vea negro sobre el hook`);
    if (outIns[0].dur != null) outIns[0].dur += outIns[0].t;
    outIns[0].t = 0;
  }

  outIns.forEach((ins, k) => {
    if (!ins.durAuto) return;
    const fin = k + 1 < outIns.length ? outIns[k + 1].t : duracionFinal;
    ins.dur = Math.max(0, fin - ins.t);
    if (ins.dur <= 0)
      throw new Error(`Inserto en ${ins.t.toFixed(2)}s: sin "dur" y sin espacio hasta el ` +
        `siguiente visual. Dos visuales no pueden arrancar en el mismo punto.`);
  });

  for (let k = 1; k < outIns.length; k++) {
    const prev = outIns[k - 1], cur = outIns[k];
    if (prev.t + prev.dur > cur.t + 1e-6) {
      avisos.push(`Insertos ${k} y ${k + 1} se solapan; recorto el primero a ${(cur.t - prev.t).toFixed(2)}s`);
      prev.dur = Math.max(0, cur.t - prev.t);
    }
  }

  if (soloBroll) {
    // Legibilidad de cada visual. Con `dur` automático la duración deja de escribirse y pasa a
    // ser CONSECUENCIA del espaciado de las anclas: dos conceptos pegados en una frase densa
    // producen un visual de menos de un segundo sin que nada en el brief lo insinúe. Quien lo
    // escribe no puede anticiparlo — el número recién existe acá.
    //
    // Los dos tipos tienen pisos distintos y esa es la parte que importa. Un b-roll de 1 s se
    // lee: es un corte rápido y el ojo entiende movimiento al vuelo. Una imagen de 0,8 s no se
    // llega a leer, y una página que no se lee NO ES PRUEBA: es un destello que encima ensucia
    // el ritmo.
    //
    // Y por eso el aviso vive acá y no en modo normal: en el piloto los tres mockups del tramo
    // de bonus comparten ~3 s —un segundo cada uno— como overlay sobre el personaje, y ahí eso
    // está bien, porque la imagen es un BEAT de una enumeración, no algo que haya que leer. En
    // solo-broll la imagen es el plano entero y es la prueba. Misma duración, función distinta.
    for (const ins of outIns) {
      const piso = ins.esImagen ? pisoImagen : pisoBroll;
      if (ins.dur < piso - 1e-6)
        avisos.push(`${ins.esImagen ? "Imagen" : "B-roll"} en ${ins.t.toFixed(2)}s dura ` +
          `${ins.dur.toFixed(2)}s (menos de ${piso}s)` +
          (ins.esImagen
            ? ` — no se llega a leer, y una página que no se lee no es prueba. Re-ánclala o quita un visual`
            : ` — es un destello. Re-ánclalo o quita un visual`));
    }

    // Cero huecos. Se recorren los visuales ya ordenados y se anota todo tramo descubierto;
    // si queda alguno, se aborta nombrándolos, porque en pantalla eso es negro.
    const huecos = [];
    let cursor = 0;
    for (const ins of outIns) {
      if (ins.t - cursor > 0.04) huecos.push([cursor, ins.t]);   // ~1 cuadro de tolerancia
      cursor = Math.max(cursor, ins.t + ins.dur);
    }
    if (duracionFinal - cursor > 0.04) huecos.push([cursor, duracionFinal]);
    if (huecos.length)
      throw new Error(
        `Modo solo-broll: los visuales no tapan la línea de tiempo entera (${duracionFinal.toFixed(2)}s). ` +
        `Sin cubrir se ve NEGRO. Tramos descubiertos: ` +
        huecos.map(([a, b]) => `${a.toFixed(2)}-${b.toFixed(2)}s`).join(", "));
  } else {
    let cursor = 0;
    for (const ins of outIns) {
      if (ins.t - cursor > maxCaraSinInserto)
        avisos.push(`Cara sin inserto de ${cursor.toFixed(1)}s a ${ins.t.toFixed(1)}s ` +
          `(${(ins.t - cursor).toFixed(1)}s > ${maxCaraSinInserto}s)`);
      cursor = Math.max(cursor, ins.t + ins.dur);
    }
    if (duracionFinal - cursor > maxCaraSinInserto)
      avisos.push(`Cara sin inserto de ${cursor.toFixed(1)}s hasta el final ` +
        `(${(duracionFinal - cursor).toFixed(1)}s)`);
  }

  return { duracionFinal, escenas: outEscenas, palabras, insertos: outIns, avisos };
}
