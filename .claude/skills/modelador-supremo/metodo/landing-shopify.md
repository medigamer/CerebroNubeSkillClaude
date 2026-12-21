# Publicar la landing — en Shopify, o en HTML para cualquier constructor

El eslabón que cierra la cadena: el copy y los ads no venden nada hasta que la página existe.
Este es el procedimiento completo, con los pozos donde ya se cayó alguien.

**Antes de la primera línea:** el core offer y el brandbook aprobados (Gates 2 y 3), y las tres
respuestas que cambian el HTML: **URL de checkout**, **precio y moneda**, y si hay **experta**.
Si falta la URL, se avanza con `href="#"` y un comentario `>>> PENDIENTE <<<`, dicho explícito.

---

## 0. Anatomía de una landing (los dos modos comparten esto)

La página son **tres bloques de texto** que se escriben en `_landing/blocks/` de la carpeta del
producto, a partir de las plantillas de `plantillas/landing/`:

| Bloque | Archivo | Tamaño típico | Qué es |
|---|---|---|---|
| 1 | `css.liquid` | ~18 KB | Solo CSS, scopeado bajo `.vg-lp`. La paleta y las fuentes salen del brandbook §1-2. |
| 2 | `bloque-1.liquid` | ~18 KB | hero · dolores · beneficios · solución · [firma] · 3 pasos · entregables · vistazo · bonos |
| 3 | `bloque-2.liquid` | ~16 KB | testimonios · oferta (+contador) · reviews · garantía · FAQ · CTA final · legales · script del timer |

Reglas de los bloques:
- **Cada bloque abre y cierra su propio `<div class="vg-lp">`.** En Shopify el tema envuelve
  cada Custom Liquid en su propio wrapper y el parser cierra el div a la fuerza al final del
  bloque: un contenedor que cruza de un bloque a otro deja el siguiente sin un solo estilo
  (imágenes gigantes, cero diseño). En el preview local concatenado NO se reproduce.
- **Ni una llave doble `{{` o `{%` dentro de un bloque, ni siquiera en un comentario HTML.**
  Shopify parsea el Custom Liquid como Liquid antes que como HTML y el push muere con
  «Liquid syntax error». Los tokens de imagen son `src="PENDING::<slot>"`, sin llaves.
- **`.vg-lp img{max-width:100%;display:block;height:auto}`** es obligatorio: los `width`/`height`
  reservan layout, pero un alto explícito hace que el navegador ignore `aspect-ratio` y deforma
  los cuatro formatos.
- **Cada bloque por debajo de 50 KB.** Mobile-first. Sin JS salvo el contador. Sin barra sticky.
- **El contador** de 15 minutos vive en `sessionStorage` con **una clave única por producto ×
  idioma** (`<slug>_<idioma>_deadline`). Dos productos en la misma tienda con la misma clave
  chocan: el visitante que vio uno entra al otro con el contador vencido.
- **Carruseles** (vistazo 4:5, testimonios 9:16): las tarjetas van **duplicadas (COPIA A + COPIA
  B)** para que el loop no corte; la copia B con `aria-hidden="true"` y `alt=""`.
- Los CTA de compra (sección de oferta y CTA final) apuntan al checkout externo; los anteriores,
  al ancla `#vg-oferta`. El molde trae 14 secciones de venta + firma y experta opcionales + legales
  (17 bloques numerados); el orden validado no se toca.
- **Nombres de imagen parlantes y prefijados** por producto e idioma (`<slug>_<idioma>_hero_169`,
  `..._e1_11`, `..._vistazo_03_45`, `..._chat_ana_916`). El sufijo dice el formato y es lo que usan
  `normalizar.py` y `cablear.py` para elegir medida y ancho.

`python scripts/landing/preview.py <carpeta _landing>` concatena CSS + bloques en
`_landing/preview.html` para iterar copy y precios sin tocar nada. Sirve para las dos vías.

---

## A. Vía Shopify

### A.1. Autenticar y bajar el tema (una vez por tienda)

- **Dominio permanente** `xxxx.myshopify.com`, nunca el vanity. `python scripts/shopify/dominio.py
  https://mitienda.com` lo saca del HTML del storefront.
- `shopify store auth --store <dominio> --scopes read_themes,write_themes,read_files,write_files,read_products`
  abre el navegador y **espera** al usuario: en segundo plano, sin timeout. `theme pull/push` andan
  con credenciales de tema, pero la Admin API (subir imágenes) **no** sin este paso.
- `python scripts/shopify/temas.py --tienda <dominio>` → lista los temas con su ID y cuál está
  `[live]`. Guardar el ID del publicado en la config.
