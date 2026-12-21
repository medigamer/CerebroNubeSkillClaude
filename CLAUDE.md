# CerebroNube — el cerebro del negocio, en la nube

Este repo es la casa del negocio: el **cerebro** (memoria), los **productos** y las **skills**.
Las sesiones arrancan en la raíz del repo, no dentro de `Cerebro/`.

- `Cerebro/` — el cerebro. Su manual completo está abajo (importado de `Cerebro/CLAUDE.md`).
  Las rutas del manual son relativas a `Cerebro/`: `..\Productos\` es `Productos/` en la raíz.
  Donde el manual escribe rutas con `\`, en la nube se usan con `/`.
- `Productos/` — la carpeta fuente de cada producto (hermana de `Cerebro/`).
- `.claude/skills/` — las skills; se cargan solas en cada sesión sobre este repo.
- `Cerebro/tareas/` — los prompts de las tareas programadas (caza automática por mercado).

## Reglas de la nube

- El contenedor se borra al cerrar la sesión: **todo cambio al cerebro se guarda con commit y push**.
  El dueño autorizó subir directo a `main` los cambios del cerebro (`Cerebro/`, `Productos/`).
  Antes de empezar, `git pull` de `main`; si el push se rechaza, `git pull --rebase` y otra vez push.
- Navegador: el MCP `playwright` del repo (herramientas `browser_*`). Reemplaza al navegador integrado
  y a Claude in Chrome donde una skill los nombre.
- Claves (APIMART y otras): nunca en archivos del repo ni en el chat. Viven en el entorno de la nube.
- Impultienda y Shopify piden el inicio de sesión del dueño: esas partes las hace él.

## Manual del cerebro

@Cerebro/CLAUDE.md
