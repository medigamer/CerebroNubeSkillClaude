# Instalación de modelador-supremo

## 1. Qué necesitás

| Qué | Para qué | Cómo se instala |
|---|---|---|
| **Claude Code** | corre la skill | https://claude.com/claude-code |
| **Node.js ≥ 18** | `doctor` y el CLI de Shopify | Windows: `winget install OpenJS.NodeJS.LTS` · macOS: `brew install node` · Linux: `nvm install 22` |
| **Python 3** + `pymupdf` + `pillow` | chequeos del PDF de bienvenida, normalizar imágenes | `winget install Python.Python.3.12` · `python -m pip install pymupdf pillow` (`doctor --fix` lo hace) |
| **Google Chrome** | renderizar el PDF de bienvenida y los testimonios | https://www.google.com/chrome |
| **Shopify CLI** (si publicás en Shopify) | crear la plantilla, subir imágenes, pushear al tema borrador | `npm install -g @shopify/cli@latest` |
| **Llave de APIMART** (o Codex) | generar mockups, vistazo y banner | https://apimart.ai → API Keys · Codex: `npm install -g @openai/codex` + suscripción de ChatGPT |
| Conector de Meta Ads (opcional) | montar la campaña de testeo | Conectores de Claude → Meta Ads |
| `anunciante-supremo` / `admin-supremo` (opcional) | producir los videos / analizar las campañas | sus propios zips |

## 2. Instalar con Claude Code (recomendado)

Guardá el zip en cualquier carpeta, abrí Claude Code y pegá (cambiando la ruta por la de tu zip):

> Instalá la skill modelador-supremo que está en `"C:\Users\TU-USUARIO\Downloads\modelador-supremo.zip"`:
> descomprimila en `~/.claude/skills/` (el zip ya trae la carpeta adentro; tiene que quedar `~/.claude/skills/modelador-supremo/SKILL.md`),
> abrí su `SKILL.md`, corré `node scripts/doctor.mjs --fix`, ayudame a instalar lo que quede en rojo,
> y hacé conmigo la configuración inicial. Cuando esté listo, decime cómo modelo mi primer producto.

La configuración inicial (una vez, 5 minutos) pregunta: constructor (Shopify u otro), dominio
permanente de la tienda y autorización (`shopify store auth` abre el navegador: vos aprobás),
pasarela de checkout, llave de imágenes, nombre / email / Instagram de la marca, cuenta de Meta si
tenés el conector, y dónde guardás tus productos. Queda en `modelador-supremo.json` en tu carpeta
de trabajo; borralo para reconfigurar.

Después solo le decís: *"modelemos https://competidor.com/oferta para Italia"*.

## 3. Instalación manual

```bash
# descomprimir en ~/.claude/skills/modelador-supremo
cd ~/.claude/skills/modelador-supremo
node scripts/doctor.mjs --fix
cp .env.example .env            # y completá APIMART_API_KEY (o dejalo vacío si usás Codex)
python tests/smoke.py           # arma una landing y un PDF de ejemplo en tests/_salida/
```

## 4. Shopify: lo que hay que saber

- El CLI exige el **dominio permanente** `xxxx.myshopify.com`. El vanity (`mitienda.com`) falla con
  «not authorized». `python scripts/shopify/dominio.py https://mitienda.com` lo saca solo.
- `shopify store auth --store xxxx.myshopify.com --scopes read_themes,write_themes,read_files,write_files,read_products`
  abre el navegador y espera a que autorices. Es un token temporal: cuando caduca, se corre lo mismo.
- **La skill nunca pushea al tema publicado.** Crea un tema borrador (`--unpublished`) y sube ahí la
  plantilla `templates/product.<sufijo>.json`. Vos creás el producto en el admin, le asignás la
  plantilla desde *Plantilla de tema* y publicás cuando la aprobás.
- Las imágenes van a *Contenido → Archivos* por API, con nombre prefijado por producto e idioma.
- El checkout **nunca es el carrito de Shopify**: la landing manda a tu pasarela (Hotmart,
  impultienda, Stripe…). Los precios van escritos en la página.

## 5. Las llaves

- `APIMART_API_KEY`: variable de entorno del sistema (`setx APIMART_API_KEY "..."` en Windows ·
  `export APIMART_API_KEY=...` en tu shell) o en el `.env` de la carpeta de la skill. La skill la
  lee del entorno primero y no la guarda en ningún otro lado. `.env` está en `.gitignore`.
- Codex es opcional: si está instalado y con cuota, las imágenes salen por ahí a USD 0 y APIMART
  cubre cuando la cuota se agota (`python scripts/imagenes/generar.py --status` dice cuál está activo).
