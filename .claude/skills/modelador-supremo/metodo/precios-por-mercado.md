# Precios por familia de mercado — lo que el país decide solo

Sale de un catálogo real de infoproductos low ticket vendidos por Meta Ads en nueve mercados
europeos y en Latinoamérica. Los números son los que convirtieron; no se reinventan por producto.

## 1. El ratio del value stack no es uno: depende del mercado

| Familia | Mercados | Precio típico | Ancla | Ratio | Descuento anunciado |
|---|---|---|---|---|---|
| **Oeste** | 🇵🇹 🇮🇹 🇫🇷 🇪🇸 🇭🇺 (cobrando en €) | 15,90 – 19 € | 44,50 – 47 € | **2,8** | ~64 % |
| **Centro** | 🇨🇿 | 370 Kč | 2.990 Kč | **8,1** | ~88 % |
| **Este** | 🇷🇴 | 79 lei | 994 lei | **12,6** | ~92 % |

- Los mercados del oeste comparten un stack idéntico. Los del este usan anclas muchísimo más
  agresivas, y el ratio crece cuanto más al este.
- **El descuento anunciado es la cara visible del ratio.** Pasar de 88 % a 64 % cambia cómo
  golpea la página aunque el precio no se mueva.
- Al elegir, la pregunta no es «¿cuál es el ratio del producto?» sino **«¿a qué familia de
  mercado se parece este destino?»**. Un destino nuevo se asimila a la familia más parecida
  por poder adquisitivo y por cómo se anuncian los descuentos en su retail.
- **El stack suma EXACTO al ancla**, con ítems de números limpios. Se elige el total redondo
  más cercano que respete el ratio. Ejemplo real (oeste): 17,90 + 7,90 + 4,40 + 5,40 + 4,40 +
  4,50 = 44,50 € → precio 15,90 € (ratio 2,80, ahorro 28,60 €, 64 %).

## 2. La banda sana de ticket: USD 13,50 – 21,91

Dato de cuenta, no opinión: la línea de español internacional de ese catálogo convertía
**mejor que el promedio de la cuenta** (CTR alto, ratio visita→checkout del 31 %, costo por
venta de los más bajos) y aun así daba ROAS 1,5, porque vendía a **USD 8,84 de ticket
promedio** cuando todos los demás mercados vendían entre 13,50 y 21,91.

**Con un ticket de 8,84 hace falta un costo por venta de 4,42 para llegar a ROAS 2**, y casi
ninguna campaña baja de ahí. **Lo que mata el ROAS es el ticket bajo, no el alto.** No es el
creativo, ni la landing, ni la audiencia: es aritmética.

Consecuencias:
- En un mercado nuevo, el precio de portada arranca **dentro de la banda**. Si el test dice
  que es mucho, se baja después sin haber quemado nada; bajar antes de tener tracción no
  cuesta, bajar después de escalar sí.
- Un mercado nominalmente más pobre no obliga a salir de la banda: se copia un stack ya
  probado de la familia y se asume el riesgo diciéndolo.

## 3. Moneda y pasarela

- Si la pasarela **no soporta la moneda local** (pasó con forintos), **no se convierte** el
  stack: se elige uno ya probado en una moneda que sí cobre (normalmente el del oeste en €),
  y se anota que el comprador paga en moneda extranjera, que es una fricción real.
- **Los precios van quemados en el HTML.** La moneda de la tienda es irrelevante porque el
  checkout es externo.
- Algunas pasarelas suman el IVA encima del precio mostrado. No es una decisión pendiente:
  la gente compra igual.

## 4. Sufijos y formatos de precio por idioma

Cada idioma escribe el precio distinto y el proofread lo tiene que mirar: `15,90 €` (IT/FR/ES/PT,
coma decimal, espacio antes del símbolo) · `370 Kč` · `79 lei` · `$19.90` (anglo, punto). En
húngaro los sufijos dependen de cómo se **lee** el número (`17 €-s`, `5 570 Ft-os`) y el artículo
cambia (`A 17 €-s ár`). Ante la duda, pase nativo.
