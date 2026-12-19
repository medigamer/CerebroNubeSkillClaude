# Instalación de Investigador Supremo

## 1. Qué necesitás

| Qué | Para qué |
|---|---|
| **Claude Code** (terminal, app de escritorio o web) | corre la skill |
| **El conector de Meta Ads** conectado a tus cuentas | leer gasto, métricas, campañas y madres; ejecutar las pausas que aprobás |
| **Tu fuente de ventas reales**, al menos una | el ROAS que decide. Opciones: conector de **impultienda** · API de **Hotmart** (client id, secret y basic en un `.env`) · conector de **IsMyCheckout** · o un **CSV** exportado de tu pasarela |
| **Python 3.10+** | los scripts del cruce. **No hace falta que lo instales:** la skill detecta si lo tenés y, si falta, lo instala sola la primera vez |
| **Node.js ≥ 20.6** (solo si usás Hotmart) | `scripts/hotmart_sck.mjs`. También lo instala la skill si falta |
| **El trackeo por anuncio** | que cada venta llegue con su campaña, conjunto y anuncio. La skill mide si ya lo tenés; si no, lo instala con el kit que trae adentro (`kit/kit-atribucion-por-anuncio.md`) |

Sin fuente de ventas la skill funciona con el píxel de Meta, pero marca NO DECIDIBLE lo que dependa del ROAS: el píxel subestima.

## 2. Instalar con Claude Code (recomendado)

Guardá el zip en cualquier carpeta, abrí Claude Code **en la carpeta donde querés que queden los informes** y pegá:

> Instalá la skill investigador-supremo que está en `"C:\Users\TU-USUARIO\Downloads\investigador-supremo.zip"`:
> descomprimila en `~/.claude/skills/` (tiene que quedar `~/.claude/skills/investigador-supremo`), leé su `SKILL.md` y
> hacé el Paso 0 completo: fijate si tengo Python y, si no, instalalo vos; corré los tests; hacé conmigo la
> configuración inicial (cuentas de Meta, cómo cobro, cómo se llaman mis productos) y revisá si mi trackeo por anuncio
> está funcionando. Si no lo está, instalalo.

Después se invoca con `/investigador-supremo` o diciendo *«investigá las campañas activas»*, *«qué está consumiendo
presupuesto sin ser rentable»*, *«revisá las CBO madre»*.

## 3. Instalación manual

```bash
# descomprimir en ~/.claude/skills/investigador-supremo
python -X utf8 ~/.claude/skills/investigador-supremo/tests/casos.py     # "Todos los casos pasan (20)"
```
La primera vez, la skill te hace las preguntas del onboarding y guarda `investigador-supremo.json` en tu carpeta de
trabajo. Borralo para reconfigurar. El estado entre corridas (observaciones, madres bajadas) queda en `investigador-estado.json`.

## 4. Cómo se usa

1. **Cada mañana** (antes de tocar nada): `/investigador-supremo`. Vuelca Meta y tus ventas a `.investigador/<fecha>/`,
   cruza y te muestra el informe: total, qué apagar (con ids), observaciones, productos a descartar o a base, madres.
2. **Vos decidís:** «sí, apagá todo», «apagá todo menos X», «solo las madres». Sin OK no toca nada.
3. **Ejecuta y registra:** pausa, ajusta presupuestos de madres, relee cada cambio y deja el informe con la sección
   «Ejecutado» y «Queda para mañana».
4. **Al día siguiente** arranca por lo que quedó pendiente (observaciones con sentencia, madres a releer).

Comandos útiles cuando querés mirar algo:
```bash
python -X utf8 ~/.claude/skills/investigador-supremo/scripts/cruce.py --dir .investigador/<fecha> prod
python -X utf8 ~/.claude/skills/investigador-supremo/scripts/cruce.py --dir .investigador/<fecha> adset "nombre de campaña"
python -X utf8 ~/.claude/skills/investigador-supremo/scripts/cruce.py --dir .investigador/<fecha> madres
```

## 5. Problemas frecuentes

| Síntoma | Qué pasó | Qué hacer |
|---|---|---|
| «python no se reconoce» / se abre la Microsoft Store | no hay Python (lo de Windows es un atajo a la tienda) | decile a Claude «instalá Python»: sigue `metodo/preparacion.md` § 1 |
| `TRACKEO FALTA` o `PARCIAL` al cruzar | las ventas no llegan con su anuncio | Claude lo instala o completa con `kit/kit-atribucion-por-anuncio.md` (`metodo/preparacion.md` § 3) |
| «No hay volcados de Meta» | el subagente no guardó nada o la cuenta no es consultable | mirar `meta/raw/<cuenta>/`; `ads_get_ad_accounts` → `is_queryable` |
| Muchos «confirmar en la tienda» | la racha se leyó con el píxel y el píxel subcuenta | segunda pasada: `conjunto_hoy/ayer/anteayer` de las tiendas que lista `propuesta.json` |
| Un producto sale como `sin-producto:??` | el nombre de la campaña no matchea ningún alias | agregar el alias en `productos.alias` (y el idioma en `idiomas_extra` si hace falta) |
| Hotmart: «falta HOTMART_CLIENT_ID» | el `.env` no está en la ruta de la config | corregir `fuentes.hotmart.env` |
| Ventas duplicadas (dos fuentes) | dos fuentes de la misma venta | `fuentes.prioridad` (la primera que tenga datos manda) |
| El ROAS de las madres sale `-` | no hay fuente real para esas campañas | volcar la tienda de ese producto; mientras, NO DECIDIBLE |
