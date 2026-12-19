# Paso 0 — Preparación: dejar la máquina y el trackeo listos

Se corre **la primera vez** (y cuando `investigador-supremo.json` no tiene el bloque `preparado`, o un script falla con
«python no encontrado»). El usuario no tiene que saber qué es Python ni instalar nada a mano: **lo detectás y lo instalás
vos**, avisando en una línea qué estás haciendo. Solo si la instalación automática falla, lo guiás paso a paso (§ 1.4).

Al terminar se guarda en la config:

```json
"preparado": {"python_cmd": "python", "node": "v22.11.0", "trackeo": "ok", "cobertura": 91, "fecha": "2026-01-15"}
```

`python_cmd` es el comando (o la ruta absoluta) con el que se corren **todos** los scripts de la skill. Donde `SKILL.md`
dice `python -X utf8 …`, se usa `<python_cmd> -X utf8 …`.

---

## 1. Python (obligatorio)

### 1.1 Detectar

Probar en este orden y quedarse con el primero que devuelva **3.10 o más**:

| Sistema | Comandos a probar |
|---|---|
| Windows | `python --version` · `py -3 --version` · `"%LOCALAPPDATA%\Programs\Python\Python312\python.exe" --version` |
| macOS / Linux | `python3 --version` · `python --version` |

⚠️ **Windows:** si `python --version` no imprime nada, abre la Microsoft Store o dice «Python was not found», **no es
Python**: es el atajo de la tienda. Cuenta como «no instalado».

### 1.2 Instalar solo (si no hay, o es menor a 3.10)

Decile al usuario una línea: *«Te falta Python (lo usan los scripts que hacen las cuentas). Lo instalo ahora, tarda 1-2
minutos.»* y corré:

| Sistema | Comando |
|---|---|
| Windows | `winget install -e --id Python.Python.3.12 --scope user --accept-package-agreements --accept-source-agreements` |
| macOS con Homebrew (`brew --version` responde) | `brew install python@3.12` |
| macOS sin Homebrew | `xcode-select --install` (trae `python3`; abre una ventana que el usuario acepta) |
| Linux (Debian/Ubuntu) | `sudo apt-get update && sudo apt-get install -y python3` |

Reglas:
- La instalación es **por usuario**, no pide administrador en Windows. No se instala Homebrew por tu cuenta: si no está,
  se usa `xcode-select` o se va al § 1.4.
- **Después de instalar, la terminal de esta sesión todavía no ve el comando nuevo.** No le pidas al usuario que
  reinicie: buscá el ejecutable por su ruta y usá esa ruta como `python_cmd`.
  - Windows: `%LOCALAPPDATA%\Programs\Python\Python312\python.exe`
  - macOS Homebrew: `/opt/homebrew/bin/python3.12` (Apple Silicon) o `/usr/local/bin/python3.12` (Intel)
- No se usa `pip` ni se instala ningún paquete: los scripts solo usan la biblioteca estándar.

### 1.3 Verificar (el chequeo que puede fallar)

```bash
<python_cmd> -X utf8 ~/.claude/skills/investigador-supremo/tests/casos.py
<python_cmd> -X utf8 ~/.claude/skills/investigador-supremo/tests/casos_cobertura.py
```

Tienen que terminar en «Todos los casos pasan». Recién ahí se guarda `python_cmd`. Si fallan, se muestra el error tal
cual; no se sigue.

### 1.4 Si la instalación automática falla: guiar paso a paso

Solo en este caso el usuario hace algo a mano. Dale los pasos **de a uno**, esperando que confirme cada uno:

**Windows**
1. Abrí https://www.python.org/downloads/ y tocá el botón amarillo «Download Python 3.x».
2. Abrí el archivo que se bajó. **Antes de instalar, tildá abajo «Add python.exe to PATH».**
3. Tocá «Install Now» y esperá a que diga «Setup was successful».
4. Cerrá Claude Code del todo, volvé a abrirlo en esta misma carpeta y escribí `/investigador-supremo`.

**macOS**
1. Abrí https://www.python.org/downloads/ y bajá el instalador para macOS.
2. Abrí el `.pkg` y seguí «Continuar» hasta «Instalar».
3. Cerrá Claude Code, volvé a abrirlo en esta carpeta y escribí `/investigador-supremo`.

Al volver, se repite § 1.1 y § 1.3.

---

