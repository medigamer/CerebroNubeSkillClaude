// Alineación de la transcripción de Whisper contra el diálogo conocido del brief.
//
// PURO: no toca red, ni disco, ni ffmpeg. Acá vive la lógica delicada de la plantilla 2,
// justamente para poder testearla con fixtures.
//
// POR QUÉ EXISTE: Whisper alucina palabras en las colas de silencio y estira la última
// palabra antes de una pausa hasta el arranque de la siguiente. Como el guion se conoce de
// antemano (el brief se lo dictó al modelo de video), no hace falta revisar a ojo: se alinean
// las dos secuencias y lo que no casa se tira.

const CAR_POR_SEG = 13.3;   // habla normal
const MIN_ESPERADA = 0.12;  // piso para palabras de 1-2 letras
const HOLGURA = 0.15;
const FACTOR = 2.5;

export function normalizar(t) {
  return String(t ?? "")
    .toLowerCase()
    // El apóstrofo tipográfico (U+2019) y el modificador (U+02BC) se unifican al ASCII ANTES
    // del filtro de abajo. Si no, "all’esame" pierde el apóstrofo (no es \p{L} ni \p{N}) y
    // normaliza "allesame" mientras "all'esame" queda "all'esame": la misma palabra en dos
    // formas que el LCS no casa. No controlamos cuál devuelve whisper, y en francés e italiano
    // —densos en elisión— eso hunde la cobertura de una escena entera o, peor, la deja en 85 %
    // perdiendo la última palabra, que es la que fija el corte.
    .replace(/[\u2019\u02bc]/g, "'")
    .normalize("NFD")
    // Rango de combining marks en notación de escape: escrito con los caracteres literales
    // es funcionalmente igual, pero un editor que normalice el archivo se lo lleva puesto.
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/[^\p{L}\p{N}']/gu, "");
}

// Duración plausible de una palabra según su largo. Es el discriminador correcto:
// una palabra estirada es corta en caracteres y larga en tiempo.
export function duracionEsperada(texto) {
  return Math.max(MIN_ESPERADA, normalizar(texto).length / CAR_POR_SEG);
}

// Subsecuencia común más larga (mismo criterio que difflib.SequenceMatcher).
function paresLCS(a, b) {
  const n = a.length, m = b.length;
  const dp = Array.from({ length: n + 1 }, () => new Int32Array(m + 1));
  for (let i = n - 1; i >= 0; i--)
    for (let j = m - 1; j >= 0; j--)
      dp[i][j] = a[i] === b[j] ? dp[i + 1][j + 1] + 1 : Math.max(dp[i + 1][j], dp[i][j + 1]);
  const pares = [];
  let i = 0, j = 0;
  while (i < n && j < m) {
    if (a[i] === b[j]) { pares.push([i, j]); i++; j++; }
    else if (dp[i + 1][j] >= dp[i][j + 1]) i++;
    else j++;
  }
  return pares;
}

export function alinear(palabrasWhisper, dialogo, { cola = 0.25 } = {}) {
  const tokens = String(dialogo ?? "").split(/\s+/).filter(Boolean);

  const idxD = [], normD = [];
  tokens.forEach((t, k) => { const n = normalizar(t); if (n) { idxD.push(k); normD.push(n); } });

  const idxW = [], normW = [];
  (palabrasWhisper ?? []).forEach((w, k) => {
    const n = normalizar(w.word);
    if (n) { idxW.push(k); normW.push(n); }
  });

  const pares = paresLCS(normW, normD);
  const casadas = new Set(pares.map((p) => p[0]));

  // El texto que va en pantalla sale del BRIEF (su puntuación es la del brief);
  // los tiempos salen de Whisper.
  const palabras = pares.map(([iw, id]) => ({
    texto: tokens[idxD[id]],
    start: Number(palabrasWhisper[idxW[iw]].start),
    end: Number(palabrasWhisper[idxW[iw]].end),
  }));

  const descartadas = normW
    .map((_, k) => k)
    .filter((k) => !casadas.has(k))
    .map((k) => palabrasWhisper[idxW[k]].word);

  // Palabras del BRIEF que no casaron con nada: se quedan SIN CAPTION y en silencio.
  // Es el reverso de `descartadas` y es el peligroso, porque la cobertura sola no lo delata:
  // en un caso real el brief decía "Diciannove" y "sette" y Whisper devolvió
  // "19" y "7" — la cobertura dio 83 %, no abortó, y el precio y la garantía habrían salido
  // mudos. Quien llama tiene que mostrarlas siempre, aunque la corrida pase.
  const casadasD = new Set(pares.map((p) => p[1]));
  const sinCaption = normD
    .map((_, k) => k)
    .filter((k) => !casadasD.has(k))
    .map((k) => tokens[idxD[k]]);

  const recortadas = [];
  for (const p of palabras) {
    const esperada = duracionEsperada(p.texto);
    const dur = p.end - p.start;
    if (dur > FACTOR * esperada + HOLGURA) {
      const nuevo = p.start + esperada + HOLGURA;
      recortadas.push({ texto: p.texto, antes: +dur.toFixed(3), despues: +(nuevo - p.start).toFixed(3) });
      p.end = nuevo;
    }
  }

  return {
    palabras,
    finEscena: palabras.length ? palabras.at(-1).end + cola : 0,
    cobertura: normD.length ? pares.length / normD.length : 0,
    descartadas,
    sinCaption,
    recortadas,
  };
}
