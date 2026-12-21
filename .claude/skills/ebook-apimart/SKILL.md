---
name: ebook-apimart
description: >
  Convierte una landing de venta en el ebook entregable que esa landing promete: un PDF de
  calidad editorial donde cada pagina es una imagen generada con gpt-image-2.5 por APIMART
  (~$0,0085 por pagina). Toma dos insumos del usuario — la landing (URL, PDF o captura) y un
  PDF de referencia de estilo — y se encarga del resto: lee la oferta, calca el estilo de la
  referencia, propone la estructura, genera una muestra, y recien despues la tanda completa y
  el PDF final. Usar cuando el usuario comparta una landing y pida el entregable, el ebook, el
  PDF, el producto digital o el infoproducto de esa pagina; cuando diga "hace el entregable de
  esta landing", "el PDF de este producto", "inspirate en este PDF", "un ebook como este";
  o cuando pase una landing junto a un PDF de muestra.
---

# Ebook desde una landing, con APIMART

El usuario trae **dos cosas** y no deberia tener que traer nada mas:

1. **La landing** — URL, PDF, captura o el texto pegado. Es lo que define QUE promete el producto.
2. **Un PDF de referencia** — es lo que define COMO se ve. Se calca el sistema visual, nunca el contenido.

Todo lo demas lo decide esta skill. **No se le pregunta al usuario nada que se pueda deducir de
esos dos archivos.** Si falta algo de verdad, se pregunta **una sola vez, todo junto**, al final
de la Fase 1.

---

## La regla que define la skill

> **El modelo dibuja el texto, no lo tipografia.** Pasado cierto volumen empieza a romper
> palabras y a cambiar numeros, y no se arregla con un prompt mejor: se arregla **poniendo menos
> texto en esa pagina**.

El techo real es **450 caracteres de texto literal por pagina** (lo que va entre comillas dobles
en el prompt). `generar.py` los mide antes de gastar un peso y **se niega a generar** si alguna
pagina se pasa. No se estima a ojo: los acentos cuentan.

**Si el entregable necesita parrafos para leer de corrido, tablas de 6+ filas o fichas con mucho
cuerpo de texto, pagina-como-imagen es el formato equivocado.** Ahi se maqueta en HTML y se
imprime con Chrome a PDF, usando el generador solo para las fotos y los diagramas. Eso se dice
en la Fase 1, nunca a mitad de la tanda.

---

## Antes de empezar: los scripts y la clave

Los scripts estan en esta skill, siempre en la misma ruta:

```bash
SK=~/.claude/skills/ebook-apimart/scripts
```

**La clave de APIMART** vive en `~/.claude/.env`, en una linea `APIMART_API_KEY=...`, y los
scripts la leen solos. Verificalo antes de armar nada, que no gasta nada:

```bash
python $SK/probar.py
```

Si dice que falta la clave, pedila **una sola vez**, junto con el resto de la Fase 1, con este
texto: *"la API key de APIMART (apimart.ai → API Keys), que va en `~/.claude/.env` como
`APIMART_API_KEY=...`. Se paga por uso; con US$5 haces 600 paginas."* Escribila vos en el archivo
si el usuario te la pasa, **sin repetirla nunca en tu respuesta**.

**Donde se trabaja.** Una carpeta por ebook, con `paginas.json` y `build/` adentro. Si el producto
ya tiene carpeta, esa; si no, creala al lado de donde esta la landing y decilo en una linea.

---

## Fase 1 · Leer la landing

Lee la landing completa (si es URL, abrila; si es PDF o captura, miralas todas) y escribi una
**ficha de oferta de 8 lineas**, no mas:

| | |
|---|---|
| Producto | el nombre con el que se vende |
| Promesa | el resultado concreto que compra el comprador |
| Avatar | quien es, en una linea, con su nivel de conocimiento |
| Villano | de que se lo esta salvando |
| Idioma | **el de la landing, sin excepcion** — el ebook sale en ese idioma |
| Que ya pago | lo que la landing dice que recibe |
| Que falta | lo que la landing promete y todavia no existe = **esto es el entregable** |
| Bonos / upsells | si la landing los nombra, entran como capitulos o como PDF aparte |

