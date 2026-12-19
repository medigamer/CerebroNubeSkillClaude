# CerebroNubeSkillClaude

Skills para Claude (formato `SKILL.md`).

| Skill | Para qué |
|---|---|
| [`banner-checkout`](skills/banner-checkout/SKILL.md) | Crear, traducir o corregir el banner superior del checkout con un generador de imágenes por IA. |
| [`investigador-supremo`](skills/investigador-supremo/SKILL.md) | Cruzar todo lo activo en Meta Ads con las ventas reales de la pasarela y decidir qué apagar, observar, mantener o surfear (incluye CBO madre). Solo ejecuta con OK. |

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

## Estructura de `investigador-supremo`

```
skills/investigador-supremo/
├── SKILL.md                          # recorrido operativo (lo que lee Claude)
├── LEEME.txt · INSTALACION.md        # instalación y uso para el usuario
├── metodo/                           # preparación, fuentes de ventas y método de investigación
├── kit/kit-atribucion-por-anuncio.md # instala el trackeo por anuncio si falta
├── plantillas/                       # molde del informe y config de ejemplo
├── scripts/                          # volcado de ventas, cruce, cobertura, estado, Hotmart sck
└── tests/                            # casos.py (20) y casos_cobertura.py (9)
```

Tests: `python -X utf8 skills/investigador-supremo/tests/casos.py`
