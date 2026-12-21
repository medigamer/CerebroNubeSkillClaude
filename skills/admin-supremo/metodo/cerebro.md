# El cerebro del alumno — qué se lee y qué se guarda

La mayoría de los alumnos tiene un **cerebro** (segundo cerebro en Markdown, patrón LLM Wiki)
con la misma estructura que el de la academia. La skill lo detecta, lo usa como contexto y le
ofrece guardar ahí lo que produce. **Nunca escribe en el cerebro sin que el alumno diga que sí.**

## Cómo se detecta

Un cerebro es una carpeta con **`CLAUDE.md` + `index.md` + `log.md` + `wiki/`**, y dentro de
`wiki/` al menos `productos/`. Buscar, en este orden:
1. la carpeta de trabajo actual y sus padres (hasta 3 niveles);
2. `cerebro_ruta` en `admin-supremo.json`, si ya se guardó;
3. si no aparece, preguntar en el onboarding: *"¿Tenés un cerebro (la carpeta con `wiki/`,
   `index.md` y `log.md`)? ¿Dónde está?"* — y guardar la ruta. Si no tiene, se sigue sin él.

Estructura esperada (la de la academia):
```
<cerebro>/
├── CLAUDE.md · index.md · log.md
└── wiki/
    ├── productos/<slug>/<slug>.md   # frontmatter: nombre, precio, mercado_origen, idiomas, estado
    ├── productos/<slug>/oferta.md · avatar.md · anuncios.md · idiomas.md
    ├── estrategias/ · nichos/ · angulos/ · analisis/
```

## Qué se lee (antes de analizar o montar)

| Para | Se lee | Qué aporta |
|---|---|---|
| Config inicial | `wiki/productos/<slug>/<slug>.md` (frontmatter) | **precio**, mercado, idiomas — se proponen como valores por defecto del onboarding en vez de preguntarlos |
| Analizar | `wiki/productos/<slug>/anuncios.md` | qué grupo es cada campaña, qué ángulo tiene cada `ADn Gn`, qué ya se apagó o escaló antes |
| Montar | `anuncios.md` + `oferta.md` | ángulos ya quemados (no repetir), promesa y precio para escribir copys, URL de la landing si está anotada |
| Escalar | `anuncios.md` | cuál fue el ganador y su post ID si quedó registrado |

Se identifica el producto por el **prefijo de la campaña** (`PRODUCTO PAÍS | GN | …`) contra los
`nombre`/`slug` de `wiki/productos/`. Si no cierra, preguntar cuál es.

## Qué se ofrece guardar (al terminar, con una sola pregunta)

*"¿Guardo esto en tu cerebro?"* — y si dice que sí, **todo junto**:

1. **El informe del análisis** como página `wiki/analisis/<slug>-<GN>-<AAAA-MM-DD>.md`
   (el bloque 0 a 6 tal cual, con frontmatter `titulo`, `slug`, `fecha`, `campana`).
2. **La tabla del grupo en `wiki/productos/<slug>/anuncios.md`**: una fila por conjunto con
   estado del día (OFF / TRAMO $X / MANTENER / CANDIDATO…) y fecha. Si no existe la sección del
   grupo, se crea `## Grupo N (<fecha de lanzamiento>)`.
3. **Al montar una campaña**: en `anuncios.md` la tabla del grupo nuevo (conjunto, creativo,
   copy, título, ángulo) y los IDs de campaña/conjuntos/anuncios; en `idiomas.md` el mercado si
   es nuevo.
4. **Una línea en `log.md`**, append al final, con el formato del cerebro:
   `## [AAAA-MM-DD] analisis | <PRODUCTO PAÍS GN> — <resumen de una línea>` o
   `## [AAAA-MM-DD] campaña | <PRODUCTO PAÍS GN> — montada (N conjuntos, $X/día)`.
5. Si `index.md` lista las páginas de `wiki/analisis/`, agregar la línea de la página nueva.

## Reglas al escribir en un cerebro ajeno

- **Solo append o edición mínima.** Nunca reescribir una página entera; nunca borrar.
- **Escribir a un temporal y renombrar** (o con la herramienta de escritura), nunca abrir el
  archivo en modo escritura para reemplazarlo: si falla a mitad queda en 0 bytes y el cerebro no
  tiene git.
- Respetar el idioma y las convenciones del `CLAUDE.md` del alumno si difieren de estas.
- Media (videos, imágenes) nunca se copia al cerebro: solo rutas.
- Si el alumno dice que no, no insistir en esa sesión.
