# Pendientes

Lista viva de tareas que no son del paso actual pero no queremos olvidar.
Se marca `[x]` al terminar una y se añaden nuevas según aparezcan.

## Siguiente bloque: el modelo CP-SAT del motor (etapa 1, parejas)
Ya está definida la entrada del motor (`User`, `WeeklyRequest`, `resolve_limits`).
Empezar con una versión mínima y ampliar poco a poco. Orden propuesto:
1. Sesiones candidatas: para cada pareja (closer, lead) distinta y cada casilla de inicio
   `t`, es candidata si ambos pueden empezar en `t` (`can_start`). Decidir cómo
   representar una sesión (una `dataclass`).
2. Variables `x[v, c, t]` (1 si `v` vende a `c` empezando en `t`).
3. Restricciones: nadie en dos sesiones que se solapen (en cualquier rol), sesiones como
   closer ≤ `limits.closer`, como lead ≤ `limits.lead`.
4. Objetivo: maximizar el número total de sesiones (cubre closer y lead a la vez).
5. Test con un caso pequeño (por ejemplo, 3 usuarios) y con el resultado conocido.
6. Más adelante: rotación (penalizar parejas repetidas), equidad, etapa 2 (observadores),
   simulaciones y tiempos.

Decisiones que habrá que tomar al empezar:
- Cómo combinar en el objetivo el número de sesiones, la rotación y la equidad (pesos en
  un solo objetivo, o resolver en varias pasadas). En la equidad, el porcentaje de closer
  pesa más que el de lead (peso por decidir).
- Cómo es el resultado del motor (lista de sesiones, calendario por usuario).

## Pendientes
- [ ] Definir en `docs/especificacion.md` cuándo empieza la semana de las casillas
  (ahora el código asume: casilla 0 = lunes 00:00 UTC) y cómo se pasa la zona horaria a UTC.
- [ ] Para la app: convertir el rango que elige el usuario (de 15 en 15 minutos) a casillas.
- [ ] Para la app: avisar si closer + lead supera `T`, y volver a comprobarlo al cambiar la
  disponibilidad de una petición guardada.
- [ ] Para la app: mensaje al pedir observar ("Observarás en el tiempo que te quede libre…").
- [ ] Crear un `README.md` para el repositorio.
- [ ] Elegir una licencia (un repo público sin licencia significa "todos los derechos reservados").
- [ ] Añadir una sección "Comandos" a `CLAUDE.md` (activar el entorno, ejecutar pytest).
- [ ] Añadir una descripción al repositorio en GitHub.

## Hechos
- [x] Entorno virtual, OR-Tools y pytest, paquete `engine` y test de humo (paso 1.1).
- [x] Repositorio público en GitHub con correo privado noreply.
- [x] Test de CP-SAT con un modelo mínimo (`tests/test_cpsat_basico.py`).
- [x] Disponibilidad en casillas de 15 minutos: `can_start` y `max_sessions` (`engine/availability.py`).
- [x] `User` y `WeeklyRequest`, con validaciones (`engine/models.py`).
- [x] Límites de sesiones: `split_max_sessions` y `resolve_limits` (`engine/session_limits.py`).
- [x] Sesiones candidatas: `Session`, `possible_starts` y `candidate_sessions` (paso 1 del motor).
- [x] Sesiones de 45 minutos (3 casillas) y eliminada la prioridad closer > lead del
  objetivo (especificación 0.8).
- [x] Especificación 0.6: reparto de "las máximas posibles", observadores con el tiempo
  sobrante y petición que debe cuadrar con la disponibilidad.