## 2. Node.js (solo si cobra por Hotmart)

Se chequea después de saber por dónde cobra (configuración inicial). Si no usa Hotmart, se saltea.

- Detectar: `node -v` → tiene que ser **v20.6 o más**.
- Instalar solo: Windows `winget install -e --id OpenJS.NodeJS.LTS --accept-package-agreements --accept-source-agreements`
  · macOS `brew install node` · Linux `sudo apt-get install -y nodejs`.
- Misma regla de la terminal: tras instalar, usar la ruta absoluta (Windows: `C:\Program Files\nodejs\node.exe`).
- Si falla: https://nodejs.org → botón «LTS» → instalar con todo por defecto → reabrir Claude Code.

---

## 3. El sistema de trackeo por anuncio

La skill decide con **ventas reales acreditadas a un anuncio**. Eso solo existe si los anuncios llevan la etiqueta
(parámetros de URL, y `sck` en Hotmart) y, cuando hay landing, el script que la pasa al checkout. Es el sistema del
**kit de atribución por anuncio**, que viene dentro de esta skill: `kit/kit-atribucion-por-anuncio.md`.

### 3.1 Detectar si ya está instalado

No se le pregunta al usuario «¿tenés el trackeo?»: **se mide**.

1. Rastro local (rápido, no prueba nada por sí solo): ¿existe una carpeta `atribucion/` en la carpeta de trabajo, o el
   `CLAUDE.md` menciona la cadena de parámetros? Si sí, anotarlo y seguir con el punto 2.
2. **La medición:** hacer el volcado de ventas de la primera corrida (`SKILL.md` § El flujo, pasos 2-4) y correr

   ```bash
   <python_cmd> -X utf8 scripts/cobertura.py --dir <corrida>
   ```

   Imprime, por fuente, qué porcentaje de las ventas de los últimos 8 días llegó con su anuncio, y un veredicto:

| Veredicto | Cobertura | Qué se hace |
|---|---|---|
| `TRACKEO OK` | 85 % o más | Guardar `"trackeo": "ok"` y seguir con el corte normal. |
| `TRACKEO PARCIAL` | 30 – 85 % | Seguir con el corte, **diciendo el porcentaje en el informe**. Ofrecer completar la instalación con el kit (suele faltar la etiqueta en anuncios viejos o el script en una landing). |
| `TRACKEO FALTA` | menos de 30 % | **Instalarlo ahora** (§ 3.2). El corte de hoy sale con el píxel y marca NO DECIDIBLE lo que dependa del ROAS. |
| `SIN DATOS` | menos de 5 ventas en 8 días | No se puede medir. Revisar el rastro local y, en Meta, que un anuncio activo tenga los «Parámetros de URL» puestos. Si no los tiene, § 3.2. |

### 3.2 Instalarlo (con el kit incluido)

Decile al usuario: *«Tus ventas no están llegando con el anuncio que las generó. Sin eso no hay ROAS real por anuncio.
Lo instalo ahora: son 3 preguntas y entre 30 y 60 minutos.»* Después:

1. Leer **entero** `kit/kit-atribucion-por-anuncio.md` y seguirlo de punta a punta, desde su Fase 0. Lo que ya se
   respondió en la configuración de esta skill (por dónde cobra) no se vuelve a preguntar.
2. Respetar sus reglas tal cual: nada que ya vende se toca sin verificar antes y después; credenciales solo en `.env`;
   el gate del final tiene que poder fallar.
3. Al terminar el kit, guardar en la config `"trackeo": "instalado"` y la fecha.
4. Decirle al usuario la verdad sobre los datos: **las ventas anteriores a la instalación no se recuperan.** El ROAS
   real por anuncio empieza con las ventas de hoy en adelante. Durante los primeros días el informe lo dice arriba
   («trackeo instalado el <fecha>: N días de datos») y no apaga nada por ROAS con menos de 3 días de ventas etiquetadas.
5. A los 7 días, volver a correr `cobertura.py`: tiene que dar 85 % o más. Si no, diagnóstico con el anexo del kit.

### 3.3 En cada corrida

`cobertura.py` se corre siempre después de `ventas.py` (tarda menos de un segundo). Si la cobertura cae por debajo de
85 % en una fuente que antes estaba OK, va como primera línea del informe: hay anuncios nuevos sin etiqueta o una
landing nueva sin el script.
