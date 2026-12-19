# CerebroNubeSkillClaude

Skills para Claude (formato `SKILL.md`).

| Skill | Para qué |
|---|---|
| [`banner-checkout`](skills/banner-checkout/SKILL.md) | Crear, traducir o corregir el banner superior del checkout con un generador de imágenes por IA. |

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
