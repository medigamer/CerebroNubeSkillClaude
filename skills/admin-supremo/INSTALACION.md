# Instalación de Admin Supremo

## 1. Qué necesitás

| Qué | Para qué |
|---|---|
| **Claude Code** (terminal, app de escritorio o web) | corre la skill |
| **El conector de Meta Ads** conectado a tu cuenta | leer tus campañas y crear las nuevas. Se agrega desde los conectores de Claude (Meta Ads). Si no lo tenés, la skill funciona igual en **modo tabla**: le pegás la tabla del Administrador de Anuncios. |
| **Node.js ≥ 18** | la calculadora de veredictos (`scripts/veredicto.mjs`). Windows: `winget install OpenJS.NodeJS.LTS` · macOS: `brew install node` |

Ninguna llave, ningún pago, ninguna cuenta extra. La skill no usa Hotmart, Utmify ni nada fuera
de Meta.

## 2. Instalar con Claude Code (recomendado)

Guardá el zip en cualquier carpeta, abrí Claude Code y pegá (cambiando la ruta por la de tu zip):

> Instalá la skill admin-supremo que está en `"C:\Users\TU-USUARIO\Downloads\admin-supremo.zip"`:
> descomprimila en `~/.claude/skills/` (tiene que quedar la carpeta `~/.claude/skills/admin-supremo`),
> abrí su `SKILL.md`, corré `node tests/casos.mjs` para verificar que la calculadora anda, y hacé
> conmigo la configuración inicial (precio de mi producto, mercado, tracking, cuenta publicitaria).

Después no hace falta invocarla: decile *"revisá mis campañas"*, *"qué apago hoy"*,
*"montame una ABO de testeo para X con estos 5 videos"* y la skill entra sola.

## 3. Instalación manual

```bash
# descomprimir en ~/.claude/skills/admin-supremo
cd ~/.claude/skills/admin-supremo
node tests/casos.mjs          # "Todos los casos pasan"
node scripts/veredicto.mjs plantillas/entrada.example.json   # ejemplo de veredicto
```

La primera vez que le pidas algo, la skill te hace 4-5 preguntas y guarda `admin-supremo.json`
en tu carpeta de trabajo. Borrá ese archivo para reconfigurar.

## 4. Cómo se usa

- **Analizar:** *"revisá mis campañas de hoy"* → informe con un veredicto por conjunto (OFF,
  TRAMO hasta $X, MANTENER, ESPERAR, CANDIDATO A ESCALAR, REACTIVAR, ZONA GRIS, NO DECIDIBLE).
  La skill **propone**; si querés que apague algo, pedíselo y lo hace uno por uno con tu OK.
- **Montar:** *"montame una campaña de testeo para X con estos creativos"* → crea la ABO con la
  estructura del método y la deja **pausada** para que la revises y la prendas vos.
- **Escalar:** cuando el informe marque un candidato, *"montá la pre-escala del AD3 G2"*.
- **Todos los días:** una vez a la mañana, antes de tocar nada; y a las pocas horas de lanzar una
  tanda nueva.

## 5. Problemas frecuentes

| Síntoma | Qué pasó | Qué hacer |
|---|---|---|
| "No veo ninguna cuenta publicitaria" | El conector entró con otro perfil o no tenés rol en el Business Manager | Revisá con qué cuenta de Facebook iniciaste sesión y tu rol en la cuenta |
| Aparecen cuentas que no son tuyas | Tenés acceso por agencia o trabajo | Elegí la tuya; queda guardada |
| Funcionaba y dejó de funcionar | El acceso del conector caducó | Volvé a conectar el conector de Meta Ads |
| `node` no se encuentra | Node.js no está instalado o no está en el PATH | Instalalo (arriba) y reabrí la terminal |
| La skill no se activa sola | La frase no menciona campañas/anuncios/Meta | Decí "revisá mis campañas" o invocala con `/admin-supremo` |
