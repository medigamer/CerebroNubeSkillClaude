# auditor-supremo

Skill de Claude Code para **auditar una lista de infoproductos espiados en Facebook Ads Library** y
quedarte con **el top 6 que vale modelar**.

No es un opinador: verifica anunciante por anunciante contra la biblioteca, **entra al embudo de
cada candidato** para confirmar qué vende, descarta con motivo escrito y te devuelve además **qué
está mal en cómo armaste la lista** — que es la parte que te sirve para todas las listas
siguientes.

---

## El umbral

> Un infoproducto está validado cuando tiene **15 o más anuncios activos que llevan 8 días o más
> corriendo, todos sobre la misma oferta.**

- **15 anuncios** — menos que eso es un test, no una campaña.
- **8 días** — nadie deja pagando ocho días lo que no vende.
- **La misma oferta** — la parte que casi nadie verifica. Una página con 60 anuncios puede estar
  corriendo cuatro productos distintos: ninguno llega a 15. Por eso la skill **entra al embudo**.

Lo que no llega al umbral no entra al top 6. Si solo pasan cuatro, te entrega cuatro y te dice por
qué. Nunca rellena el podio.

## Instalación

Copiar la carpeta `auditor-supremo` completa dentro de tu carpeta de skills:

| Sistema | Ruta |
|---|---|
| Windows | `C:\Users\<tu-usuario>\.claude\skills\` |
| Mac / Linux | `~/.claude/skills/` |

Debe quedar así:

```
.claude/skills/auditor-supremo/
├── SKILL.md
├── README.md
├── referencias/
└── plantilla/
```

Abrir una sesión nueva de Claude Code y listo. Se activa sola cuando le pedís que audite una lista,
o a mano con `/auditor-supremo`.

## Requisito excluyente: el conector de Meta ⛔

**Sin el conector oficial de Meta Ads la skill no funciona.** No hay versión reducida: de ahí salen
la fecha de creación de cada anuncio, el arsenal completo de cada página y el aviso de si estás
viendo todo o solo una parte. Sin eso no es una auditoría, es una opinión con números prestados.

Si no lo tenés instalado, la skill te lo dice al arrancar y no audita.

### Cómo se instala

Hace falta una **cuenta de Meta Business con al menos una cuenta publicitaria** (aunque no esté
gastando) y un **plan pago de Claude** (Pro o Max), porque los conectores personalizados no están
en el gratuito.

La dirección del servidor oficial de Meta es:

```
https://mcp.facebook.com/ads
```

**Desde la app de Claude:** claude.ai → **Configuración → Conectores → Agregar conector
personalizado** → pegar esa dirección → autorizar tu cuenta de Meta Business.
⚠️ Si manejás varias cuentas, mirá bien cuál estás autorizando.

**Desde Claude Code, por consola:**

```bash
claude mcp add --transport http meta-ads https://mcp.facebook.com/ads
```

y después `/mcp` dentro de una sesión para completar la autenticación.

**Para comprobar que quedó**, en una sesión nueva pedile que busque cuántos anuncios activos tiene
una página en la biblioteca. Si te responde con un número, está listo.

Es de **solo lectura** sobre la biblioteca pública: no toca tu cuenta publicitaria, no gasta
presupuesto y no modifica campañas. Meta lo ofrece gratis.

### Y un navegador conectado

Para entrar al embudo de cada candidato y ver qué vende y a qué precio. Sin navegador se puede
medir el arsenal, pero no se valida nada: los candidatos quedan como *sin verificar*.

## Cómo se usa

Pegale la lista y pedile la auditoría:

> auditá esta lista y decime cuáles seis me conviene modelar

La lista puede venir pegada en el chat, como CSV, o como link a una planilla. Cuanto mejores los
datos de entrada, menos tiene que adivinar:

| Columna | Por qué importa |
|---|---|
| **Nombre / descripción** | para saber de qué producto se habla |
| **Link de la PÁGINA en Ads Library** | ⚠️ el que lleva `view_all_page_id=`. Un link de *un anuncio* (`?id=…`) no permite medir nada |
| **Landing** | para verificar precio, embudo y que exista un producto |
| **País** | el número y el link tienen que responder por el mismo mercado |

## Qué te devuelve

1. **El top 6**, cada uno con su par `cohorte 8+ / activos`, el embudo verificado (qué vende y a
   qué precio), sus hooks citados textual y por qué se modela.
2. **La tabla completa** con todas las filas — validadas, no validadas y descartadas, cada una con
   su motivo.
3. **El diagnóstico de tu método**: duplicados, links que miden otra cosa, números que eran del
   buscador y no del anunciante.

Todo en **un archivo HTML** que se abre con doble clic y se reenvía como cualquier adjunto. No
sube nada a ningún lado: el informe es un archivo tuyo, guardado al lado de la lista que auditaste.

⚠️ **Abrilo en Google Chrome, no en una vista previa.** Los links de Ads Library llevan al
anunciante en la parte que va después del signo de pregunta, y los visores de vista previa la
recortan: ahí los botones te llevan a la pantalla de inicio de la biblioteca en vez de la página que
buscabas. El informe te lo recuerda arriba de todo, y por las dudas trae cada dirección escrita
debajo de su botón.

## Las tres cosas que hacen que esto no mienta

- **Ningún número sale sin decir si es exacto o es un piso.** La biblioteca devuelve los anuncios
  del más nuevo al más viejo y corta la lista: si no se mira el total, se concluye que una página
  con 229 días de antigüedad «nació hoy». Pasó, y por eso está escrito en la skill.
- **La evidencia es la cohorte de 8 días, no el total de anuncios.** Una página con 380 activos y
  ninguno que pase la semana es un script quemando creativos.
- **Nada entra al top sin embudo verificado.** Si al hacer clic no hay una oferta, no hay nada que
  modelar — por meses que lleve corriendo.
- **Lo que valida un anuncio es el dolor, no el formato.** Una app que lleva un mes anunciándose no
  se descarta: dice que hay gente pagando por resolver ese problema. El formato del competidor es
  una decisión suya — ese mismo dolor se modela con un ebook.
