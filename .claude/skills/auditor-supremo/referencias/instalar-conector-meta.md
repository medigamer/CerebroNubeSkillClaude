# Instalar el conector de Meta

**Sin este conector la skill no corre.** No es una comodidad: es de donde salen la cohorte, la
antigüedad y el arsenal de cada anunciante. Sin él no hay auditoría, hay opinión.

Si al arrancar no está disponible, **no se audita igual**: se entrega esta guía y se para.

---

## Qué es

El **conector oficial de Meta Ads** (lo lanzó Meta, no un tercero). Le da a Claude acceso
autenticado a la API de marketing y a la **biblioteca pública de anuncios**, que es la parte que
usa esta skill.

- La autenticación es **directa entre la persona y Meta**: no hay intermediarios.
- `ads_library_search` —la herramienta que usa la auditoría— consulta la **biblioteca pública**.
  Es **solo lectura**: no toca campañas, no gasta presupuesto, no modifica nada.
- Al momento de escribir esto, Meta lo ofrece **gratis**.

## Lo que hace falta antes

1. Una **cuenta de Meta Business con al menos una cuenta publicitaria** (aunque no esté gastando).
   El conector la pide para autorizar.
2. Un **plan pago de Claude** (Pro o Max): los conectores personalizados no están en el plan
   gratuito.

## Instalación

**La dirección del servidor de Meta es:**

```
https://mcp.facebook.com/ads
```

### Ruta A — desde la app de Claude (la más simple)

1. Entrar a **claude.ai → Configuración → Conectores**.
2. **Agregar conector personalizado**.
3. Ponerle un nombre (por ejemplo `Meta Ads`) y pegar la dirección de arriba en el campo de URL.
4. Claude redirige a Meta para **autorizar**. ⚠️ **Si manejás varias cuentas de negocio, mirar bien
   cuál estás autorizando antes de aceptar.**
5. Volver a Claude. El conector queda disponible en las sesiones nuevas.

### Ruta B — desde Claude Code, por línea de comandos

```bash
claude mcp add --transport http meta-ads https://mcp.facebook.com/ads
```

Después, dentro de una sesión, `/mcp` muestra el conector y permite completar la autenticación con
Meta.

## Comprobar que quedó andando

Pedirle a Claude, en una sesión nueva:

> buscá en la biblioteca de anuncios de Meta cuántos anuncios activos tiene la página \<un page_id\>

Si responde con un conteo, está listo. Si dice que no tiene la herramienta, la instalación no se
completó.

## Los tres pozos

- **Autorizar la cuenta equivocada.** Con varias cuentas de negocio es el error más común, y se
  nota recién cuando faltan datos. Se arregla desautorizando y volviendo a conectar.
- **Las herramientas aparecen «diferidas».** No es un fallo: Claude carga los esquemas cuando los
  necesita (`ToolSearch`). Si el conector figura conectado, está bien.
- **Confundirlo con un MCP de terceros.** Hay varios servidores de Meta Ads hechos por terceros.
  Esta skill está escrita contra el **oficial**: los nombres de las herramientas y los campos que
  devuelve (`estimated_total_count`, `ad_creation_time`, `ad_snapshot_url`) son los suyos.

## El navegador

Aparte del conector, hace falta un **navegador conectado** (Browser MCP o Chrome MCP) para entrar
al embudo de cada candidato. Sin navegador se puede medir el arsenal, pero **no se puede validar
nada**: los candidatos quedan como *sin verificar*, nunca como aprobados.
