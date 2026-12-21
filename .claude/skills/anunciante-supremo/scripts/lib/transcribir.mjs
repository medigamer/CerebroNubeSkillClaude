// Transcripción por palabra con APIMART (whisper-1), con caché en disco.
//
// La clave está en devolver `verbose_json` + `timestamp_granularities[]=word` (lo arma
// lib/apimart.mjs): sin eso vuelve solo el texto y la plantilla no puede colocar ni una caption.
//
// El audio se manda como WAV mono 16 kHz: es lo que el modelo usa internamente y hace la
// subida diez veces más liviana que el mp4.
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, writeFileSync, rmSync } from "node:fs";
import { join, basename, extname } from "node:path";
import { tmpdir } from "node:os";
import * as apimart from "./apimart.mjs";

export async function transcribir(rutaClip, { idioma, cacheDir, apiKey, forzar = false }) {
  if (!apiKey) throw new Error("Falta APIMART_API_KEY (variable de entorno o .env; ver .env.example)");
  if (!existsSync(rutaClip)) throw new Error(`No existe el clip: ${rutaClip}`);

  const slug = basename(rutaClip, extname(rutaClip));
  const cache = join(cacheDir, `words-${slug}.json`);
  if (!forzar && existsSync(cache)) {
    const j = JSON.parse(readFileSync(cache, "utf8"));
    return { ...j, deCache: true };
  }

  const wav = join(tmpdir(), `t2-${process.pid}-${slug}.wav`);
  try {
    execFileSync("ffmpeg", ["-hide_banner", "-v", "error", "-y", "-i", rutaClip,
      "-vn", "-ac", "1", "-ar", "16000", wav], { stdio: ["ignore", "ignore", "inherit"] });

    const { words, text } = await apimart.transcribir({ buffer: readFileSync(wav), nombre: `${slug}.wav`, language: idioma });
    const salida = { words, text };
    mkdirSync(cacheDir, { recursive: true });
    writeFileSync(cache, JSON.stringify(salida, null, 2));
    return { ...salida, deCache: false };
  } finally {
    rmSync(wav, { force: true });
  }
}
