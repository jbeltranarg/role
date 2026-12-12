# Pendientes

Lista viva de tareas que no son del paso actual pero no queremos olvidar.
Se marca `[x]` al terminar una y se añaden nuevas según aparezcan.

## Siguiente bloque: ampliar el motor (etapa 1, parejas)
El motor ya funciona de principio a fin: máximo de sesiones, rotación (resultado
repetible) y observadores con la carga repartida. Falta, por orden:
1. **Equidad** (en curso, decisiones ya recogidas en la especificación 0.11): va entre el
   máximo de sesiones y la rotación. Dos pasadas: subir al peor tratado y luego maximizar
   la suma de satisfacciones. Hay que reordenar `solve_matching`.
2. **Rotación de observadores** (no repetir closer): decidir qué cuenta como "haberse
   juntado" para un observador (¿con el closer? el lead ni lo ve) y qué historial recibe
   el motor. Valorar después de las simulaciones.
3. **Simulaciones y tiempos** (15, 50, 500 usuarios). Ajustar los pesos de la equidad
   (closer 2, lead 1) y la mezcla del pasado (a partes iguales).

Decisiones que habrá que tomar:
- Cómo es el resultado final del motor (lista de sesiones, calendario por usuario).

## Pendientes
- [ ] Para la app: calcular la satisfacción reciente de cada usuario (número de 0 a 1 que se
  pasa al motor). Propuesta: promedio de los porcentajes semanales con decaimiento de la
  mitad cada semana, ignorando las semanas en que no pidió nada.
- [ ] Base de datos (Fase 2): diseñar el historial completo de sesiones (fecha, closer, lead,
  observador, escenario, resultado). Los no-shows se obtienen del resultado, sin tabla aparte.
- [ ] Decidir qué resultados cuentan para la rotación (propuesta: solo las sesiones
  realizadas) y que la app pase al motor solo esas, como lista de `PastMeeting`.
- [ ] Al medir tiempos, revisar `num_workers = 1` en `solve_matching` (un solo hilo, elegido
  para que los resultados sean repetibles). Se puede subir en producción si hace falta;
  `seed` seguiría sirviendo para las simulaciones.
- [ ] Con grupos grandes (500 usuarios), vigilar el número de sesiones candidatas: crece
  muy rápido y puede necesitar optimización.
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
- [x] Modelo CP-SAT con restricciones de solape y límites por rol (`engine/model.py`).
- [x] Objetivo de maximizar sesiones y `solve_matching` con resultados repetibles
  (un hilo y semilla fija).
- [x] Etapa 2: `assign_observers` (máximo de observadores y carga repartida) y
  `ScheduledSession` (`engine/observers.py`).
- [x] Rotación: `PastMeeting`, pesos por pareja y segunda pasada que minimiza repetir
  pareja sin quitar sesiones (`engine/rotation.py`, `engine/model.py`).
- [x] Sesiones de 45 minutos (3 casillas) y eliminada la prioridad closer > lead del
  objetivo (especificación 0.8).
- [x] Especificación 0.6: reparto de "las máximas posibles", observadores con el tiempo
  sobrante y petición que debe cuadrar con la disponibilidad.
