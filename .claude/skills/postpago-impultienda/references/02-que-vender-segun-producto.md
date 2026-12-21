# Qué upsells hacer según el producto

## Criterio
- **A. Mismo problema, mejor resuelto → UPSELL 1.** El cliente ya pagó por ese problema: no hay que convencerlo de nada nuevo. Ofrecerle una forma más efectiva, más fácil y más rápida de lo mismo. Ejemplos: front «recetario» → plan de 30 días con lista de compras; front «actividades para reuniones» → guion palabra por palabra que solo se lee; front «plantillas» → versión lista para usar sin editar.
- **B. El problema siguiente → UPSELL 2 y 3.** Los problemas que aparecen al implementar lo comprado. Ejemplos: «el plan funciona, pero cocinar toda la semana cansa» → guía de batch cooking; «las actividades salieron bien, pero la reunión empieza con silencio» → preguntas para romper el hielo.
- Nunca otro ebook del mismo tema que el front: tema vecino, no el mismo.
- Cada upsell ataca un dolor distinto. Dos que matan la misma objeción se canibalizan.
- Nichos fáciles de upsellear: dinero extra (siempre hay un problema siguiente: vender poco, marketing, ventas).

## Procedimiento
1. Leer la oferta, el avatar, la landing y la marca (idioma, colores, garantía, palabras que no se usan).
2. Escribir en una línea: **«El front resuelve ___. Al implementarlo aparece ___ y ___.»**
3. Pedirle a la IA el ecosistema de ofertas con el prompt de abajo (pegándole oferta, avatar y landing). Quedarse con: el OTO 1 y 2 candidatos para los lugares 2 y 3. Los demás bumps se guardan para cuando el producto esté verificado.
4. Ordenar por valor percibido: el más completo o emocional va **segundo** (el más caro), el más liviano **tercero** (el más barato).
5. Chequeos: ¿es PDF/lectura/plantilla (sin videocursos que no se pueden producir)? ¿ya está como regalo en la landing? ¿hay material para entregar hoy?
6. Definir por upsell: nombre propio en el idioma, promesa, entregables con números EXACTOS, 1 regalo secreto (solo dentro del PDF), precio por mercado, ancla.

### Prompt para diseñar las ofertas (copiar y pegar en la IA, adjuntando oferta + avatar + landing)
```
Actuá como estratega de monetización y arquitecto de embudos low-ticket. Todos mis entregables son PDF/lectura/plantillas (nada de videocursos).
Con la oferta, el avatar y la landing adjuntos, diseñá:
1) ANÁLISIS DEL GAP: qué resuelve el producto principal y qué problema NUEVO aparece al usarlo.
2) UPSELL 1: el mismo problema resuelto mejor, más fácil y más rápido. Nombre, promesa, entregables con cantidades, ángulo de venta, precio sugerido.
3) UPSELL 2 y 3: los problemas siguientes (uno distinto por upsell). Mismo detalle.
4) Para cada upsell, un REGALO SECRETO que solo vive dentro del PDF.
5) Orden recomendado: el más completo segundo (el más caro), el más liviano tercero.
Reglas: ningún upsell promete lo mismo que otro; ninguno repite lo que ya es regalo en la landing; precios en la moneda del país, nunca convertidos.
```

## Mapa rápido por tipo de producto
| Front | U1 (mismo problema, mejor) | U2/U3 (siguiente) |
|---|---|---|
| Pack de fichas/plantillas de un oficio | Plan semana a semana ya armado | Comunicación con terceros; casos difíciles |
| Recetario / menú | Plan de 30 días + lista de compras | Batch cooking; recetas para casos (dieta, niños) |
| Juegos / actividades | Guion palabra por palabra (solo se lee) | Romper el hielo / conversación; guardar recuerdos |
| Curso corto de habilidad | Plantillas listas para copiar | Errores a evitar; soporte 1 a 1 (GPT) |
| Examen / educación | Banco de ejercicios resueltos | Planificador de estudio; repaso final |
| Dinero extra | Sistema paso a paso | Marketing; ventas; herramientas |

## GPT de «soporte 1 a 1» (costo cero, precio alto)
Sirve como upsell caro sin producir material nuevo cuando el nicho tiene preguntas repetidas y el producto tiene PDFs útiles como conocimiento.
- Crear: ChatGPT Plus → Explorar → Mis GPTs → Crear. Pedirle a la IA que adapte un prompt-plantilla pegándole el copy de la landing y la oferta.
- Configurar: nombre y persona de experto · descripción corta · instrucciones · mensaje de ejemplo · **los PDFs del producto como «Conocimiento»** · búsqueda en internet permitida · **generación de imágenes desactivada** · imagen de perfil.
- Entregar: un PDF corto con un botón «Soporte 1 a 1» que abre el GPT (funciona aunque el comprador use ChatGPT gratis). El entregable del upsell es ese PDF.
- Decir claramente que es un asistente de IA. Probarlo en el lugar 2 de un producto nuevo y medir la aceptación.

## Producir los entregables (patrón que funciona)
1. Un brief común con reglas: contenido original, idioma nativo (adaptado, no traducido palabra por palabra), diseño de la marca, sin material que el cliente no tenga, sin promesas mágicas ni de salud.
2. Un agente (o una persona) por upsell, en paralelo. Pipeline: HTML → Chrome headless → PDF. Si se usa Chrome desde un script, lanzarlo con `Popen` + espera + `kill` (no se cierra solo).
3. Verificar antes de cargar: contar páginas, renderizar 6 al azar y mirarlas, buscar caracteres rotos, «TODO» o «lorem», y contar con un script lo que la pantalla promete (preguntas, páginas, ejercicios).
4. Salida por idioma: PDF, portada 1000×1000 (mockup de libro con fondo transparente) y un resumen del contenido con los nombres reales para citar en la pantalla.
5. El upsell más caro debe sentirse el más completo: si queda corto, ampliar el contenido (más páginas, plantillas para completar, registro de varios años) antes de subir el precio.