- La skill **nunca usa una llave que no sea la tuya**.

## 6. Costos

Todo lo que gasta pide confirmación con el costo estimado.

| Pieza | Costo |
|---|---|
| Imagen por APIMART (gpt-image-2) | USD 0,0085 |
| **Landing completa** (2-3 heros, 6 mockups 1:1, 10 vistazo, 1 banner) ≈ 20 imágenes | **≈ USD 0,17** |
| Testimonios (7 chats en HTML) | USD 0 |
| PDF de bienvenida | USD 0 |
| Videos de los ads (con `anunciante-supremo`) | ≈ USD 1 por tanda de 6 (voz en off) · ≈ USD 1,30 por anuncio UGC |
| Campaña de testeo en Meta | el presupuesto que fijes: USD 5-7 por conjunto por día |

## 7. Tu primer producto

1. *"modelemos <URL> para <país>"* → la skill lee la página (si bloquea, le pasás capturas), te
   hace 5 preguntas y te presenta la **autopsia** del competidor con el pliego de 3 huecos.
   **Vos aprobás.**
2. Escribe el **core offer** (15 secciones). **Vos aprobás.**
3. Te propone **3 territorios visuales**. **Vos elegís uno.** Escribe el brandbook.
4. Escribe la landing, genera las imágenes, compone los testimonios, arma el banner de checkout.
5. Produce el PDF de bienvenida y te dice qué cargar en el checkout.
6. Escribe los guiones y copys de los ads; si tenés las otras skills y el conector, produce los
   videos y monta la campaña pausada. La prendés vos.

Y de ahí: **nada más hasta que haya 3 ventas**. Los materiales del producto se producen recién
cuando el mercado votó (metodo/umbral-3-ventas.md).

## 8. Problemas frecuentes

| Síntoma | Qué es | Qué hacer |
|---|---|---|
| `not authorized` con Shopify | pasaste el dominio vanity | usar `xxxx.myshopify.com` (`scripts/shopify/dominio.py`) |
| `APIMART_API_KEY inválida (HTTP 401)` en `doctor` | la llave está mal copiada o vencida | regenerarla en apimart.ai → API Keys y volver a pegarla en `.env` |
| `No stored app authentication found` | la tienda no está autenticada para la Admin API | `shopify store auth --store ...` (abre el navegador; esperá) |
| El push dice «pushed with errors» y la plantilla no aparece | el error está arriba en la salida, no en el tail | `python scripts/shopify/verificar_plantilla.py`; casi siempre es una llave doble `{{` en un bloque |
| La página en Shopify sale sin estilos en la mitad de abajo | un `<div>` cruzó de un bloque al otro | cada bloque abre y cierra su propio `.vg-lp` |
| Imágenes deformadas | falta `img{height:auto}` | ya está en `css.liquid`; no lo saques |
| `ready 0/26` al subir imágenes | el poll no encuentra lo subido | volver a correr `subir_imagenes.py`: es idempotente y cruza por `alt` exacto |
| Una imagen reemplazada sigue mostrando la vieja | Shopify sirve el archivo anterior bajo el nombre limpio | `subir_imagenes.py --reemplazar <slot>` (borra y resube) |
| `Blocked by content policy` al generar una imagen | filtro probabilístico del generador | reintentar una vez; si repite, reformular sin partes del cuerpo ni marcas |
| Codex: `You've hit your usage limit` | cuota semanal agotada | `generar.py` salta solo a APIMART; `--status` dice cuándo vuelve |
| El PDF sale con otra tipografía | Chrome headless no bajó la fuente remota | `estilo.css` usa fuentes del sistema; no pongas Google Fonts ahí |
| `esporta.py`: «texto TAPADO por la barra del pie» | un bloque cae bajo la barra de 17 mm, o cambiaste el texto de un pie | acortar el contenido, o agregar el pie nuevo a `pies` en `bienvenida.json` |
| El contador de la landing parece roto | el scroll programático no dispara el observer en algunos paneles | sembrar la clave en `sessionStorage` y recargar |
| Meta: dos anuncios muestran la misma imagen | `image_url` en el top-level del creativo se ignora | la imagen va como `picture` dentro de `link_data` |
| Meta: el conjunto salió con WhatsApp | ubicaciones automáticas por defecto | pasar el `targeting` completo (metodo/campana-meta.md §4) |
| `Assertion failed … UV_HANDLE_CLOSING` al terminar `doctor` | Node ≥ 22 en Windows cerrando sockets | inofensivo |
