# Checklist de calidad

Se corre entero antes de entregar. Lo de arriba primero: si falla la legibilidad, lo demás no
importa.

---

## 0 · Legibilidad (el gate de la Fase 5, repetido al final)

Abrir el PDF **al 100 %, no en miniatura**. Pasar por todas las páginas.

- [ ] **Ninguna palabra mutilada, en ninguna página.** Ni una.
- [ ] Los números se leen exactos: precios, medidas, tiempos, temperaturas, cantidades.
- [ ] Las palabras con acento o diacrítica están bien escritas. En rumano, polaco, turco o
      checo: **revisar letra por letra** (`ș ț ă î ł ż ğ ş ř ě`).
- [ ] Ninguna cadena aparece cortada por el borde de la página.
- [ ] Ningún bloque de "texto decorativo" inventado por el modelo que no estaba en el prompt.
- [ ] El título de cada página se lee de un vistazo, sin acercarse.

Si falla **una sola** de estas, se regenera esa página con menos texto. No se entrega.

---

## 1 · Estructura

- [ ] Portada profesional con el nombre de la marca visible.
- [ ] Índice, y que las entradas coincidan con las categorías reales.
- [ ] Bienvenida.
- [ ] Separadores de categoría, si el ebook tiene categorías.
- [ ] 3 páginas por ítem (o 4 si se partió por presupuesto de texto) — **sin excepción**.
- [ ] Sistema de negocio, si el ebook promete enseñar a revender.
- [ ] Página de cierre con llamado a la acción.
- [ ] El orden del PDF es el orden lógico: `armar_pdf.py` no avisó de huecos.

## 2 · Visual

- [ ] La paleta es la misma en TODAS las páginas — no hay una que se fue de tono.
- [ ] El nombre de la marca aparece en el header de cada página interior.
- [ ] Las tres páginas de un mismo ítem parecen del mismo libro.
- [ ] El diagrama de la página 3/3 es distinto en cada ítem, no el mismo dibujo repetido.
- [ ] Hay foto de producto en cada página 1/3.
- [ ] Ninguna cara humana deforme, ninguna mano con seis dedos, ninguna herramienta imposible.
- [ ] Todas las páginas miden lo mismo (`armar_pdf.py` avisa si no).

## 3 · Contenido

- [ ] Los datos técnicos son correctos y consistentes entre las 3 páginas del ítem.
- [ ] Los precios sugeridos y los márgenes cierran.
- [ ] La numeración de los ítems es correlativa y no se repite.
- [ ] El sistema de negocio tiene tres escenarios distintos, no tres veces el mismo.
- [ ] Si el nicho es salud, bienestar o dinero: **cero promesa de resultado**.
- [ ] Ningún framework ni nombre propio copiado del competidor.
- [ ] **El ebook está en el idioma de la landing**, incluidos los títulos de las tarjetas y
      las unidades de medida.

## 4 · Técnico

- [ ] Todas las páginas se generaron: correr `--faltantes` una última vez y que diga
      "nada que generar".
- [ ] PDF armado en el orden correcto.
- [ ] Peso **menor a 50 MB** — arriba de eso casi toda plataforma obliga a link externo.
- [ ] Nombre de archivo profesional, no `ebook_v3_final_DEFINITIVO.pdf`.
- [ ] El PDF abre en el teléfono y el texto se lee sin hacer zoom exagerado.

## 5 · Costo

- [ ] El costo real que imprimió `generar.py` quedó anotado junto al producto.
- [ ] Las páginas regeneradas están contadas: cada regeneración es otra imagen paga.

---

## Cómo se ve un fallo típico de este motor

| Síntoma | Causa | Arreglo |
|---|---|---|
| Palabra rota en una tarjeta de paso | demasiadas cadenas en esa página | sacar bloques o partir en dos páginas |
| Un número cambiado (`45` sale `48`) | número dentro de una frase larga | poner el número en su propia cadena, corta |
| Diacrítica perdida | el `.txt` se escribió con heredoc | reescribirlo con Write en UTF-8 |
| Título deformado | más de 2 líneas de título | bajar a 2 líneas |
| Texto sobre la foto ilegible | falta caja de color detrás | agregar `with a solid color box behind` |
| Página con tipografía más chica que el resto | el modelo comprimió para que entre todo | recortar, no reprompt |