Despues, **una sola lista corta** con lo que no pudiste deducir. Si no falta nada, no preguntes:
segui derecho a la Fase 2.

---

## Fase 2 · Contrato de estilo desde el PDF de referencia

Mira **todas** las paginas de la referencia y extrae un contrato de estilo. Esto es lo que hace
que 40 paginas parezcan del mismo libro, asi que se escribe explicito y se reusa textual:

- **Paleta**, en hex: color principal, acento, fondo. Sacalos de la referencia, no los inventes.
- **Grilla**: como se parte la pagina (ej. 40/60 vertical, banda de header, franja de pie).
- **Tipografia**: display o sans, peso de los titulos, cuantas lineas de titulo como maximo.
- **Tratamiento fotografico**: luz, encuadre, si el producto esta en uso o aislado, si hay textura.
- **Firma**: donde va el nombre de marca y el numero de pagina.

Convertilo en **un bloque de estilo en ingles**, de 3 a 5 lineas, que va en el campo `estilo` del
JSON y se antepone a **todos** los prompts. Ejemplo de la forma que tiene que tener:

```
Editorial ebook page layout, professional magazine quality, A4 vertical 2:3 ratio.
Deep navy #1A3A6B, gold accent #C8973A, warm off-white background #F4F7FB.
Large readable typography, generous margins, thin gold rules, no clutter.
Brand name small in the top header bar, page number bottom right.
```

**Dos cosas que NO se copian de la referencia:** su contenido y sus nombres propios. Ni un
framework, ni un nombre de metodo, ni un titulo de capitulo. El estilo es de la referencia, el
contenido es del usuario.

Si el usuario paso ademas una **imagen** (jpg/png) de referencia, ponela en el campo `referencia`
del JSON: el modelo la usa como ancla visual y la consistencia sube mucho. Un PDF **no** sirve
para eso: para el PDF, el ancla es el bloque de estilo que acabas de escribir.

---

## Fase 3 · Estructura y costo, para aprobar

Proponé el indice completo en una tabla, con el numero de paginas y el costo. La arquitectura
por defecto, la que funciona:

| Bloque | Paginas |
|---|---|
| Portada | 1 |
| Indice | 1 |
| Bienvenida / como usar esto | 1 |
| Separador por categoria | 1 por categoria |
| **Cada item: 3 paginas** | ficha + paso a paso + diagrama/aplicaciones |
| Sistema de negocio (si la landing promete revender) | 2 |
| Cierre con llamado a la accion | 1 |

**Las 3 paginas por item no son negociables.** Es lo que hace que el PDF se sienta un libro y no
una lamina repetida. Si un item no da para 3, sobran items.

Cerra la fase con una linea sola: *"Son N paginas, US$ X,XX. Genero 3 de muestra?"* y **esperá**.

---

## Fase 4 · El JSON

Escribi `paginas.json` con esta forma (el archivo va en UTF-8 de verdad: usa la herramienta de
escritura, **nunca** un heredoc de bash, que rompe las diacriticas dentro de la imagen):

```json
{
  "proyecto": "Nombre del ebook",
  "size": "2:3",
  "estilo": "el bloque de la Fase 2",
  "referencia": "./ref/ancla.jpg",
  "paginas": [
    {"id": "p001", "nombre": "portada", "prompt": "..."},
    {"id": "p002", "nombre": "indice", "prompt": "..."}
  ]
}
```

Los `id` van correlativos (`p001`, `p002`, …) porque **el PDF se arma en ese orden**. Los prompts
por tipo de pagina estan en `referencias/plantillas-de-pagina.md`, ya recortados al presupuesto,
y hay ejemplos completos de 3 paginas para cinco nichos en `referencias/ejemplos-por-nicho.md`.

Medí antes de gastar:

```bash
python $SK/generar.py paginas.json --medir
```

Si alguna pagina se pasa de 450, saca bloques o partila en dos. No sigas hasta que el medidor
este limpio.

---

## Fase 5 · La muestra de 3 páginas (el gate)

```bash
python $SK/generar.py paginas.json --dir ./build --solo p001,p003,p004
```

Elegí **una portada, una ficha y un paso a paso** — los tres tipos que mas texto llevan. Armá un
PDF de esas tres y mostraselo al usuario.

