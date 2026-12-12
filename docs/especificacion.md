# ROLE: especificación del producto

Versión 0.13, 12 de diciembre de 2026.

## 1. Visión y hoja de ruta
ROLE quiere ser el sitio de referencia para aprender y practicar ventas: una red social
de closers donde se hacen roleplays realistas y se conoce a otros profesionales.
Mercado inicial: hispanohablante.

Hoja de ruta:
1. **Validación** con un grupo privado de una formación de ventas.
2. **Formaciones:** ofrecer grupos privados a otras formaciones, de pago.
3. **Público general:** abrir la plataforma y añadir vídeos de formación, como alternativa o
   complemento a las formaciones high ticket.

Monetización: pendiente. Lo más probable es que la app sea de pago.

## 2. Problema
En las formaciones de ventas, los roleplays se organizan por WhatsApp: hay que pedir
compañero, la gente no contesta, las llamadas se llenan de gente y hay muchos plantones.
La fricción hace que se practique poco.

## 3. Propuesta de valor
El usuario dice cuándo puede y cuánto quiere practicar, y ROLE le organiza la semana.
No hay que buscar compañero ni coordinarse.

Diferencias con competidores (Role Play Tribe, RoleplayPal, que funcionan como un
marketplace donde buscas y reservas tú):
- Asignación automática semanal.
- Escenarios estructurados que simulan una llamada real.
- Economía de monedas que garantiza la reciprocidad.
- Observadores que dan feedback.
- Mercado hispanohablante.

## 4. Usuarios, grupos y alcance
- **Grupos privados:** cada formación tiene su grupo, y los emparejamientos se hacen dentro
  del grupo.
- **MVP:** un grupo privado de una formación de ventas (unas 50 personas, unas 15 activas).
- **Después:** modo público, una única red social para todos los usuarios, que convive con
  los grupos privados.
- Compartir el teléfono solo está disponible en grupos privados (ver sección 11).

## 5. Conceptos
- **Sesión:** un roleplay de 45 minutos entre un closer y un lead, con 0 o 1 observador.
- **Closer:** practica la venta. Paga 1 moneda por sesión.
- **Lead:** interpreta al cliente siguiendo su ficha. Cobra 1 moneda por sesión.
- **Observador:** asiste a la llamada sin ser visto y da feedback al closer al terminar.
  Es voluntario: ni paga ni cobra.
- **Disponibilidad:** franjas horarias en las que el usuario puede, en su zona horaria.
- **Petición semanal:** máximo de sesiones que el usuario quiere como closer, como
  lead y como observador; si quiere observador en sus sesiones; y su producto.
- **Escenario:** producto + perfil del lead (ver `docs/catalogo_escenarios.md`).
- **Ronda de emparejamiento:** ejecución semanal del motor que genera los calendarios.
- **Ledger:** registro de movimientos de monedas a partir del cual se calcula el saldo.

## 6. Flujo semanal (MVP)
1. Durante la semana, cada usuario puede ajustar su disponibilidad y su petición.
   Si no cambia nada, se mantiene la de la semana anterior.
2. **Sábado por la mañana:** ronda de emparejamiento para la semana siguiente.
3. Cada usuario recibe **su** calendario por correo. También está siempre visible en la app,
   con un botón para copiarlo y añadirlo a su calendario personal.
4. Con el calendario, cada uno recibe lo que necesita:
   - **Closer:** la **ficha de producto** completa y la **nota del setter**, con el nombre y
     el teléfono del lead, y quién le observa si hay observador. El lead no sabe que hay
     observador (ver sección 11).
   - **Lead:** su **ficha de perfil** (el papel que va a interpretar), las reglas del lead y
     **"Tu contexto"**: lo que sabría un lead real al entrar en la llamada (qué producto es,
     cómo llegó y lo que habló con el setter). La ficha completa del producto (precio,
     garantías, opciones de pago…) solo la recibe el closer.
   - **Observador:** nombre y teléfono del closer.
5. No hay aceptar, rechazar ni cancelar. Si alguien no puede asistir, lo habla con su
   compañero y cuenta como no-show suyo, con el coste en monedas correspondiente.
6. Sin recordatorios: el closer escribe al lead antes de la llamada, como en un
   seguimiento real previo a la llamada.
7. Se hace la llamada (fuera de la app).
8. Feedback de palabra al terminar.
9. Verificación de la sesión en la app (sección 10) y movimiento de monedas.

## 7. Petición semanal y disponibilidad
- La disponibilidad se define en el registro y se puede cambiar cada semana.
  Si no se cambia, se mantiene.
