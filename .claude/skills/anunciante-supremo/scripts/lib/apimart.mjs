// Cliente APIMART — el único módulo de la skill que habla con la red de generación.
// Docs: https://docs.apimart.ai · Tareas asíncronas: POST /v1/<recurso>/generations → task_id,
// GET /v1/tasks/{id} hasta status completed. `cost` es lo que se facturó de verdad.
//
// Las URLs que devuelve expiran a las 24 h (`expires_at`): se descargan enseguida, y un frame
// se usa para el video dentro de la misma corrida.
import { readFileSync } from "node:fs";
import { extname } from "node:path";

const BASE = () => (process.env.APIMART_BASE_URL || "https://api.apimart.ai/v1").replace(/\/$/, "");
function llave() {
  const k = process.env.APIMART_API_KEY;
  if (!k) throw new Error("Falta APIMART_API_KEY (variable de entorno o .env). Consíguela en https://apimart.ai → API Keys");
  return k;
}
const auth = () => ({ Authorization: `Bearer ${llave()}` });
const authJson = () => ({ ...auth(), "Content-Type": "application/json" });

// ---------- puros ----------
const RE_URL = /^https?:\/\/\S+$/i;
const esMedia = (u) => /\.(mp4|webm|mov|png|jpe?g|webp|mp3|wav)(\?|$)/i.test(u) || /\/(audio|image|video)\//i.test(u);
export function extraerUrls(obj, acc = []) {
  if (typeof obj === "string") { if (RE_URL.test(obj) && esMedia(obj) && !acc.includes(obj)) acc.push(obj); }
  else if (Array.isArray(obj)) obj.forEach((v) => extraerUrls(v, acc));
  else if (obj && typeof obj === "object") Object.values(obj).forEach((v) => extraerUrls(v, acc));
  return acc;
}
export function estadoDe(json) {
  const d = json?.data ?? json;
  const s = String(d?.status ?? d?.state ?? "").toLowerCase();
  if (["completed", "succeeded", "success", "done"].includes(s)) return "ok";
  if (["failed", "error", "canceled", "cancelled"].includes(s)) return "fallo";
  return "pendiente";
}
const esErrorDeRed = (e) =>
  ["ECONNRESET", "ETIMEDOUT", "EAI_AGAIN", "UND_ERR_SOCKET"].includes(e?.code || e?.cause?.code) ||
  /^fetch failed/i.test(e?.message || "") || (e?.status >= 500);
export async function conReintentos(fn, { intentos = 3, base = 1000, onRetry } = {}) {
  let ultimo;
  for (let i = 0; i < intentos; i++) {
    try { return await fn(); }
    catch (e) {
      ultimo = e;
      if (!esErrorDeRed(e) || i === intentos - 1) throw e;
      const espera = base * 3 ** i;
      onRetry?.(i + 1, espera, e);
      await new Promise((r) => setTimeout(r, espera));
    }
  }
  throw ultimo;
}

// ---------- red ----------
async function post(path, body, { headers = authJson(), raw = false } = {}) {
  return conReintentos(async () => {
    const res = await fetch(`${BASE()}${path}`, { method: "POST", headers, body: raw ? body : JSON.stringify(body) });
    if (!res.ok) {
      const t = await res.text().catch(() => "");
      const e = new Error(`APIMART ${path} ${res.status}: ${t.slice(0, 400)}`); e.status = res.status; throw e;
    }
    return res;
  }, { onRetry: (n, ms, e) => console.log(`  ↻ reintento ${n} en ${ms} ms (${e.message.slice(0, 60)})`) });
}

export async function crearTarea(path, body) {
  const j = await (await post(path, body)).json();
  const id = j?.data?.[0]?.task_id || j?.data?.task_id || j?.task_id;
  if (!id) throw new Error(`APIMART ${path}: sin task_id en ${JSON.stringify(j).slice(0, 300)}`);
  return id;
}

export async function esperarTarea(id, { timeoutMs = 600_000, intervalMs = 6000, onTick } = {}) {
  const fin = Date.now() + timeoutMs;
  while (Date.now() < fin) {
    const j = await conReintentos(async () => {
      const res = await fetch(`${BASE()}/tasks/${encodeURIComponent(id)}`, { headers: auth() });
      if (!res.ok) { const e = new Error(`APIMART tasks/${id} ${res.status}`); e.status = res.status; throw e; }
      return res.json();
    });
    const estado = estadoDe(j);
    onTick?.(estado, j);
    if (estado === "ok") return { raw: j, cost: Number((j.data ?? j).cost ?? 0), urls: extraerUrls(j) };
    if (estado === "fallo") throw new Error(`Tarea ${id} falló: ${JSON.stringify(j).slice(0, 500)}`);
    await new Promise((r) => setTimeout(r, intervalMs));
  }
  throw new Error(`Tarea ${id} agotó ${timeoutMs / 1000}s de espera`);
}

