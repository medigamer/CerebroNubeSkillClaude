# Plantilla de carpeta de producto

Por cada producto nuevo: **copiá esta carpeta entera** y renombrala con el nombre del
producto (en mayúsculas o como quieras, ej. `KIT DE REPOSTERÍA`). Después llenás lo
que tengas — no hace falta completar todo para ingerir: el cerebro tolera huecos y
los marca.

## Qué va en cada carpeta

| Carpeta / archivo | Qué va |
|---|---|
| `<Producto> CORE OFFER.txt` | La oferta completa: promesa, big idea, avatar, entregables con precios, bonos, precio final, garantía. **El archivo más importante.** |
| `<Producto> BRANDING.txt` | Identidad visual y tono: paleta, tipografías, marca-persona, recurso visual firma. |
| `ADS/Grupo N/AD N/` | Una carpeta por anuncio: `Guión y copy.txt` (el texto, ORO) + el video/audio renderizado. |
| `ADS/Grupo N/ADS REFE/` | Anuncios de la competencia que usaste de referencia (videos + sus copys). |
| `Mockups/` | Imágenes del producto (portadas, mockups 3D). |
| `Testimonios/` | Capturas/imágenes de testimonios. |
| `Vistazo de producto/` | Imágenes de páginas internas del producto (lo que muestra la landing). |
| `Entregables/` | Los PDFs del producto terminado. |
| `BONOS/` | Los PDFs de los bonos. |
| `Order bumps y upsells/` | Una subcarpeta por ítem del checkout, con su `Info.txt` y su mockup. |
| `IDIOMAS/<Idioma>/` | Las traducciones: cada idioma replica esta misma estructura adentro. |

## Cómo se ingiere

Con el cerebro abierto en Claude Code:

```
ingerí el producto <NOMBRE DE LA CARPETA>
```

Claude lee los textos, referencia la media por ruta, y crea la ficha en la wiki.
Mirá `Productos\HUERTA EN CASA\` como ejemplo de una carpeta fuente ya llena.