- Las cantidades por rol son **máximos**. Existe la opción "las máximas posibles".
  - Antes de llegar al motor, "las máximas posibles" se convierte en números normales.
    Primero se calcula `T`: cuántas sesiones de 45 minutos caben en total en la disponibilidad
    del usuario, sin solaparse (se cuenta bloque a bloque de casillas libres seguidas).
    Después se reparte `T`: closer = el menor entre las monedas disponibles y `T // 2`;
    lead = `T` menos el closer (si `T` es impar, la sesión sobrante va a lead).
    Ejemplo con `T = 8`: con 10 monedas, 4 closer y 4 lead; con 3 monedas, 3 y 5;
    con 0 monedas, 0 y 8.
  - Como observador, "las máximas posibles" no se reparte: los observadores se asignan
    después, con el tiempo que sobre (ver sección 13, etapa 2).
  - Al pedir observar, la app avisa: "Observarás en el tiempo que te quede libre tras tus
    sesiones como closer y lead".
- Al elegir las cantidades, la app muestra un mensaje que anima a pedir el mismo número
  como closer que como lead, sin obligar.
- Solo se pueden pedir sesiones como closer si el saldo es mayor que 0, y nunca más
  sesiones que monedas disponibles.
- **La petición debe cuadrar con la disponibilidad:** las sesiones pedidas como closer más
  las pedidas como lead no pueden superar `T` (las sesiones de 45 minutos que caben en la
  disponibilidad sin solaparse; ver "las máximas posibles" más abajo). La app avisa al
  usuario al rellenar la petición y vuelve a comprobarlo si cambia la disponibilidad de
  una petición guardada. El motor también lo comprueba y rechaza las peticiones
  imposibles. Las sesiones como observador no cuentan en la suma. El tope por monedas se
  aplica además en el motor, porque el saldo puede cambiar de una semana a otra.
- **Producto de la semana:** el closer elige entre su ficha de producto propia, un
  producto concreto del catálogo o uno aleatorio del catálogo. Sea cual sea, es el mismo
  para todas sus sesiones de esa semana, como una semana de lanzamiento.

## 8. Escenarios
Detalle completo en `docs/catalogo_escenarios.md`. Resumen:
- **Producto:** ficha propia (plantilla fija, con aviso de que el lead verá el tipo y
  sector, qué es y los orígenes posibles), uno concreto del catálogo o uno aleatorio del
  catálogo. Uno por semana.
- **Perfil del lead:** siempre aleatorio, del catálogo de perfiles. El closer no lo
  conoce. No se revela en la app: si quieren, lo comentan entre ellos al terminar.
- **Llamadas cualificadas:** el lead tiene el dinero, el tiempo y el problema. Es
  cerrable, pero no fácil.
- **Nota del setter** (solo el closer) y **"Tu contexto"** (solo el lead): se generan en
  cada sesión combinando frases fijas del producto y del perfil, sin LLM. Las frases del
  setter son las mismas en las dos, para que ambos sepan lo mismo de lo que se habló con
  el setter.
- El lead no elige: acepta el escenario que le toque.
- Plantillas y catálogo están pensados para ampliarse y mejorarse. Sin LLM en el MVP.

## 9. Economía de monedas
1. **Saldo inicial:** 10 monedas en el MVP (en el modo público, probablemente 3).
2. El closer paga 1 moneda al lead por cada sesión realizada.
3. El observador ni paga ni cobra.
4. Solo se puede pedir como closer si el saldo es mayor que 0, y como máximo tantas
   sesiones como monedas disponibles. Nadie puede gastar monedas que no tiene.
5. En la ronda, la moneda de cada sesión asignada queda retenida hasta que se verifica.
6. **Sesión realizada:** la moneda retenida pasa al lead.
7. **No-show del closer:** la moneda retenida pasa al lead.
8. **No-show del lead:** la moneda retenida vuelve al closer y, además, el lead
   transfiere 1 moneda al closer. Es el único caso en que un saldo puede quedar negativo.
   Con saldo 0 o negativo no se puede pedir como closer hasta recuperarse.
9. **No-show del observador:** sin consecuencias.
10. Las monedas solo se crean con el saldo inicial; todo lo demás son transferencias.
11. El saldo se calcula a partir del ledger; nunca se guarda como un número sobrescrito.

## 10. Verificación de sesiones
- Tras la hora de la sesión, la app pregunta al closer y al lead qué pasó:
  - Se hizo.
  - No se hizo: el closer no asistió.
  - No se hizo: el lead no asistió.
- Si coinciden, se aplica el movimiento de monedas correspondiente.
- Si no coinciden, se vuelve a preguntar a ambos, indicando que el compañero ha respondido
  otra cosa. Se repite hasta que coincidan.
