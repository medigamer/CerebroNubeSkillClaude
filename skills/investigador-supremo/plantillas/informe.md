# El informe — forma fija

Archivo: `<informes_dir>/campanas-activas-<YYYY-MM-DD>.md` (frontmatter `titulo`, `slug`, `fecha`, `tipo: analisis`).
En el chat va solo el bloque 0, la tabla del bloque 3 (o su resumen si son más de 15 filas) y la pregunta del OK.
Segunda persona, frases cortas, sin exclamaciones, sin reiterar reglas. **Ningún número inventado.**

## 0. Una línea
*«Vivo 7 d + hoy: USD <gasto> → <ingreso real> (<ROAS>). Apagable: <n> conjuntos + <m> campañas, USD <gasto> → <ingreso> (<ROAS>), libera <x>/día.»*

## Método (3-5 líneas)
Fecha y **hora del corte** (y qué implica para «hoy») · cuentas leídas (y cuáles no) · fuentes de ventas y ventanas ·
qué se leyó con el píxel · dónde quedaron los volcados.

## 1. El total
Tabla: lo vivo · a nivel campaña · lo que se propone apagar · lo que queda — gasto, ingreso real, ROAS. Presupuesto liberado por día.

## 2. Por producto × mercado (activos)
Tabla ordenada por gasto: producto · mercado · gasto 8 d · ventas · ROAS · base · 3 d · lectura (OK / BASE SOLA /
EN EL CORTE / DESCARTAR / día N). Los de día 1-2 van agrupados en una fila.

## 3. A APAGAR (lo que entra en el OK)
Conjuntos: cuenta · conjunto · campaña · gasto 8 d · ventas · ROAS · por qué (una línea, con «racha por real/campaña/px»
cuando aplica) · id. Debajo, las campañas (CBO o vacías) con presupuesto e id. Lo discrecional (regla justa, p. ej. 1,88
que no es la base) va marcado como tal.

## 3 bis. FUERA DEL OK
Lo que el script propuso y no entra: *confirmar en la tienda* sin segunda pasada, y lo que decidiste no proponer, con el
número que lo sostiene.

## 4. EN OBSERVACIÓN (sentencia escrita)
Conjunto · números · serie de los últimos 3 días y con qué se leyó · «sin venta el <fecha> → off».

## 5. Productos: descartar / base sola / en el corte
Una línea por producto con los tres números (7 d · base · 3 d) y la acción (apagar G·, marcar descartado en <sistema>, no renovar).

## 6. CBO madre
Tabla: madre (cuenta) · arranque · presupuesto · ROAS desde el arranque · 3 d · ayer · hoy · ventas del conjunto · acción
(NO TOCAR / SUBIR 30 % → X / MANTENER / BAJAR 30 % → X / APAGAR / PODAR: anuncios). Con hora de relectura cuando aplica.

## 6 bis. CBO que no son madre (pre-escalas, Pocket, Cost Cap) y TRAMOS
Una línea por CBO con día, presupuesto, ROAS y acción. Después los TRAMO/ESPERAR con su techo en dólares (los relee la
corrida siguiente).

## 7. Sanidad de datos
Píxel en 0, píxel subcontando, campañas sin venta en ninguna fuente, ventas sin sck/UTM, conjuntos sin entrega, fuentes
que fallaron, segunda pasada pendiente.

## 8. Ejecutado (se agrega después del OK)
Hora · qué se pausó (ids) y cómo se releyó · presupuestos de madres antes → después · descartes registrados · lo que el
usuario no aprobó. Después: **«Queda para mañana»** con fechas y horas.
