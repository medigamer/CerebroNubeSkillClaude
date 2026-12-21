

---

## Programa de caza automatizada (instalado desde el kit)

Las cazas viven en **`cazas/` en la raíz** de esta carpeta (nunca bajo `wiki/`):

```
cazas/
├── cazas.md        # hub: winners aprobados, agenda de re-caza, territorios descartados
├── cola.md         # árbol de nichos con estado por eje × mercado: de acá sale el trabajo de cada sesión
├── bandeja.md      # tarjetas que dejan las sesiones, sin revisar hasta que {{DUENO}} decida
└── descartados.md  # lista negra: se cruza antes de cada tarjeta
```

Informes completos de cada sesión: `RAW/cazas-auto/`. Método: [[automatizar-la-caza-de-winners]].
Skill: `~/.claude/skills/cazar/` (con `referencias/modos-y-bandeja.md`). Donde la skill dice «Franco», es
{{DUENO}}; donde dice «el cerebro», es esta carpeta.

**Sesiones:** {{SESIONES_DETALLE}}. Máximo {{MAX_TARJETAS}} tarjetas por sesión y por día. Vara: {{VARA}}.
Se busca: {{TIPO_PRODUCTO}}. No se trae nunca: {{EXCLUSIONES}}.

**Reglas de la caza:** (1) un mercado marcado «fuente» se caza para llevar la oferta a otro lado, nunca
como destino: el veredicto dice a cuál de {{DESTINOS}} se lleva. (2) El **embudo WhatsApp/Messenger es
válido**: se verifica con el test del copy, la escalera de valor queda «no evaluable», el precio es piso y
**nunca se le escribe al vendedor**. (3) **El cero no descarta**: un nicho se declara DESCARTAR solo con
4-5 keywords nativas, un nivel de subnichos mirado y `ALL`. (4) El descarte se registra **por eje ×
mercado**, no por nicho entero.

**Lo que una sesión automática hace:** informe en `RAW/cazas-auto/`, tarjetas en la bandeja, nodo
actualizado en la cola, una línea en `log.md`. **Lo que nunca hace:** crear fichas de producto, escribir 🔴,
dar veredicto DESCARTAR, ni contactar a un vendedor.

**La revisión de {{DUENO}} es el disparador.** Cuando dice *«procesá la bandeja»* (o *«revisé la
bandeja»*), Claude muestra las tarjetas pendientes en el chat y {{DUENO}} decide con palabras, nunca
editando el archivo:
- `Idea` → Claude crea la ficha `wiki/productos/<slug>/<slug>.md` (estado Idea) desde el informe de RAW,
  con oferta, ángulo, embudo, precio, par mercado fuente → destino y los `ad_snapshot_url` más duplicados;
  y la suma a «Winners cazados» del hub.
- `tirar` → fila en `descartados.md` con el motivo y la permanencia que diga {{DUENO}}.
- `re-cazar <fecha>` → agenda del hub. `profundizar` → el nodo vuelve a la cola en modo B.
Las filas decididas bajan al histórico de la bandeja y se anota la tasa de aprobación (`Idea` /
revisadas): < 20 % sube la vara, > 70 % la baja.

**Escritura segura:** nunca reescribir un archivo existente entero; editar con inserciones chicas y agregar
al `log.md` solo al final.