- Si nunca coinciden, la sesión queda como **sin resolver** y las monedas siguen retenidas.
- Cada desacuerdo se registra en ambos usuarios, para detectar a quien acumula muchos.
- Pendiente: un sistema de verificación robusto para el modo público.

## 11. Comunicación y videollamada
- **Sin chat en la app** en el MVP.
- En el registro, casilla para aceptar compartir el teléfono, solo en grupos privados.
- El closer recibe el nombre y el teléfono del lead y es responsable de contactarle
  y enviarle el enlace de la videollamada.
- El observador recibe el nombre y el teléfono del closer y es responsable de pedirle el
  enlace.
- **Reglas de la llamada** (se muestran en la app; la videollamada ocurre fuera de ella):
  - El observador entra primero, con micrófono y cámara apagados.
  - El lead entra como en una llamada real, sin notar la presencia del observador.
  - El closer puede añadir su grabador de llamadas (por ejemplo, Fathom) si lo desea.

## 12. Feedback
- Al terminar la llamada, de palabra: lo da el observador si lo hay y, si no, el lead.
- Sin valoraciones ni puntuaciones entre usuarios en el MVP: los emparejamientos son
  aleatorios y todos están para practicar.
- Se reconsiderará cuando haya perfiles públicos.

## 13. Motor de emparejamiento
Implementación con OR-Tools, solver CP-SAT.

### Entradas
- Usuarios del grupo con su zona horaria.
- Disponibilidad, convertida a UTC. Las sesiones duran 45 minutos (3 casillas de 15), pero
  **no tienen que empezar en punto**: pueden empezar a cualquier hora de una rejilla de
  15 minutos (por ejemplo, de 13:15 a 14:00), siempre que la sesión completa quepa en la
  disponibilidad de ambos.
- Para cada usuario `u`:
  - Máximo como closer `s_u`, limitado por su saldo disponible.
  - Máximo como lead `b_u`.
  - Máximo como observador `o_u`.
  - Si quiere observador en sus sesiones.
- Historial de semanas anteriores: solo quiénes se juntaron y hace cuántas semanas. La
  app guarda el detalle completo (sección 14) y decide qué sesiones cuentan para la
  rotación.

### Formulación (programación con restricciones / lineal entera)
Etapa 1, parejas. Variables:
- `x[v, c, t]` = 1 si el usuario `v` vende al usuario `c` en una sesión que empieza en `t`.

Restricciones:
- `v ≠ c`, y ambos disponibles durante toda la hora que empieza en `t`.
- Una persona no puede estar en dos sesiones que se solapen, en cualquier rol.
- Sesiones como closer de `v` ≤ `s_v` (y 0 si su saldo es 0 o negativo).
- Sesiones como lead de `c` ≤ `b_c`.

Objetivo, por orden de prioridad:
1. Cumplir el máximo posible de sesiones pedidas. Cada sesión tiene exactamente un closer
   y un lead, así que cubrir sesiones como closer y como lead es el mismo número: por eso
   no hay prioridad entre los dos roles en este objetivo.
2. Equidad: si no se pueden cubrir todas las peticiones, el reparto sigue una regla de
   sentido común: **la primera sesión de cualquiera vale más que la segunda de cualquiera,
   y esa más que la tercera, etcétera**, sin mirar cuánto pidió cada uno. **No es una
   restricción**, es un criterio más: nunca se sacrifica cubrir más sesiones en total. Va
   antes que la rotación: evitar repetir pareja es menos importante que dejar a alguien
   sin sesiones.
   - **Una escalera por usuario**, contando todas sus sesiones (closer y lead juntas). El
     escalón `k` vale `1/k`, así que dar a alguien su primera sesión siempre es mejor que
     darle la segunda a otro. Lo pedido (los límites ya resueltos, limitados por monedas y
     por la disponibilidad) solo marca el tope de escalones. Se maximiza el valor total.
     Esto reparte de forma equilibrada, aunque no garantiza un reparto "perfecto" en todos
     los casos raros.
   - **Desempates**, dentro de un mismo escalón y por este orden:
     1. Quien peor lo ha pasado recientemente. La app pasa al motor, por usuario, un número
        entre 0 y 1 con su satisfacción reciente (opcional). Un usuario sin historial
        cuenta como 0, así que los usuarios nuevos tienen prioridad: conviene que su
        primera experiencia sea buena. Cómo se calcula ese número lo decide la app
        (propuesta: porcentaje de lo pedido que se consiguió, con decaimiento de la mitad
        cada semana). El pasado solo desempata: nunca permite saltarse un escalón.
     2. Quien pidió más sesiones. Dar la sesión del empate a quien pidió más acerca, a
        la larga, los porcentajes de satisfacción de unos y otros.
   - El porcentaje de lo pedido que se consigue sigue siendo la métrica para evaluar el
     motor en las simulaciones.
