# Imágenes de la landing — mockups, vistazo, testimonios y banner

Todo lo visual sale del brandbook §6, que trae dos prompts base. Se copian tal cual y solo se
cambia la línea `PIECE` de cada pieza. Esto es lo que mantiene a las ~20 imágenes generadas (más
los 7 testimonios en HTML) en la misma familia.

## 1. El inventario de una landing

| Slot | Formato | Cantidad | Receta |
|---|---|---|---|
| `hero_169`, `mecanismo_169` (+ `firma_169` si hay sección firma) | 16:9 · 1920×1080 | 2-3 | mockup (objeto o pantalla en un lugar real) |
| `e1_11` … `eN_11` | 1:1 · 1400×1400 | uno por entregable | mockup |
| `b1_11` … `bN_11` | 1:1 · 1400×1400 | uno por bono | mockup |
| `experta_11` | 1:1 | 0-1 | retrato (solo si hay vocera) |
| `vistazo_01_45` … `vistazo_10_45` | 4:5 · 1120×1400 | 10 | pantalla plana |
| `chat_<nombre>_916` × 7 | 9:16 · 1080×1920 | 7 | **HTML, no generador** (§4) |
| `banner_checkout` | 1738×905 | 1 | banner (§5) |

Los nombres van con prefijo `<slug>_<idioma>_` al subir; en `_targets.json` van sin prefijo.

## 2. Las dos recetas

**Mockups = fotos de objetos.** Un objeto físico (o un dispositivo con la pantalla del producto)
**apoyado** sobre una superficie real, luz de día difusa, sombra de contacto natural donde toca
la mesa. Nunca flotando, nunca con reflejo, nunca sobre degradado. Fotorrealista, grading cálido
y apenas desaturado. Sin gente, sin manos, sin texto fuera de la pantalla. (Excepción: si el
formato de landing elegido pide una persona en el mockup principal —`formatos-de-landing.md` §5—,
manda el formato.)

**Vistazo = screenshots planos.** Vista frontal, sin perspectiva, sin marco de dispositivo, sin
sombra. Si el producto es una hoja o una app, se renderiza **como la interfaz real** (grilla,
letras de columna, cursor, fila fija). Si es un PDF, como la página maquetada. Fondo del color
base de la marca, la captura con borde 1 px y el motivo de marca en la esquina.

> ⚠️ **Lo que se dibuje en el vistazo OBLIGA al producto real.** La estética no obliga; el **tipo
> de artefacto**, los **números anunciados** y la **promesa funcional** sí. Si una página muestra
> doce filas, el producto trae doce. Si muestra un contador, el producto lo tiene. Es lo que
> permite vender antes de producir sin mentir.

**El texto dentro de las imágenes va en el idioma del mercado**, se dicta **letra por letra** en
el prompt (`LANGUAGE RULE: every visible word must be CORRECT <IDIOMA>, written EXACTLY as given`)
y **se proofrea pieza por pieza**: es donde el generador se equivoca. Diacríticas y nombres de
entregables partidos en dos líneas dentro del prompt son los dos pozos habituales.

## 3. Generar

```
_landing/prompts/
├── _style.txt              el estilo compartido (paleta, tipografía, reglas duras, LANGUAGE RULE) — se antepone a cada prompt
├── _targets.json           { "hero_169": "<ruta absoluta del PNG>", ... }
└── <slot>.txt              cada prompt = _style + la receta + THE PIECE
```
Moldes en `plantillas/prompts/`. Después:
```
python scripts/imagenes/generar.py --targets "<producto>/_landing/prompts/_targets.json" --all
python scripts/imagenes/generar.py --targets ... --missing        # solo las que faltan
python scripts/imagenes/normalizar.py --targets ... --fondo <hex del fondo base>   # SIEMPRE antes de subir
python scripts/imagenes/normalizar.py --dir "<_landing/img>" --fondo <hex> --web "<_landing/img_web>"   # + livianas para la vía HTML
```
- `generar.py` usa **Codex** (suscripción, USD 0) si está instalado y con cuota, y salta solo a
  **APIMART** (`gpt-image-2`, ≈ USD 0,0085 por imagen) cuando la cuota se agota; ambos carriles
  usan el mismo modelo, la imagen no cambia de calidad. `--status` dice qué carril está activo.
  Pide confirmación con el costo estimado antes de una tanda por APIMART.
