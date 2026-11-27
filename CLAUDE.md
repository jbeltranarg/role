# ROLE

ROLE es una plataforma web (futura red social para closers y profesionales de ventas) que organiza
automáticamente roleplays de ventas entre personas. Cada usuario indica su disponibilidad
y cuántas sesiones quiere como closer, lead u observador, y un motor de
emparejamiento genera su calendario semanal.

Documentación (fuente de verdad del proyecto, léela antes de proponer cambios):
- `docs/especificacion.md`: funcionamiento, reglas, alcance del MVP y formulación del motor.
- `docs/catalogo_escenarios.md`: fichas de productos, perfiles de lead y reglas del lead.

## Estado actual
Fase 1: motor de emparejamiento en Python como paquete independiente.
Todavía no hay base de datos, API ni web.
El MVP se probará con un grupo privado de una formación de ventas.

## Stack
- Fase 1: Python 3.11, OR-Tools (solver CP-SAT), pytest, notebooks de simulación.
- Fase 2: Supabase (Postgres, auth) y FastAPI.
- Fase 3: Next.js desplegado en Vercel.
- Entorno: Windows, PowerShell, VS Code.

## Reglas de trabajo (importante)
- No ejecutes, crees, modifiques ni borres nada sin mi confirmación explícita, salvo que
  te lo haya pedido explícitamente en ese mismo mensaje.
- Estoy aprendiendo: soy estudiante de 2º de Ciencia de Datos, con nivel principiante en
  Python, Git, SQL y desarrollo web. Explica cada decisión en lenguaje sencillo e indica
  qué alternativas había.
- Cambios pequeños y revisables, una cosa cada vez.
- Antes de ejecutar cualquier comando de Git, explica qué hace y por qué.
- En las partes clave del motor, ofréceme escribir yo un primer intento antes de hacerlo tú.
- Si algo de la especificación es ambiguo, contradictorio o está pendiente, pregúntame en
  lugar de suponer.
- Si tomamos una decisión nueva, propón actualizar `docs/especificacion.md`.
- Responde siempre en español.

## Convenciones
- Código (variables, funciones, clases) en inglés; comentarios y documentación en español.
- Type hints en todas las funciones.
- Toda lógica nueva del motor va acompañada de tests con pytest.
- Commits pequeños, con mensajes claros en español y en imperativo
  (por ejemplo: "Añade restricción de disponibilidad al motor").

## Estructura prevista
- `engine/`: paquete del motor de emparejamiento.
- `tests/`: tests con pytest.
- `notebooks/`: simulaciones y análisis.
- `docs/`: especificación, catálogo de escenarios y registro de decisiones.