- **Nunca correr un comando de Shopify sin `--store` explícito.**
- Bajar el tema a **su propia carpeta** (no dentro del producto ni del cerebro), y `git init` +
  commit inicial: es la red de seguridad.
  ```
  shopify theme pull --store <dominio> --theme <id> --path "<carpeta del tema>"
  ```
  `theme pull/push/dev` solo funcionan parados en una carpeta que SEA un tema (`layout/`,
  `sections/`, `templates/`, `config/`).

### A.2. Crear el tema borrador (donde se publica)

**Nunca se pushea al tema publicado.** La plantilla va a un tema borrador que el usuario revisa y
publica desde el admin:
```
shopify theme push --store <dominio> --path "<carpeta del tema>" --unpublished --theme "<Marca> - borrador" --json
```
Guardar el ID que devuelve en `shopify_tema_borrador_id`. Si el usuario ya tiene un tema de
trabajo y prefiere ese, `--only` + `--nodelete` hacen el push aditivo (solo agrega la plantilla,
no pisa nada); al tema **live** exige `--allow-live` y `--force`, y solo con pedido explícito.

### A.3. Subir las imágenes a Files

```
python scripts/shopify/subir_imagenes.py --tienda <dominio> --dir "<producto>/_landing/img" --prefijo <slug>_<idioma>_ --mapa "<producto>/_landing/cdn_map.json"
```
Flujo `stagedUploadsCreate → curl -F (parámetros primero, file al FINAL) → fileCreate → poll hasta
READY`. Es **idempotente**: lista primero lo que ya está en Files (por `CREATED_AT` descendente,
cruzando por `alt` exacto) y sube solo lo que falta. Reintentar tras un corte de red no duplica.

Pozos que el script ya esquiva:
- **Subir por el admin no sirve:** si existe un archivo con ese nombre, Shopify le agrega un UUID y
  el nombre limpio **sigue devolviendo 200 sirviendo el archivo viejo**. Nunca cablear URLs a mano:
  siempre desde el mapa que devuelve la API.
- La búsqueda `alt:<prefijo>*` no funciona (devuelve los primeros 100 archivos de la tienda).
- Nombres con comas rompen `curl -F`. `normalizar.py` renombra.
- **Las URLs del CDN son por tienda.** Mover una landing de tienda = resubir las imágenes.
- Para **reemplazar** una imagen ya publicada: `fileDelete` primero, sacar el slot del mapa, y
  recién ahí resubir (`--reemplazar <slot>`).

### A.4. Cablear y ensamblar

```
python scripts/landing/cablear.py "<producto>/_landing" --checkout "<URL de checkout>"   # PENDING::slot → URL del CDN con &width= por formato, [[URL_CHECKOUT]] → la URL → _landing/cableado/
python scripts/shopify/ensamblar.py --tema "<carpeta del tema>" --molde templates/product.<existente>.json --sufijo <slug>-<idioma> --blocks "<producto>/_landing/cableado"
```
`cablear.py` **no tolera faltantes**: un `PENDING::` que llega a Shopify es una imagen rota en
producción. Los CTA de compra llevan el marcador `[[URL_CHECKOUT]]`; `--checkout` lo reemplaza y
`ensamblar.py` se niega a escribir si queda (salvo `--permitir-pendiente`, dicho en el chat). Agrega `&width=` (1400 para 16:9, 700 para 1:1, 480 para 4:5, 440 para 9:16): el CDN
sirve la versión redimensionada y en WebP; sin eso son 26 PNG de 1,5 MB y la conversión en 4G se
muere.

`ensamblar.py` escribe `templates/product.<sufijo>.json` tomando como **molde una plantilla que ya
vive en ese tema** (copia sus secciones `main` y `recos` deshabilitadas, para no inventar settings)
y agrega los 3 Custom Liquid. El JSON de Shopify puede arrancar con un comentario `/* */`: el
script lo stripea y abre con `utf-8-sig`.

### A.5. Previsualizar

1. `_landing/preview.html` (CSS + bloques concatenados): para iterar. **No reproduce** el pozo del
   div cruzado.
2. `shopify theme dev --store <dominio> --path "<carpeta del tema>"` →
   `http://127.0.0.1:9292/products/<handle>?view=<sufijo>`: **el `?view=` renderiza cualquier
   producto con la plantilla que le pidas**, sin asignarla. Se recarga sola. El proceso no muere al
   cortar la tarea de fondo: matarlo por PID (`netstat -ano | findstr 9292` en Windows,
`lsof -i :9292` en macOS/Linux).
3. Tema borrador + link de preview de Shopify: para el visto bueno final.

