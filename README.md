# CerebroNubeSkillClaude

El cerebro del negocio y sus skills, para trabajar en la nube con Claude Code.

| Carpeta | Qué hay |
|---|---|
| `Cerebro/` | La memoria del negocio (manual `CLAUDE.md`, wiki, cazas, log). |
| `Productos/` | La carpeta fuente de cada producto (plantilla + ejemplo). |
| `.claude/skills/` | Las skills: se cargan solas en cada sesión sobre este repo. |
| `Cerebro/tareas/` | Los prompts de la caza automática (una tarea programada por mercado). |
| `kits/` | Los kits originales (instaladores y guías), como referencia. |

## Skills

| Skill | Para qué |
|---|---|
| [`cazar`](.claude/skills/cazar/SKILL.md) | Buscar productos winner en Facebook Ads Library y traer los mejores anunciantes. Su kit de caza automática está en [`kits/caza-auto-kit`](kits/caza-auto-kit/PROMPT.md). |
| [`auditor-supremo`](.claude/skills/auditor-supremo/SKILL.md) | Auditar una lista de infoproductos espiados, verificar cada anunciante contra el umbral y devolver el top 6 para modelar. |
| [`watch`](.claude/skills/watch/SKILL.md) | Ver un video (URL o archivo): baja con yt-dlp, saca cuadros con ffmpeg y la transcripción. |
| [`modelador-supremo`](.claude/skills/modelador-supremo/SKILL.md) | Modelar el infoproducto ganador de un competidor y lanzar una oferta superior de punta a punta. |
| [`checkout-impultienda`](.claude/skills/checkout-impultienda/SKILL.md) | Montar y verificar el checkout de un infoproducto en Impultienda y su embudo de upsells. |
| [`anunciante-supremo`](.claude/skills/anunciante-supremo/SKILL.md) | Crear anuncios verticales 9:16 a partir de cuatro plantillas de edición. |
| [`admin-supremo`](.claude/skills/admin-supremo/SKILL.md) | Analizar, optimizar y montar campañas de Meta Ads. |
| [`ebook-apimart`](.claude/skills/ebook-apimart/SKILL.md) | Convertir una landing de venta en el ebook PDF que promete, con imágenes de APIMART. |
| [`postpago-impultienda`](.claude/skills/postpago-impultienda/SKILL.md) | Diseñar y armar el backend post-pago en Impultienda: upsells, downsells y pantallas. |
| [`banner-checkout`](.claude/skills/banner-checkout/SKILL.md) | Crear, traducir o corregir el banner superior del checkout con un generador de imágenes por IA. |

Las que usan APIMART (`modelador-supremo`, `anunciante-supremo`, `ebook-apimart`) necesitan
`APIMART_API_KEY` en el entorno o en un `.env` (hay un `.env.example` donde corresponde; el `.env`
nunca se sube).

## Usar las skills fuera de este repo

- **Claude Code en tu PC:** copiá la carpeta de la skill a `~/.claude/skills/`.
- **claude.ai:** comprimí la carpeta de la skill en un `.zip` y subila en Configuración → Capacidades → Skills.

## Estructura de `banner-checkout`

```
.claude/skills/banner-checkout/
├── SKILL.md                    # recorrido operativo (lo que lee Claude)
├── references/metodologia.md   # metodología completa, fuente de verdad
├── templates/prompt_caso_A.txt # molde de prompt: traducción
├── templates/prompt_caso_B.txt # molde de prompt: producto nuevo
└── scripts/medida_final.py     # reescala a 1738×905 sin recortar + prueba del círculo
```
