# CerebroNubeSkillClaude

Skills para Claude (formato `SKILL.md`).

| Skill | Para qué |
|---|---|
| [`cazar`](skills/cazar/SKILL.md) | Buscar productos winner en Facebook Ads Library y traer los mejores anunciantes. Su kit de caza automática está en [`kits/caza-auto-kit`](kits/caza-auto-kit/PROMPT.md). |
| [`auditor-supremo`](skills/auditor-supremo/SKILL.md) | Auditar una lista de infoproductos espiados, verificar cada anunciante contra el umbral y devolver el top 6 para modelar. |
| [`watch`](skills/watch/SKILL.md) | Ver un video (URL o archivo): baja con yt-dlp, saca cuadros con ffmpeg y la transcripción. |
| [`modelador-supremo`](skills/modelador-supremo/SKILL.md) | Modelar el infoproducto ganador de un competidor y lanzar una oferta superior de punta a punta. |
| [`checkout-impultienda`](skills/checkout-impultienda/SKILL.md) | Montar y verificar el checkout de un infoproducto en Impultienda y su embudo de upsells. |
| [`anunciante-supremo`](skills/anunciante-supremo/SKILL.md) | Crear anuncios verticales 9:16 a partir de cuatro plantillas de edición. |
| [`admin-supremo`](skills/admin-supremo/SKILL.md) | Analizar, optimizar y montar campañas de Meta Ads. |
| [`ebook-apimart`](skills/ebook-apimart/SKILL.md) | Convertir una landing de venta en el ebook PDF que promete, con imágenes de APIMART. |
| [`postpago-impultienda`](skills/postpago-impultienda/SKILL.md) | Diseñar y armar el backend post-pago en Impultienda: upsells, downsells y pantallas. |
| [`banner-checkout`](skills/banner-checkout/SKILL.md) | Crear, traducir o corregir el banner superior del checkout con un generador de imágenes por IA. |

Las que usan APIMART (`modelador-supremo`, `anunciante-supremo`, `ebook-apimart`) necesitan
`APIMART_API_KEY` en el entorno o en un `.env` (hay un `.env.example` donde corresponde; el `.env`
nunca se sube).

## Instalar una skill

- **Claude Code:** copiá la carpeta de la skill a `~/.claude/skills/` (personal) o a
  `.claude/skills/` dentro de un proyecto.
- **claude.ai:** comprimí la carpeta de la skill en un `.zip` y subila en Configuración → Capacidades → Skills.

## Estructura de `banner-checkout`

```
skills/banner-checkout/
├── SKILL.md                    # recorrido operativo (lo que lee Claude)
├── references/metodologia.md   # metodología completa, fuente de verdad
├── templates/prompt_caso_A.txt # molde de prompt: traducción
├── templates/prompt_caso_B.txt # molde de prompt: producto nuevo
└── scripts/medida_final.py     # reescala a 1738×905 sin recortar + prueba del círculo
```