**Miralas vos primero, una por una, al tamaño real.** Este es el unico punto donde se cazan los
errores antes de que se multipliquen por 40:

- ninguna palabra mutilada, ni una
- los numeros exactos: precios, medidas, tiempos, temperaturas
- los acentos y diacriticas bien escritos (en rumano, polaco, turco o checo: **letra por letra**)
- nada cortado por el borde
- ningun bloque de "texto decorativo" que el modelo invento y no estaba en el prompt

Si falla **una sola**, no se muestra: se arregla el prompt de esa pagina y se regenera. Si el
mismo tipo de pagina falla dos veces, esa pagina lleva demasiado texto — partila.

Con la muestra aprobada, y **solo entonces**, la tanda completa.

---

## Fase 6 · La tanda

```bash
python $SK/generar.py paginas.json --dir ./build --todo --jobs 5
python $SK/generar.py paginas.json --dir ./build --faltantes
```

`--faltantes` es el comando de retomar: si se corto la tanda, si fallo una pagina, si agregaste
paginas nuevas. **`--todo` vuelve a pagar todo**, asi que no se corre dos veces.

**Lo que el filtro de seguridad rechaza no se cobra.** El costo vuelve en 0, asi que reescribir y
reintentar es gratis. Lo que mas se rechaza: figuras humanas recostadas, de espaldas, o con
hombros descubiertos. La misma escena **sentada y vestida** pasa a la primera.

Corre `--faltantes` una ultima vez y no sigas hasta que diga "nada que generar".

---

## Fase 7 · El PDF y la entrega

```bash
python $SK/armar_pdf.py --carpeta ./build --salida "Nombre del Ebook.pdf"
```

Avisa de huecos en la secuencia, de tamaños distintos y si pasa de 50 MB.

Pasá `referencias/checklist-de-calidad.md` entero antes de entregar. El PDF queda en la carpeta
de trabajo; decí la ruta completa una sola vez. Cerrá con **tres lineas**: que es, cuantas
paginas, y lo que salio costando de verdad. Nada mas.

Las imagenes de `build/` **no se borran**: son lo que permite regenerar una sola pagina mas
adelante sin volver a pagar las otras.

---

## Reglas que no se negocian

| Regla | Por que |
|---|---|
| Nunca la tanda sin muestra aprobada | una palabra rota x 40 paginas es el ebook entero |
| El texto se mide con el script, jamas a ojo | los acentos cuentan; 450 es el techo real |
| El JSON y los prompts se escriben en UTF-8, nunca con heredoc | el heredoc rompe las diacriticas *en el archivo* |
| `--faltantes` para retomar, nunca `--todo` dos veces | `--todo` vuelve a pagar todo |
| El idioma es el de la landing | el comprador no lee el tuyo |
| Maximo 2 lineas de titulo por pagina | es donde primero se deforma la tipografia |
| Cada prompt es autocontenido | el modelo no ve las otras paginas |
| De la referencia se copia el estilo, nunca el contenido | lo otro tiene dueño |
| La key no se repite nunca en la respuesta | vive en `~/.claude/.env`, no en el chat |

---

## Que esperar de la salida

| | |
|---|---|
| `--size 3:4` | 1086 × 1448 px (~131 dpi en A4) |
| `--size 2:3` | vertical tipo A4, el default |
| `--size 1:1` | 1254 × 1254 px |
| Sirve para | pantalla, telefono, producto digital |
| **No** sirve para | imprenta |
| Costo medido | **US$ 0,86 por 97 paginas** |

---

## Archivos

- `scripts/probar.py` — verifica red y clave sin gastar nada.
- `scripts/generar.py` — mide el texto, genera en paralelo, retoma con `--faltantes`.
- `scripts/armar_pdf.py` — imagenes a PDF, con control de orden, tamaño y peso.
- `referencias/plantillas-de-pagina.md` — prompts por tipo de pagina, ya dentro del presupuesto.
- `referencias/ejemplos-por-nicho.md` — items completos de 3 paginas para cinco nichos.
- `referencias/checklist-de-calidad.md` — el control final, se corre entero antes de entregar.
