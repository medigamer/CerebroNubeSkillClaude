# Preview de los formatos de landing — brief de construcción

Sirve para rehacer o ampliar la preview. La preview muestra **cómo se ve cada formato** de
`../formatos-de-landing.md` con un producto ficticio, para que quien usa `/modelador-supremo`
elija uno junto al Gate 3. No es una landing real: no se publica.

## Archivos

```
preview-formatos/
├── preview-formatos.html     índice: los formatos lado a lado, para qué sirve cada uno, mockups
├── formato-1.html … formato-7.html   una página demo por formato, autocontenida
├── img/                      imágenes compartidas (JPG), nombres fijos de la tabla de abajo
└── largas/formato-N.jpg      captura larga de cada página en celular (390 px)
```

## Producto demo (ficticio, el mismo en todas las páginas)

- **Nombre:** Mesa Liviana · recetario digital en PDF.
- **Promesa (con número):** «300 recetas antiinflamatorias listas en 20 minutos, para desinflamarte sin pasar hambre».
- **A quién le habla:** mujer de 35 a 60 años, hinchada y cansada, sin tiempo para cocinar, harta de dietas que duran una semana.
- **Dolores:** llega la noche y no sabe qué cocinar · se hincha después de comer · termina pidiendo delivery · las dietas la dejan con hambre · cocina dos menús, uno para ella y otro para la familia.
- **Números:** 300 recetas · 6 categorías · 28 días de menú armado · 3 bonos · 7 días de garantía.
- **Categorías del contenido:** Desayunos · Almuerzos · Cenas · Snacks y postres (más Sopas y Bowls si el formato pide 6).
- **Combo (formatos 3X1 y 4X1):** Mesa Liviana (principal) + «Menú 28 días» (vale USD 17) + «Lista de compras» (USD 9) + «Postres sin culpa» (USD 12, solo en el 4X1).
- **Bonos:** «Guía de especias» (USD 9) · «Desayunos en 5 minutos» (USD 12) · «Plan 7 días anti-hinchazón» (USD 15). Se muestran tachados y «hoy gratis».
- **Precio:** USD 9,90 · ancla tachada USD 37. Garantía de 7 días. Acceso inmediato por email.
- **Botón:** «QUIERO MI MESA LIVIANA» (variantes: «Acceder ahora», «Sí, quiero mis 300 recetas»). Todos los botones llevan a `#oferta`; el botón de la oferta lleva a `#`.
- **Testimonios (ficticios):** Carla M., 36 (cara-1) · Jorge R., 51 (cara-2) · Susana P., 62 (cara-3).
- **Historia (formato con bloque narrativo):** Laura, 41, vivía hinchada y pidiendo delivery; empezó a anotar las recetas que le caían bien y en 28 días cambió la mesa de su casa.

## Sistema visual

- Paleta: oliva `#5C6B3C` · oliva oscuro `#3E4A27` · terracota `#C8643C` · crema `#F6EFE2` · crema claro `#FBF7EF` · tinta `#2B2A26` · mostaza `#E0B252`. Botón principal terracota con texto crema.
- Cada sección se distingue de la anterior: alternar crema, crema claro, oliva oscuro (texto crema) y una banda terracota o mostaza donde el formato pida un quiebre.
- Tipografía sin recursos externos: titulares `Georgia, "Times New Roman", serif` en peso 700; cuerpo `system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`.
- Columna única de **máx. 480 px**, centrada; fuera de la columna, fondo `#E9E1D0`. Pensada para celular de 390 px.

## Imágenes disponibles (`img/<nombre>.jpg`)