- El tamaño lo deduce del prompt (4:5, 9:16, vertical → 1024×1536 · 16:9, horizontal → 1536×1024 ·
  nada → 1024×1024). `--size` lo fuerza.
- **Los prompts se escriben con la herramienta Write, en UTF-8, nunca con un heredoc de bash**: el
  heredoc rompe las diacríticas y lo que sale mal en el prompt sale mal en la imagen.
- `normalizar.py` aplana el canal alfa contra el color de fondo de la marca (un PNG con alfa
  aplanado contra blanco deja un borde sucio sobre crema) y fija la medida exacta por sufijo.
  `--web` además exporta versiones livianas para la vía HTML.
- **La segunda pasada es una ruleta.** Si una imagen salió casi bien, se guarda antes de
  reintentar; el reintento puede salir peor.
- **Mirar cada imagen antes de asignarla.** El slot lo dice el nombre, pero el contenido lo
  confirma el ojo: hero, entregable 1, bono 2. Una imagen «correcta» con el nombre partido o el
  número equivocado pasa todos los scripts.

Sin Codex ni APIMART: se entregan los prompts en `_landing/prompts/` y la persona los pega en el
generador que tenga (ChatGPT, Midjourney…). Después `normalizar.py` sobre lo que baje.

## 4. Testimonios: se componen en HTML

Qué se puede poner en ellos lo dice la regla única de SKILL.md, Fase 5 («Testimonios y urgencia»).

Siete capturas de WhatsApp, 941×1672, con **`plantillas/testimonios/render_chats.py`**: HTML →
Chrome headless → PNG. Por qué HTML y no el generador: es tipografía plana; sale con todas las
diacríticas, el tamaño es exacto, es gratis, y **conserva los errores de tipeo a propósito** que
el generador corrige solo.

Las conversaciones van en `chats.py` (molde `chats.example.py`): nombre, estado, hora de la barra,
batería, avatar y los mensajes con su hora. Reglas de contenido en `copy-de-landing.md` §10:
peloteo, una objeción por chat, arranque y largo distintos en cada una, horas distintas. Los
avatares son fotos de gente común (`assets_chat/avatar1.png`…); si no hay, el script dibuja un
círculo con la inicial. El rótulo de fecha («HOY») y el placeholder del campo («Mensaje») van en
el idioma del mercado y se pasan por parámetro: **grepear el script, no solo los chats**, al
cambiar de idioma.

## 5. El banner de checkout

**1738 × 905 px. Es un entregable de la Fase 5, no un extra.** Se olvidó en dos lanzamientos
seguidos porque «la landing ya estaba»: sin banner, lo primero que ve el comprador en el checkout
es un espacio vacío.

**Método completo: `metodo/banner-de-checkout.md`** (casos, insumos, layout zona por zona, moldes
de prompt, revisión, corrección, medida final y verificación en vivo). Resumen: es **foto**, no
diseño plano — la experta con su misma cara (`--ref` con su foto), los entregables como objetos
físicos con contenido visible, el texto dictado zona por zona en el idioma del mercado, el precio
sobre el acento de valor (el único elemento de ese color). Molde de prompt:
`plantillas/prompts/banner_checkout.txt`. Si ya existe un banner bueno de otro producto o idioma,
va como primera `--ref` y sale casi perfecto en una pasada.

```
python scripts/imagenes/generar.py --prompt-file _landing/prompts/banner_checkout.txt \
  --out _landing/img/banner_checkout.png --size 1792x928 --ref experta.png --ref mockup.png
```

Sin llave de APIMART (solo Codex): Codex no recibe referencias, así que el banner se genera a mano
pegando el prompt y las imágenes en el generador que tengas (ChatGPT u otro con referencias), o se
carga la llave (el banner cuesta USD 0,02-0,06).

**Proofread obligatorio**: es la pieza con más texto de todo el set. Va a `checkout/` de la
carpeta del producto. **No se sube a Shopify ni se cablea**: lo carga el usuario al armar el
checkout (Hotmart: *Checkout Builder → fila superior → Imagen → tamaño Completo*, en móvil y en PC).

## 6. Reparto a la carpeta del producto

`_landing/img/` es la carpeta interna del pipeline. Al terminar, las imágenes se **copian** con
nombres legibles a `Mockups/` (heros + entregables + bonos), `Vistazo de producto/`,
`Testimonios/` y `checkout/`. Lo que el usuario tiene que agarrar no se sepulta en una subcarpeta
de build.
