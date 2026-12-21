# Instalación: 2 pasos, una sola vez

Esta skill convierte una landing de venta en el PDF entregable que esa landing promete. Se le
dan **dos archivos** y devuelve el ebook armado. Cada página cuesta menos de un centavo.

Es una skill de Claude Code, como las demás del CEREBRO: se copia a la carpeta de skills y queda.

---

## Paso 1 · Copiar la skill

Descomprimí `ebook-apimart.zip` dentro de tu carpeta de skills. Tiene que quedar así:

```
~/.claude/skills/ebook-apimart/SKILL.md
~/.claude/skills/ebook-apimart/scripts/
~/.claude/skills/ebook-apimart/referencias/
```

En Windows, `~` es `C:\Users\<tu-usuario>`. Si ya tenés otras skills ahí, va al lado.

## Paso 2 · La API key de imágenes

Entrá a **apimart.ai**, creá la cuenta y sacá una **API key**. Se paga por uso, no hay
suscripción: **US$ 0,0085 por página**. Con US$ 5 hacés 600 páginas. Cargá el mínimo.

Guardala en `~/.claude/.env`, en una línea:

```
APIMART_API_KEY=tu-key-acá
```

Si ya tenés ese archivo (por otra skill), agregá la línea al final. **La key va en el archivo, no
en el chat**: los scripts la leen solos y así no queda escrita en ninguna conversación.

## Verificar (no gasta nada)

```bash
python ~/.claude/skills/ebook-apimart/scripts/probar.py
```

Tiene que dar OK en todo. Chequea que haya salida a internet y que la key sea válida **sin generar
ninguna imagen**.

---

# Cómo se usa (cada vez)

Abrí Claude Code en la carpeta del producto y pedilo en una línea, dándole las dos cosas:

> Usá la skill ebook-apimart: acá está mi landing (link o archivo) y este PDF es la
> referencia de estilo. Armame el entregable.

- **La landing** — el link, un PDF o capturas. De acá sale QUÉ dice el producto.
- **El PDF de referencia** — el de muestra. De acá sale CÓMO se ve.

De ahí en adelante va solo:

1. lee la landing y te resume la oferta en 8 líneas;
2. saca la paleta, la grilla y la tipografía del PDF de referencia;
3. te propone el índice completo con **el precio exacto** y espera tu OK;
4. genera **3 páginas de muestra** y te las muestra;
5. con tu OK, genera el resto y te deja el PDF en la carpeta.

Los PNG quedan en `build/`. **No los borres:** son lo que permite regenerar una sola página más
adelante sin volver a pagar las otras.

---

# Las 4 cosas que hay que saber

**1 · Mirá la muestra de 3 páginas al tamaño real antes de decir "dale".**
Es el único momento donde se atajan los errores. Buscá palabras cortadas y números cambiados. Si
aprobás una muestra con una palabra rota, la tanda entera sale con ese defecto.

**2 · Menos texto por página, siempre.**
El modelo *dibuja* el texto, no lo escribe: pasado cierto volumen rompe palabras. El límite son
450 caracteres por página y la skill los mide sola, pero si te pide recortar, recortá — no
insistas con el mismo prompt.

**3 · Si tu producto es de leer de corrido, este formato no sirve.**
Páginas con párrafos largos o tablas grandes se maquetan en HTML y se imprimen con Chrome. Te lo
va a decir en el primer mensaje: hacele caso ahí, no a mitad del trabajo.

**4 · Del PDF de referencia se copia el estilo, nunca el contenido.**
Paleta, grilla, tipografía, tratamiento de las fotos: sí. Nombres de método, títulos de capítulo
y textos: no. Eso tiene dueño.

---

# Si algo falla

| Síntoma | Qué es |
|---|---|
| "no hay salida a internet" | firewall, proxy o VPN de tu máquina |
| "clave rechazada" | la línea de `~/.claude/.env` está mal copiada, o la cuenta no tiene saldo |
| una página salió RECHAZADA | el filtro de contenido; **no se cobró**, se reescribe y se reintenta gratis |
| se cortó a mitad de la tanda | pedile que corra `--faltantes`: retoma sin volver a pagar |
| no encuentra la skill | quedó en la carpeta equivocada: `SKILL.md` tiene que estar en `~/.claude/skills/ebook-apimart/` |