| Nombre | Qué muestra | Proporción |
|---|---|---|
| `mockup-principal` | Mujer en la cocina sosteniendo el libro; notebook y tablet con la tapa | 2:3 vertical |
| `portada-plana` | El libro solo sobre fondo crema | 1:1 |
| `combo-3x1` | Libro + tablet «Menú 28 días» + celular «Lista de compras», sello 3X1, cinta «+2 de regalo» | 1:1 |
| `combo-4x1` | Lo anterior + libro «Postres sin culpa», sello 4X1, cinta «+3 de regalo» | 1:1 |
| `regalo-1` · `regalo-2` · `regalo-3` | Mockup individual de Menú 28 días (fondo terracota) · Lista de compras (mostaza) · Postres sin culpa (rosa viejo) | 1:1 |
| `bono-1` · `bono-2` · `bono-3` | Guía de especias (azul petróleo) · Desayunos en 5 minutos (amarillo) · Plan 7 días anti-hinchazón (lavanda) | 1:1 |
| `plato-1` … `plato-6` | Fotos de platos: bowl de salmón · ensalada de garbanzos · sopa de calabaza · tostadas con palta · curry de verduras · avena con frutos rojos | 1:1 |
| `plato-7` … `plato-16` | Más platos, por categoría. Desayunos: 4, 6, 7 (yogur con granola), 8 (omelette) · Almuerzos: 1, 2, 9 (wrap de pollo), 10 (bowl de quinoa) · Cenas: 3, 5, 11 (pescado al horno), 12 (zapallitos rellenos) · Snacks y postres: 13 (hummus), 14 (mousse de chocolate), 15 (bolitas de dátiles), 16 (manzana asada) | 1:1 |
| `pagina-1` · `pagina-2` · `pagina-3` | El producto por dentro: receta abierta · menú de la semana en tablet · lista de compras impresa | 2:3 vertical |
| `mockup-oscuro` | Libro + tablet + celular con la tapa, sobre fondo oliva muy oscuro, sin persona (mockup principal del formato 6) | 1:1 |
| `kit-completo` | El libro con los 5 regalos alrededor (Menú 28 días, Lista de compras, Guía de especias, Desayunos en 5 minutos, Plan 7 días) | 1:1 |
| `tira-1` … `tira-6` | Tres páginas interiores lado a lado, una tira por volumen: Desayunos · Almuerzos · Cenas · Sopas · Bowls · Snacks y postres | 3:2 horizontal |
| `autora` | Retrato de la autora ficticia, Lic. Laura Benítez, nutricionista | 2:3 vertical |
| `dolor-1` · `dolor-2` · `dolor-3` | Frente a la heladera sin saber qué cocinar · hinchada en el sofá · mesada con delivery | 1:1 |
| `cara-1` · `cara-2` · `cara-3` | Fotos de perfil de los testimonios | 1:1 |
| `historia` | Madre e hija cocinando | 1:1 |
| `logro` | Mesa familiar servida | 1:1 |
| `hero-ficha` | Mujer de ~45 en la cocina mostrándole a su hija adolescente la ficha «Bowl de salmón y palta» impresa en A4, legible (hero del formato 7; con `--ref` de `ficha-almuerzos`) | 3:2 horizontal |
| `abanico-fichas` | 6 fichas de receta impresas abiertas en abanico sobre fondo crema `#F6EFE2`; adelante «Bowl de salmón y palta», «Sopa de calabaza», «Tostadas con palta» | 3:2 horizontal |
| `uso-tablet` | Mujer de ~40 cocinando con la ficha «Bowl de salmón y palta» en la tablet (generada con `--ref` de `ficha-almuerzos`) | 3:2 horizontal |
| `ficha-almuerzos` | **La ficha modelo del formato 7** (anatomía + muestra de Almuerzos): hoja plana de frente, franja oliva con código «R-027» y categoría, título, foto, columnas Ingredientes / Preparación y recuadro «TIEMPO · RINDE · REEMPLAZOS» al pie. Es la referencia (`--ref`) de las otras 5 fichas y de las fotos `hero-ficha` y `uso-tablet` | 2:3 vertical |
| `ficha-desayunos` | Ficha de muestra de Desayunos, hoja plana con el diseño de `ficha-almuerzos`: «Avena con frutos rojos» (10 min) | 2:3 vertical |
| `ficha-cenas` | Ficha de muestra de Cenas, hoja plana con el diseño de `ficha-almuerzos`: «Pescado al horno con verduras» (25 min) | 2:3 vertical |
| `ficha-sopas` | Ficha de muestra de Sopas, hoja plana con el diseño de `ficha-almuerzos`: «Sopa de calabaza y jengibre» (20 min) | 2:3 vertical |
| `ficha-bowls` | Ficha de muestra de Bowls, hoja plana con el diseño de `ficha-almuerzos`: «Bowl de quinoa y garbanzos» (15 min) | 2:3 vertical |
| `ficha-snacks` | Ficha de muestra de Snacks y postres, hoja plana con el diseño de `ficha-almuerzos`: «Bolitas de dátiles y cacao» (10 min) | 2:3 vertical |

Solo se usan nombres de esta tabla. Una imagen puede repetirse en varias páginas y en varios bloques.

## Reglas técnicas de cada `formato-N.html`

1. Un solo archivo, UTF-8, con `<meta name="viewport" content="width=device-width, initial-scale=1">`,
   CSS y JS adentro. **Ningún recurso externo** (ni fuentes, ni CDN, ni `http`): tiene que abrir sin internet.
2. **Los bloques del formato, en su orden exacto y con el contenido que el formato pide** (cantidad de
   ítems, qué lleva imagen, dónde va cada botón). Texto del formato: `../formatos-de-landing.md` § 3
   (el formato que toque) y § 4 (requisitos de diseño). Nada de bloques inventados ni salteados.
3. Cada bloque es un `<section data-bloque="N · Nombre corto del bloque">`. Con `?etiquetas=1` en la URL
   el `<body>` recibe la clase `etiquetas` y cada sección muestra arriba a la izquierda una etiqueta
   chica (fondo tinta, texto crema, 11 px) con ese texto; sin el parámetro no se ve nada.
4. Con `?captura=1`: sin animaciones ni apariciones (todo visible desde el arranque), carruseles y
   marquesinas quietos. Sin el parámetro: aparición progresiva de los ítems una sola vez
   (`IntersectionObserver`), respetando `prefers-reduced-motion`. Si el JS no corre, todo se ve.
5. Nada de alturas en `vh`. Cero scroll horizontal de la página a 390 px (los carruseles se desplazan
   dentro de su contenedor con `overflow-x:auto` y `scroll-snap`). Barras «fijas»: `position: sticky`.
6. Imágenes con `width`, `height`, `alt` y `loading="eager"`; siempre `img/<nombre>.jpg`.
7. Reglas de la skill en el texto: ningún botón ni texto visible dice «pagar», «pago» ni «compra»;
   «acceso inmediato»; nunca «24-48 h»; medios de cobro como ícono de color dibujado en SVG + nombre
   genérico («Tarjeta», «Débito», «Billetera»), sin logos reales. FAQ con `<details>`, la primera abierta.
8. Copy en español rioplatense neutro, completo y creíble (no «lorem ipsum»), escrito desde la ficha de arriba.
9. Al terminar, comprobar: (a) cada `src` de imagen está en la tabla; (b) no hay `http` en el archivo;
   (c) con Chrome sin ventana a 390 px, `document.documentElement.scrollWidth <= 390`;
   (d) la cantidad de `<section data-bloque>` coincide con los bloques del formato.
