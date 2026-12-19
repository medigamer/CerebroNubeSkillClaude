# El cerebro del usuario — qué se lee y qué se guarda

Muchos usuarios tienen un **cerebro** (segundo cerebro en Markdown, patrón LLM Wiki). La skill lo
detecta, lo usa como contexto y guarda ahí lo que produce. **Nunca escribe en el cerebro sin que
el usuario diga que sí** la primera vez; después, al cerrar cada producto, lo hace como parte
del flujo.

## Cómo se detecta

Un cerebro es una carpeta con **`CLAUDE.md` + `index.md` + `log.md` + `wiki/`**, y dentro de
`wiki/` al menos `productos/`. Buscar, en este orden:
1. la carpeta de trabajo actual y sus padres (hasta 3 niveles);
2. `cerebro_ruta` en `modelador-supremo.json`, si ya se guardó;
3. si no aparece, preguntar en el onboarding y guardar la ruta. Si no tiene, se sigue sin él y
   todo va a `NOTAS.md` en la carpeta del producto.

Estructura esperada:
```
<cerebro>/
├── CLAUDE.md · index.md · log.md
├── cazas/descartados.md              (opcional: lista negra de anunciantes/ofertas)
└── wiki/
    ├── productos/<slug>/<slug>.md    # frontmatter: nombre, slug, estado, nicho, mercado_origen, idiomas, precio
    ├── productos/<slug>/oferta.md · avatar.md · anuncios.md · idiomas.md
    ├── nichos/ · angulos/ · estrategias/ · analisis/
    └── traducciones/traducciones.md  # matriz producto × idioma
```

Si el `CLAUDE.md` del usuario define otras convenciones, **mandan las suyas**.

## Qué se lee (Fase 0, antes de la primera pregunta)

| Para | Se lee | Qué aporta |
|---|---|---|
| No re-modelar un muerto | `cazas/descartados.md` | si el anunciante, la oferta o el nicho ya fueron descartados y por qué |
| Avatar | `wiki/productos/*/avatar.md` del mismo nicho | insumo para la Fase 2, no competencia |
| Ángulos | `wiki/angulos/` | hooks que ya funcionaron en ese nicho |
| Mercados ocupados | `wiki/traducciones/traducciones.md` | elegir un destino con hueco |
| Precio | frontmatter de un producto parecido | proponer el stack desde ahí |

Reportar lo encontrado en **tres líneas** antes de preguntar nada.

## Qué se guarda (al cerrar)

1. `wiki/productos/<slug>/<slug>.md` con frontmatter:
   ```yaml
   ---
   nombre: "<Producto>"
   slug: <slug>
   estado: Testeando
   nicho: <slug-nicho>
   mercado_origen: <it|fr|...>
   idiomas: [<it>]
   precio: "15,90 €"
   ruta_disco: "<carpeta del producto>"
   actualizado: AAAA-MM-DD
   ---
   ```
2. `oferta.md` — el core offer resumido **y la tabla de la autopsia con el pliego**: es lo que
   explica por qué la oferta es como es, y lo que se relee cuando el mercado no compra.
3. `avatar.md` — el perfil de la sección 5 del core offer, con frustraciones y objeciones.
4. `anuncios.md` — tabla del Grupo 1: `ADn G1`, ángulo (y el eje del pliego que lo originó),
   hook, ruta del `.mp4`, IDs de campaña/conjunto/anuncio si se montó.
5. `idiomas.md` — una fila por mercado con landing, checkout, banner, bienvenida, ads, y
   **Entregables: ⏸️ a las 3 ventas**.
6. `wiki/nichos/<nicho>.md` — sección «Competencia» con el competidor autopsiado (puntaje
   global, cuadrante, fecha).
7. `wiki/angulos/<slug-angulo>.md` — un archivo por ángulo nuevo, sin prefijo, con el eje que lo
   originó.
8. `index.md` — la línea del producto nuevo. `log.md` — append:
   `## [AAAA-MM-DD] modelado | <Producto> <país> — lanzado`.

## Reglas al escribir en un cerebro ajeno

- **Solo append o edición mínima.** Nunca reescribir una página entera; nunca borrar.
- **Escribir a un temporal y renombrar**, o con la herramienta Write. Nunca abrir el archivo en
  modo escritura para reemplazarlo: si falla a mitad queda en 0 bytes y el cerebro no tiene git.
- Media (videos, imágenes, PDFs) nunca se copia al cerebro: solo rutas absolutas con link markdown.
- Slugs en `kebab-case` sin acentos.