3. Rotación: penalizar repetir pareja. **No es una restricción**: si no hay alternativa, se
   repite. Penalización con decaimiento: una pareja que coincidió hace `k` semanas penaliza
   `0,5^(k-1)` por cada vez (1 la semana pasada, 0,5 hace dos, 0,25 hace tres…). Se adapta
   sola al tamaño del grupo. Una pareja son las dos personas, sin importar quién fue
   closer y quién lead. Repetir pareja dentro de la misma semana también se penaliza: la
   segunda sesión y las siguientes entre las mismas dos personas penalizan 1, como si
   hubieran coincidido la semana pasada.

Los objetivos se resuelven por orden de prioridad: cada uno solo se optimiza entre las
soluciones que no empeoran los anteriores (por ejemplo, la equidad se optimiza entre las
soluciones que cubren al menos el máximo de sesiones posible, y la rotación entre las que
además no empeoran la equidad). Ideas para revisar tras las simulaciones: que las
sesiones como closer pesen más que las de lead en la escalera.

Etapa 2, observadores. Variables:
- `y[o, s]` = 1 si el usuario `o` observa la sesión `s`.

Restricciones:
- Solo en sesiones de closers que quieren observador.
- Máximo 1 observador por sesión.
- `o` disponible durante toda la sesión y sin otra sesión que se solape.
- Sesiones observadas por `o` ≤ `o_o`.

Objetivo: maximizar los observadores asignados. Entre las asignaciones con el máximo de
observadores, se elige la que reparte mejor la carga: se minimiza el mayor número de
sesiones que observa una misma persona (con 5 sesiones y 5 observadores disponibles,
cada uno observa una). La rotación de observadores (no repetir closer) queda para más
adelante.

Los observadores solo usan el tiempo que sobra tras la etapa 1: observar es voluntario y
de menor prioridad que practicar como closer o lead. Quien llena su horario con sesiones
no tendrá hueco para observar. Si en las simulaciones quedan demasiadas sesiones sin
observador pese a haberlo pedido, se estudiará calcular parejas y observadores a la vez.

Sin límite de sesiones por día: el límite lo marcan la disponibilidad y la petición.

### Salida
Calendario de cada usuario: sesiones con fecha y hora en su zona horaria, rol, compañero y
escenario.

El motor (`run_round`) devuelve la lista completa de sesiones, cada una con su closer,
su lead, su casilla de inicio y su observador si lo tiene. De ahí se saca el calendario
de cada persona (`calendar_for`): casilla de inicio, rol y compañero. La fecha y hora en
la zona horaria del usuario y el escenario los añade la app.

### Métricas de evaluación (simulaciones)
- Porcentaje de sesiones pedidas que se cubren, por rol.
- Rotación: proporción de parejas repetidas.
- Equidad: distribución del cumplimiento entre usuarios.
- Tiempo de cálculo según el tamaño del grupo (15, 50, 500 usuarios…).

### Versión 2
Reoptimización incremental: recolocar sesiones de forma continua ante no-shows o cambios.

## 14. Datos que se guardan
- Usuarios, grupos, disponibilidad y peticiones semanales.
- **Historial de sesiones** de cada usuario: fecha, rol, compañero, observador, escenario y
  resultado. Sirve para el motor (rotación) y como registro personal. Los no-shows no
  tienen registro aparte: se obtienen del resultado de cada sesión.
- **Ledger** de monedas.
- **Desacuerdos** en la verificación, por usuario.

## 15. Alcance del MVP
Entra:
- Registro y perfil, con consentimiento para compartir el teléfono.
- Grupo privado.
- Disponibilidad y petición semanal (con producto de la semana).
- Ronda semanal del sábado y calendario por correo y en la app.
- Fichas de escenario, nota del setter y "Tu contexto".
- Economía de monedas con ledger.
- Verificación de sesiones.
- Historial de sesiones.

Después:
- Modo público y red social (perfiles, mensajes, valoraciones).
- Verificación de asistencia robusta.
- Reoptimización continua.
- Recordatorios.
- Google Calendar.
- Videollamada integrada.
- Fichas generadas con LLM.
- Vídeos de formación.
- Monetización.

## 16. Fases técnicas
1. Motor en Python con OR-Tools, tests y simulaciones.
2. Base de datos y API (Supabase y FastAPI).
3. Web (Next.js y Vercel).
4. Extras y analítica.

## 17. Decisiones pendientes
El MVP no tiene decisiones pendientes. Quedan abiertas para el modo público:
- Verificación de asistencia robusta.
- Monetización.
- Saldo inicial (propuesta: 3).
