// Voz en off de la plantilla 1. Dos proveedores, una salida: mp3 + palabras con tiempos.
//   - ElevenLabs (si hay ELEVENLABS_API_KEY y brand.voz.elevenlabs.voiceId): with-timestamps,
//     alineación por carácter → palabras. Es la vía de mejor calidad.
//   - APIMART (por defecto): gpt-4o-mini-tts (con `instructions` para el tono) → whisper-1 por
//     palabra → alinear contra el guion (lib/alinear.mjs), porque whisper aproxima y a veces
//     inventa; el guion se conoce, así que el texto en pantalla sale del guion y solo los
//     tiempos salen de whisper.
import { execFileSync, spawnSync } from "node:child_process";
import { writeFileSync, renameSync } from "node:fs";
import * as apimart from "./apimart.mjs";
import { alinear } from "./alinear.mjs";

const VOZ_PICO_DB = -5.1;

export function palabrasDesdeAlineacion(al) {
  const chars = al?.characters || [], starts = al?.character_start_times_seconds || [], ends = al?.character_end_times_seconds || [];
  const words = []; let cur = null;
  for (let i = 0; i < chars.length; i++) {
    const ch = chars[i];
    if (/\s/.test(ch)) { if (cur) { words.push(cur); cur = null; } continue; }
    if (!cur) cur = { text: "", start: starts[i], end: ends[i] };
    cur.text += ch; cur.end = ends[i];
  }
  if (cur) words.push(cur);
  return words;
}

export function palabrasDesdeWhisper(wordsWhisper, texto, { minCobertura = 0.6 } = {}) {
  const r = alinear(wordsWhisper, texto);
  if (r.cobertura < minCobertura) {
    throw new Error(`cobertura ${(r.cobertura * 100).toFixed(0)} % entre el guion y lo que whisper oyó. ` +
      `Sin caption: ${r.sinCaption.slice(0, 8).join(" ")}… · whisper de más: ${r.descartadas.slice(0, 8).join(" ")}`);
  }
  return { words: r.palabras.map((p) => ({ text: p.texto, start: p.start, end: p.end })), cobertura: r.cobertura, sinCaption: r.sinCaption };
}

export function proveedorDeVoz(brand, env = process.env) {
  return env.ELEVENLABS_API_KEY && brand?.voz?.elevenlabs?.voiceId ? "elevenlabs" : "apimart";
}

// Las voces vienen con niveles de grabación muy distintos; la plantilla mezcla con un x1.4
// fijo contra la música al 0.22, así que se lleva el pico siempre a VOZ_PICO_DB.
export function nivelarVoz(vozPath) {
  const r = spawnSync("ffmpeg", ["-hide_banner", "-i", vozPath, "-af", "volumedetect", "-f", "null", "-"], { encoding: "utf8" });
  const m = /max_volume:\s*(-?[\d.]+) dB/.exec((r.stdout || "") + (r.stderr || ""));
  if (!m) { console.log("  ⚠️  no pude medir el nivel de la voz, la dejo como vino"); return; }
  const pico = Number(m[1]), gan = +(VOZ_PICO_DB - pico).toFixed(2);
  if (Math.abs(gan) < 0.5) { console.log(`  ✅ voz ya nivelada (pico ${pico} dB)`); return; }
  const tmp = vozPath.replace(/\.mp3$/, "-lvl.mp3");
  execFileSync("ffmpeg", ["-hide_banner", "-y", "-i", vozPath, "-af", `volume=${gan}dB`, "-c:a", "libmp3lame", "-b:a", "128k", tmp], { stdio: "ignore" });
  renameSync(tmp, vozPath);
  console.log(`  🎚  voz nivelada: pico ${pico} dB → ${VOZ_PICO_DB} dB`);
}

async function vozElevenLabs({ texto, voiceId }) {
  const res = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${voiceId}/with-timestamps?output_format=mp3_44100_128`, {
    method: "POST",
    headers: { "xi-api-key": process.env.ELEVENLABS_API_KEY, "Content-Type": "application/json", Accept: "application/json" },
    body: JSON.stringify({ text: texto, model_id: process.env.ELEVENLABS_MODEL || "eleven_multilingual_v2",
      voice_settings: { stability: 0.5, similarity_boost: 0.8, style: 0.1, use_speaker_boost: true } }),
  });
  if (!res.ok) throw new Error(`ElevenLabs ${res.status}: ${(await res.text()).slice(0, 200)}`);
  const j = await res.json();
  return { mp3: Buffer.from(j.audio_base64, "base64"), words: palabrasDesdeAlineacion(j.alignment || j.normalized_alignment) };
}

async function vozApimart({ texto, idioma, brand }) {
  const cfg = brand?.voz?.apimart || {};
  const mp3 = await apimart.hablar({ voice: cfg.voice || "nova", input: texto, instructions: cfg.instructions });
  const t = await apimart.transcribir({ buffer: mp3, nombre: "voz.mp3", language: idioma });
  const r = palabrasDesdeWhisper(t.words, texto);
  if (r.sinCaption.length) console.log(`  ⚠️  sin caption (whisper no las oyó): ${r.sinCaption.join(" ")}`);
  return { mp3, words: r.words };
}

export async function generarVoz({ texto, brand, idioma, outMp3, outWords }) {
  const prov = proveedorDeVoz(brand);
  console.log(`  🎙  voz por ${prov === "elevenlabs" ? "ElevenLabs" : "APIMART (" + (process.env.APIMART_TTS_MODEL || "gpt-4o-mini-tts") + ")"}`);
  const { mp3, words } = prov === "elevenlabs"
    ? await vozElevenLabs({ texto, voiceId: brand.voz.elevenlabs.voiceId })
    : await vozApimart({ texto, idioma, brand });
  writeFileSync(outMp3, mp3);
  nivelarVoz(outMp3);
  writeFileSync(outWords, JSON.stringify(words));
  return words;
}
