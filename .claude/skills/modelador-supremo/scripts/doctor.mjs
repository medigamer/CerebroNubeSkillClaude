// Chequeo de entorno para modelador-supremo. --fix instala lo instalable (paquetes de Python).
// Multiplataforma. No process.exit(): en Node >= 22 sobre Windows mata el proceso mientras cierra sockets.
import { existsSync, readFileSync } from "node:fs";
import { execFileSync, execSync } from "node:child_process";
import { resolve, dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { homedir } from "node:os";

const RAIZ = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const FIX = process.argv.includes("--fix");
const OS = process.platform;
const hint = (mac, linux, win) => (OS === "win32" ? win : OS === "darwin" ? mac : linux);
// Primero sin shell (python, curl, node). Si falla por ENOENT en Windows, es un shim de npm
// (.cmd: shopify, codex) y hace falta el shell: ahí va como una sola cadena, con los args citados.
const run = (cmd, args) => {
  try { return execFileSync(cmd, args, { stdio: "pipe" }).toString().trim(); }
  catch (e) {
    if (e.code !== "ENOENT" || OS !== "win32") throw e;
    return execSync([cmd, ...args.map((a) => (/\s/.test(a) ? `"${a}"` : a))].join(" "), { stdio: "pipe" }).toString().trim();
  }
};
const has = (cmd, args = ["--version"]) => { try { run(cmd, args); return true; } catch { return false; } };
const py = () => ["python3", "python"].find((c) => has(c));

const filas = [];
const ok = (l, d = "") => filas.push(["✅", l, d]);
const bad = (l, d) => filas.push(["❌", l, d]);
const info = (l, d) => filas.push(["ℹ️ ", l, d]);

// --- Node
const v = Number(process.versions.node.split(".")[0]);
v >= 18 ? ok(`Node.js ${process.versions.node}`) : bad("Node.js ≥ 18", hint("brew install node", "nvm install 22", "winget install OpenJS.NodeJS.LTS"));

// --- Python + paquetes
const p = py();
if (!p) bad("Python 3", hint("brew install python", "sudo apt install python3 python3-pip", "winget install Python.Python.3.12"));
else {
  ok(`Python (${p})`);
  for (const [mod, pkg, uso] of [["fitz", "pymupdf", "chequeos del PDF de bienvenida"], ["PIL", "pillow", "normalizar imágenes"]]) {
    if (has(p, ["-c", `import ${mod}`])) ok(`python: ${pkg}`);
    else if (FIX) { try { run(p, ["-m", "pip", "install", "--quiet", pkg]); ok(`python: ${pkg}`, "(instalado)"); } catch { bad(`python: ${pkg}`, `python -m pip install ${pkg}`); } }
    else bad(`python: ${pkg}`, `${uso}: python -m pip install ${pkg}`);
  }
}

// --- Chrome (PDF de bienvenida y testimonios)
const chromes = [process.env.CHROME_PATH,
  "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
  "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"].filter(Boolean);
if (chromes.some((c) => existsSync(c)) || has("google-chrome") || has("chromium") || has("chromium-browser"))
  ok("Chrome / Chromium");
else bad("Chrome / Chromium", "PDF de bienvenida y testimonios. Instalá Chrome, o exportá CHROME_PATH con la ruta del ejecutable");

// --- curl (subida a Shopify Files)
has("curl") ? ok("curl") : bad("curl", "viene con Windows 10+/macOS; Linux: sudo apt install curl");
has("ffprobe", ["-version"]) ? ok("ffprobe") : info("ffprobe", "opcional: diagnosticar mp4 antes de subirlos a Meta (viene con ffmpeg)");

// --- Shopify CLI
const shopify = has("shopify", ["version"]);
shopify ? ok("Shopify CLI", run("shopify", ["version"]))
        : info("Shopify CLI", "solo si publicás en Shopify: npm install -g @shopify/cli@latest  (sin Shopify, la skill entrega HTML)");

// --- Llave de imágenes
try {
  const env = readFileSync(join(RAIZ, ".env"), "utf8");
  for (const line of env.split("\n")) { const m = line.match(/^\s*([A-Z_]+)\s*=\s*(.*)\s*$/); if (m && !(m[1] in process.env)) process.env[m[1]] = m[2].replace(/^["']|["']$/g, ""); }
} catch { /* sin .env */ }
const codex = has("codex", ["--version"]);
const key = process.env.APIMART_API_KEY;
if (key) {
  // prueba real contra la API: una consulta a una tarea inexistente devuelve 404 con llave válida y 401/403 con llave mala
  try {
    const res = await fetch(`${(process.env.APIMART_BASE_URL || "https://api.apimart.ai/v1").replace(/\/$/, "")}/tasks/probe-${Date.now()}`,
      { headers: { Authorization: `Bearer ${key}` } });
    if (res.status === 401 || res.status === 403) bad("APIMART_API_KEY", `[${key.slice(0, 4)}…${key.slice(-4)}] inválida (HTTP ${res.status}): regenerala en https://apimart.ai → API Keys`);
    else ok("APIMART_API_KEY", `[${key.slice(0, 4)}…${key.slice(-4)}] autenticada — imágenes por gpt-image-2 (≈ USD 0,0085 c/u)`);
  } catch (e) { info("APIMART_API_KEY", `[${key.slice(0, 4)}…${key.slice(-4)}] presente, sin red para probarla (${e.message.slice(0, 40)})`); }
}
else if (codex) info("APIMART_API_KEY", "falta, pero hay Codex: las imágenes salen por Codex (suscripción). APIMART cubriría la cuota agotada");
else info("Imágenes", "ni APIMART_API_KEY ni Codex (la skill igual funciona: entrega los prompts para generarlos a mano). Ponés la llave en .env (copiá .env.example) o instalás Codex; sin ambos, la Fase 5 entrega los prompts");
codex ? ok("Codex CLI", "imágenes gratis mientras haya cuota") : info("Codex CLI", "opcional (suscripción de ChatGPT): npm install -g @openai/codex");

// --- skills hermanas
const skills = join(homedir(), ".claude", "skills");
for (const s of ["anunciante-supremo", "admin-supremo"])
  existsSync(join(skills, s, "SKILL.md")) ? ok(`skill ${s}`) : info(`skill ${s}`, s === "anunciante-supremo" ? "opcional: produce los videos de la Fase 7" : "opcional: monta y analiza las campañas de la Fase 7");

// --- config
const cfgs = [".", "..", "../..", "../../.."].map((d) => resolve(process.cwd(), d, "modelador-supremo.json")).concat([join(homedir(), "modelador-supremo.json")]);
const cfg = cfgs.find((c) => existsSync(c));
cfg ? ok("modelador-supremo.json", cfg) : info("modelador-supremo.json", "no hay config: la primera corrida hace el onboarding y lo crea");

console.log("\n🩺 modelador-supremo doctor\n");
for (const [i, l, d] of filas) console.log(`  ${i} ${l.padEnd(26)} ${d}`);
const fallas = filas.filter((f) => f[0] === "❌").length;
if (fallas && !FIX) console.log("\n💡 node scripts/doctor.mjs --fix instala los paquetes de Python.");
console.log(fallas ? `\n⚠️  ${fallas} pendiente(s).\n` : "\n✨ Todo listo.\n");
process.exitCode = fallas ? 1 : 0;
