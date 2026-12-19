---
name: banner-checkout
description: Crea, traduce o corrige el banner superior de una página de checkout/pago (Hotmart u otra plataforma que acepte una imagen arriba del formulario) con un generador de imágenes por IA, en cualquier idioma y moneda. Usala cuando pidan "banner de checkout", "banner de pago", "imagen del checkout", traducir el banner a otro idioma/país, o rehacer un banner que se ve improvisado. No es para banners de landing, anuncios ni piezas armadas en HTML.
---

# Banner de checkout

Metodología completa y fuente de verdad: [references/metodologia.md](references/metodologia.md).
Leela entera antes del primer banner de la sesión. Esto es el recorrido operativo.

**Presupuesto:** 2 a 4 imágenes, tope 6. **Tiempo:** 10 a 15 min.

## Reglas que no se negocian (resumen)

- Lo hace un **generador de imágenes**, nunca HTML ni plantillas planas.
- Colores, tono de foto y prohibiciones salen del **manual de marca**, no de la maqueta.
- La experta aparece con **la misma cara que en la landing** (su foto va de referencia). Sin experta:
  una persona del público objetivo. Para usar la foto de una persona real hace falta su permiso.
- Entregables como **objetos físicos con contenido visible**. Nada de hojas en blanco.
- Todo el texto en el **idioma del mercado**, exacto, con diacríticas.
- **Sin parches locales** sobre el texto: se corrige con otra pasada del generador.
- Medida final **1738 × 905** (o la que pida la plataforma), reescalando sin recortar.
- **Cada palabra se revisa** antes de publicar.

## Flujo

1. **Elegir el caso** (§1).
   - **A · Traducción:** referencia = el banner **publicado hoy**, a tamaño original (no la miniatura).
     Nunca pedir «más simple».
   - **B · Producto nuevo:** referencia = maqueta de layout + foto de la experta + mockups.
     Sin maqueta: adaptá el molde B como indica §1 (quitar el párrafo de la referencia de layout).
2. **Juntar insumos ANTES de generar** (§2): hex de la marca (HEX 1-5, TEXT, VALUE ACCENT, fondo
   exterior), promesa en 2 líneas, 4-5 ítems, precio + ancla + días de garantía, foto de la experta,
   tapas en el idioma del mercado. Si falta algo, pedíselo al usuario; no lo inventes.
   - Confirmá los **días de garantía reales de la plataforma** desde ya (error típico: 7 vs 30).
3. **Escribir el prompt** partiendo del molde:
   [templates/prompt_caso_B.txt](templates/prompt_caso_B.txt) o
   [templates/prompt_caso_A.txt](templates/prompt_caso_A.txt).
   - Guardarlo como archivo **UTF-8** en `checkout/_prompts/` y mandarlo desde el archivo.
   - Nombrar las **letras difíciles** del idioma en el prompt inicial.
   - Prompt en inglés; los textos del banner, en el idioma del mercado, entre comillas.
4. **Generar 2 variantes a la vez**, apaisadas, lo más cerca posible de 1,92:1 (p. ej. 1792 × 928).
   Si el generador es asíncrono y se corta la espera, **consultá el mismo trabajo**: no lo reenvíes.
5. **Revisar** (§6) cada variante contra el texto esperado, zona por zona: palabras y diacríticas,
   ninguna palabra en otro idioma, cara, anatomía (contá manos, dedos y brazos), nada en blanco,
   precio y ancla. Juzgá a ~800 px de ancho y a ~375 px (titular y precio legibles).
   Si podés lanzar un subagente, que la revisión la haga un **revisor aparte** con las imágenes, el
   texto esperado y la foto de la experta, y que devuelva una tabla.
6. **Corregir** (§7): guardá copia de la mejor variante; pasada con esa variante como **única**
   referencia: «Reproduce it IDENTICAL with ONLY these corrections: …», con cada error ubicado y
   deletreado. Si un error vuelve dos veces, reformulá esa línea. Texto chico de objetos ilegible:
   «fine printed text, deliberately illegible» (nunca titular, lista ni precio). Tope 3-4 pasadas.
7. **Medida final y prueba del círculo** (§8):
   ```bash
   python3 scripts/medida_final.py variante.png <producto>/<idioma>/checkout/banner_checkout_<país>.png
   ```
   El script reescala sin recortar y rechaza (código 2) si el círculo queda fuera de 0,95-1,05.
   Igual medí un círculo real del banner (un check, un sello).
8. **Guardar** (§9): final en `<producto>/<idioma>/checkout/banner_checkout_<país>.png`; prompts,
   variantes y correcciones en `checkout/_prompts/`; un banner reemplazado pasa a `_prompts/` con
   sufijo `_v1` (no se borra).
9. **Cargar y verificar en vivo** (§10-11): en celular **y** computadora; un banner por moneda si
   muestra precio. Ventana sin sesión, a 375 y 1366 px: carga el nuevo, precio = formulario, garantía
   = la real, nada cortado, misma experta que la landing.

Cerrá con la **lista corta de control** del final de la metodología, marcando cada punto.