export async function generarVideo({ model, prompt, imageUrls, generationType, aspectRatio = "9:16", resolution = "720p", duration = 8, onTick }) {
  const body = { model, prompt, duration, aspect_ratio: aspectRatio, resolution };
  if (imageUrls?.length) body.image_urls = imageUrls;
  if (generationType) body.generation_type = generationType;
  const id = await crearTarea("/videos/generations", body);
  const r = await esperarTarea(id, { onTick });
  const url = r.urls.find((u) => /\.(mp4|webm|mov)(\?|$)/i.test(u) || /\/video\//i.test(u));
  if (!url) throw new Error(`Video ${id} completo sin URL de mp4: ${JSON.stringify(r.raw).slice(0, 400)}`);
  return { url, cost: r.cost, raw: r.raw, taskId: id };
}

export async function generarImagen({ model = process.env.APIMART_IMAGE_MODEL || "gpt-image-2", prompt, size, aspectRatio, imageUrls, background, outputFormat = "png", onTick }) {
  const body = { model, prompt, output_format: outputFormat };
  if (size) body.size = size;
  if (aspectRatio) body.aspect_ratio = aspectRatio;
  if (imageUrls?.length) body.image_urls = imageUrls;
  if (background) body.background = background;
  const id = await crearTarea("/images/generations", body);
  const r = await esperarTarea(id, { timeoutMs: 300_000, intervalMs: 4000, onTick });
  const url = r.raw?.data?.result?.images?.[0]?.url?.[0] || r.urls.find((u) => /\.(png|jpe?g|webp)(\?|$)/i.test(u) || /\/image\//i.test(u));
  if (!url) throw new Error(`Imagen ${id} completa sin URL: ${JSON.stringify(r.raw).slice(0, 400)}`);
  return { url, cost: r.cost, raw: r.raw, taskId: id };
}

export async function generarMusica({ prompt, version = process.env.APIMART_MUSIC_VERSION || "v4.5+", instrumental = true, onTick }) {
  const id = await crearTarea("/music/generations", { model: "suno", version, custom: false, instrumental, prompt });
  const r = await esperarTarea(id, { timeoutMs: 600_000, intervalMs: 8000, onTick });
  const pistas = r.raw?.data?.result?.music || [];
  const urls = pistas.map((p) => p.audio_url).filter(Boolean);
  if (!urls.length) throw new Error(`Música ${id} completa sin audio_url: ${JSON.stringify(r.raw).slice(0, 400)}`);
  return { urls, duraciones: pistas.map((p) => Number(p.duration || 0)), lyrics: pistas.map((p) => p.lyrics || ""), cost: r.cost, raw: r.raw, taskId: id };
}

/** Voz: devuelve el mp3 como Buffer. gpt-4o-mini-tts acepta `instructions` (tono). */
export async function hablar({ model = process.env.APIMART_TTS_MODEL || "gpt-4o-mini-tts", voice = "nova", input, instructions }) {
  const body = { model, voice, input };
  if (instructions) body.instructions = instructions;
  const res = await post("/audio/speech", body);
  const ct = res.headers.get("content-type") || "";
  if (!/audio/.test(ct)) throw new Error(`APIMART speech devolvió ${ct}: ${(await res.text()).slice(0, 200)}`);
  return Buffer.from(await res.arrayBuffer());
}

/** Transcripción con timestamps por palabra (whisper-1). `buffer` = wav/mp3. */
export async function transcribir({ buffer, nombre = "audio.wav", language, model = process.env.APIMART_STT_MODEL || "whisper-1" }) {
  const fd = new FormData();
  fd.append("file", new Blob([buffer]), nombre);
  fd.append("model", model);
  fd.append("response_format", "verbose_json");
  fd.append("timestamp_granularities[]", "word");
  if (language) fd.append("language", language);
  const res = await post("/audio/transcriptions", fd, { headers: auth(), raw: true });
  const j = await res.json();
  if (!Array.isArray(j.words) || !j.words.length)
    throw new Error(`APIMART transcripción sin palabras (${nombre}). ¿El modelo ${model} soporta timestamp_granularities=word?`);
  return { text: j.text ?? "", words: j.words.map((w) => ({ word: w.word, start: Number(w.start), end: Number(w.end) })) };
}

export async function descargar(url) {
  return conReintentos(async () => {
    const res = await fetch(url);
    if (!res.ok) { const e = new Error(`Descarga ${res.status}: ${url}`); e.status = res.status; throw e; }
    return Buffer.from(await res.arrayBuffer());
  });
}

const MIME = { ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp" };
export function dataUri(ruta) {
  const mime = MIME[extname(ruta).toLowerCase()];
  if (!mime) throw new Error(`dataUri: extensión no soportada en ${ruta} (png/jpg/webp)`);
  return `data:${mime};base64,${readFileSync(ruta).toString("base64")}`;
}

/** Prueba de auth sin gastar: un task inexistente con llave válida no da 401/403. */
export async function probe() {
  const res = await fetch(`${BASE()}/tasks/probe-${Date.now()}`, { headers: auth() });
  if (res.status === 401 || res.status === 403) throw new Error(`APIMART_API_KEY inválida (HTTP ${res.status})`);
  return { status: res.status };
}
