# Admin Supremo

Skill de Claude Code que **analiza y monta campañas de Meta Ads** con la metodología de Franco
(Ancla y Luz) para infoproductos: testeo en ABO, pre-escala en Pocket, escalado en Cost Cap; y la
lectura diaria conjunto por conjunto (piso de gasto, CPM/CTR/CPC por mercado, pagos iniciados
sobre visitas, ROAS por ventanas, techo del 50 % del precio).

- Solo necesita el **conector de Meta Ads** (o una tabla pegada).
- **Propone**; ejecuta solo si se lo pedís, acción por acción.
- Instalación: `INSTALACION.md`. Método: `metodo/`. Calculadora: `scripts/veredicto.mjs`.

```
admin-supremo/
├── SKILL.md                      # el comportamiento
├── INSTALACION.md · README.md · LEEME.txt
├── metodo/
│   ├── analisis.md               # árbol de decisión completo
│   ├── estructuras.md            # pipeline y parámetros de montaje
│   ├── api-meta.md               # cómo leer y crear con el conector
│   └── cerebro.md                # el cerebro del alumno: qué leer, qué guardar
├── plantillas/
│   ├── informe.md                # forma fija del informe
│   ├── entrada.example.json      # entrada de la calculadora
│   └── admin-supremo.example.json# configuración del usuario
├── scripts/veredicto.mjs         # la aritmética del método
└── tests/casos.mjs               # casos reales que la fijan
```