**La verificación final es SIEMPRE contra la página viva en Shopify**, no contra el preview: render
headless de la URL, hero completo sin scroll en 375×812, sin scroll horizontal, imágenes en los
cuatro formatos sin deformar, contador corriendo (sembrar la clave en `sessionStorage` y recargar:
el scroll programático no dispara observers en algunos paneles y parece roto sin estarlo).

### A.6. Publicar

```
shopify theme push --store <dominio> --path "<carpeta del tema>" --theme <id borrador> --only "templates/product.<sufijo>.json" --nodelete
```
Verificar por API que el archivo llegó: `python scripts/shopify/verificar_plantilla.py --tienda
<dominio> --tema <id> --archivo templates/product.<sufijo>.json`. **El error del push no sale en el
`tail`**: imprime el detalle arriba y cierra con un warning genérico; con `--only`, el archivo
simplemente no aparece. Capturar la salida entera.

**Reparto de trabajo:** el usuario crea el producto en el admin (con handle en el idioma destino),
asigna la plantilla desde *Plantilla de tema* en la página del producto, y publica el tema
borrador cuando lo aprueba. La skill crea la plantilla y la sube.

**Tracking:** si el usuario usa Hotmart con un tracker (Utmify u otro), los parámetros `utm_*`,
`xcod`, `sck`, `fbclid` de la URL tienen que reenviarse a los links de `pay.hotmart.com`. Eso vive
en `layout/theme.liquid`, no en la plantilla; preguntar si ya lo tiene antes de tocar nada.

---

## B. Vía HTML (cualquier constructor)

Cuando `constructor` no es Shopify, se entrega una carpeta que la persona pega en su constructor:

```
<producto>/landing/
├── index.html      la página entera (CSS + los dos bloques), para previsualizar y para constructores que aceptan HTML completo
├── landing.css     el CSS solo (bloque 1 sin <style>)
├── seccion-01-hero.html … seccion-17-legales.html   cada bloque por separado (las 14 secciones de venta + firma y experta opcionales + legales), para constructores por bloques (Elementor, Webflow, Wix, Systeme, Hotmart Pages…)
├── img/            las imágenes con nombre parlante, ya normalizadas
└── INSTRUCCIONES.md
```

`python scripts/landing/exportar_html.py "<producto>/_landing" --out "<producto>/landing"`
genera todo: reemplaza `PENDING::<slot>` por `img/<slot>.png`, parte el HTML por `<!-- ==== N.`
en secciones sueltas, y escribe `INSTRUCCIONES.md` con: dónde pegar el CSS (un bloque de «CSS
personalizado» o un `<style>` en el head), cómo subir las imágenes al gestor de medios del
constructor y reemplazar las rutas `img/…`, que el contador es un script y algunos constructores
lo bloquean (en ese caso se saca el bloque del timer y la urgencia queda solo en el copy), y la
lista de los tres CTA con la URL de checkout para verificarlos.

Las mismas reglas de copy, estructura y ratios valen. Lo único que no existe es el CDN: las
imágenes viajan como archivos y **pesan**; `normalizar.py --targets ... --web "<producto>/_landing/img_web"`
las deja en JPEG del ancho de render (1400 / 700 / 480 / 440 px) y `exportar_html.py` prefiere
esas, para que la página cargue en 4G.

---

## Checklist de cierre (las dos vías)

- [ ] Los tres bloques abren y cierran su propio `.vg-lp`; cero `{{` adentro
- [ ] Cero `PENDING::` y cero `src=""`
- [ ] Precio y value stack coherentes en los dos bloques de precio; suma exacta al ancla
- [ ] Clave del contador propia de este producto × idioma
- [ ] Los CTA de compra al checkout correcto, sin `[[URL_CHECKOUT]]` (o `>>> PENDIENTE <<<` dicho)
- [ ] Hero entra completo sin scroll en 375×812; sin scroll horizontal en móvil ni escritorio
- [ ] Verificado **en la página en vivo** (Shopify) o en `index.html` abierto en el navegador (HTML)
- [ ] Plantilla verificada en el tema por API (Shopify)
- [ ] `theme dev` bajado y puerto libre
- [ ] 🎯 Banner de checkout en `checkout/` de la carpeta del producto
- [ ] 🎯 Imágenes copiadas a `Mockups/`, `Vistazo de producto/`, `Testimonios/` con nombres legibles
- [ ] Registrado en el cerebro o en `NOTAS.md`
