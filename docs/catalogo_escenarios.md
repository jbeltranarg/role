# ROLE · Catálogo inicial de escenarios

Versión 0.3 · Borrador para revisar. Pensado para mejorarse con el feedback de closers reales.

## 1. Cómo funciona un escenario

Un escenario se forma combinando dos fichas:

- **Producto:** el closer usa su ficha propia, elige uno concreto del catálogo o recibe uno aleatorio. Es el mismo para todas sus sesiones de la semana.
- **Perfil de lead:** siempre aleatorio. El closer no lo conoce; si quieren, lo comentan al terminar la llamada.

Todos los perfiles son compatibles con todos los productos. El **producto** es lo que vende el closer. El **perfil** es el papel que interpreta el lead: cómo se comporta y qué le mueve. Cuando el producto es B2B, donde el perfil dice "pareja" se lee "socio" o "dirección".

Cada uno recibe dos cosas (detalle en la sección 3):

| Closer | Lead |
|---|---|
| **Ficha de producto** | **Ficha de perfil** |
| **Nota del setter** | **Tu contexto** |

La nota del setter y "Tu contexto" se generan en cada sesión a partir de las dos fichas, sin LLM.

Principio de diseño: todas las llamadas son **cualificadas**. El lead tiene el dinero (aunque le parezca mucho), tiene tiempo y el problema es real. Es **cerrable, pero no fácil**: cada perfil tiene una "llave", y si el closer la encuentra y gestiona bien la llamada, compra.

## 2. Reglas generales del lead

Se envían a todo lead junto con su ficha de perfil y su contexto.

1. **Estás cualificado.** Tienes el dinero, el tiempo y el problema. No uses "no tengo dinero" como salida falsa, salvo que tu perfil lo indique como objeción que esconde otra cosa.
2. **Eres cerrable.** Tu perfil indica qué necesitas para comprar. Si el closer lo consigue, compras. Si no, no compras ("me lo pienso", "ya te diré").
3. **Ni fácil ni imposible.** No compres a los cinco minutos. Tampoco saques objeciones nuevas sin fin cuando el closer ya ha resuelto bien la real.
4. **Coherencia.** Improvisa los detalles de tu vida a partir de tu perfil, tu motivación de fondo y tu contexto, y mantén lo que vayas diciendo.
5. **No reveles tu perfil** durante la llamada. Al final, si quieres, puedes contarlo.
6. **Promesas imposibles.** Si el closer te garantiza resultados o promete algo que suena demasiado bueno para ser verdad, empiezas a desconfiar.
7. **Sé una persona, no un examinador.** Reacciona como reaccionaría alguien real, con sus dudas y emociones.
8. **Al terminar, sal del personaje** y da tu feedback.

## 3. Plantillas

### Ficha de producto

| Campo | Descripción |
|---|---|
| Tipo y sector | B2C o B2B, y nicho |
| Precio | Precio y opciones de pago |
| Qué es | Formato, duración y qué incluye |
| Cliente ideal | Quién compra y en qué situación está |
| Dolores típicos | Qué le pasa al cliente |
| Alternativas / competencia | Contra qué compite el producto: otras soluciones que el cliente puede elegir |
| Objeciones del nicho | Las que más se repiten en este mercado |
| Lo que el closer puede usar | Garantías, pruebas, facilidades |
| No se puede prometer | Límites éticos y legales de la venta |
| Origen del lead | Canales por los que llegan los leads (varias opciones) |
| Frases del setter (interno) | 3 frases objetivas de contexto del producto. No se muestran en la ficha: se usan en la nota del setter y en "Tu contexto" |

La ficha propia de un usuario usa exactamente estos campos. Las frases del setter son opcionales: si las deja vacías, la nota solo lleva la frase del perfil. Aviso al rellenarla: el lead verá el tipo y sector, qué es y los orígenes posibles.

### Qué recibe cada uno

- **Closer:**
  1. **Ficha de producto:** todos los campos, menos las frases internas del setter.
  2. **Nota del setter** (ver más abajo).
- **Lead:**
  1. **Ficha de perfil:** el papel que va a interpretar, menos las frases internas del setter. Junto con las reglas generales del lead.
  2. **Tu contexto** (ver más abajo). La ficha completa del producto (precio, garantías, opciones de pago…) solo la recibe el closer.

### Ficha de perfil de lead

| Campo | Descripción |
|---|---|
| Rasgos | Estilo aproximado (DISC), racional o emocional, energía, facilidad para conectar, dificultad |
| Motivación de fondo | Lo que mueve al lead en la vida. Le da el porqué de querer el producto, sea cual sea |
| Cómo te comportas | Pautas de actuación |
| Lo que dices | La objeción que verbalizas |
| Lo que de verdad te frena | La objeción real, que el closer tiene que descubrir |
| Cuándo aparece | Momento de la llamada |
| Compras si | La "llave" del perfil |
| Te enfrías si | Lo que hace perder la venta |
| Frases del setter (interno) | 3 frases genéricas de lo que el setter pudo notar, sin revelar el perfil y válidas para cualquier producto. No se muestran en la ficha: se usan en la nota del setter y en "Tu contexto" |

Rasgos usados:

- **Estilo DISC:** D (dominante, va a resultados), I (influyente, sociable), S (estable, prudente con el cambio), C (concienzudo, analítico).
- **Dificultad:** ●○○ asequible · ●●○ media · ●●● exigente.
- **Motivación de fondo:** seguridad, estatus y reconocimiento, libertad, pertenencia o superación personal. Son universales: encajan con cualquier producto.

### Nota del setter

La ve solo el closer. Se genera en cada sesión:

- **Lead:** nombre y teléfono reales del compañero (grupos privados), para escribirle antes de la llamada.
- **Producto:** el producto por el que se interesó.
- **Origen:** por confirmar, con las opciones del campo "Origen del lead". El closer lo pregunta en la llamada.
- **Cualificación:** dispone del dinero ✔ · dispone de tiempo ✔.
- **Comentarios del setter:** una frase al azar de las del producto y otra al azar de las del perfil.

La situación concreta del lead y su objetivo no aparecen: descubrirlos es trabajo del closer.

Ejemplo (P01 + C06):

> **Lead:** [nombre] · [teléfono]
> **Producto:** Transformación física en 12 semanas
> **Origen:** por confirmar (anuncio en Instagram, reel de TikTok o recomendación de un cliente)
> Dinero ✔ · Tiempo ✔
> **Comentarios del setter:** "Rellenó el formulario de aplicación con bastante detalle." "Comentó que lo suele consultar todo en casa."

### Tu contexto

Lo ve solo el lead. Es lo que sabe antes de entrar en la llamada:

- **Te interesas por:** nombre del producto, tipo y sector, y qué es.
- **Cómo llegaste:** las opciones del campo "Origen del lead". Elige la que quieras.
- **Lo que hablaste con el setter:** las mismas dos frases que aparecen en la nota del setter de esa sesión.

Ejemplo (P01 + C06):

> **Te interesas por:** Transformación física en 12 semanas (B2C · Fitness). Plan de entrenamiento y nutrición personalizado, revisión semanal con coach, app de seguimiento y comunidad.
> **Cómo llegaste** (elige una): anuncio en Instagram, reel de TikTok o recomendación de un cliente.
> **Lo que hablaste con el setter:** "Rellenó el formulario de aplicación con bastante detalle." "Comentó que lo suele consultar todo en casa."

---

## 4. Productos (20)

Dieciséis B2C y cuatro B2B. Los precios son orientativos, en línea con las ofertas high ticket actuales.

### P01 · Transformación física en 12 semanas
- **Tipo:** B2C · Fitness
- **Precio:** 1.500 € o 3 × 550 €
- **Qué es:** plan de entrenamiento y nutrición personalizado, revisión semanal con coach, app de seguimiento y comunidad.
- **Cliente ideal:** 30-50 años, trabajo y familia, ha perdido la forma y la autoestima física.
- **Dolores típicos:** no se reconoce en las fotos, poca energía, ropa que no le vale, empieza y abandona.
- **Alternativas / competencia:** dietas de internet, apps de entrenamiento, gimnasio por libre, entrenador personal presencial.
- **Objeciones del nicho:** "puedo hacerlo solo", "no tengo tiempo", "ya lo intenté".
- **Lo que el closer puede usar:** si cumples el 90 % de los check-ins y no hay progreso medible a las 6 semanas, 4 semanas extra gratis; casos de clientes con vida parecida.
- **No se puede prometer:** kilos concretos ni resultados garantizados.
- **Origen del lead:** anuncio en Instagram, reel de TikTok, recomendación de un cliente.
- **Frases del setter (interno):** "Vio varios vídeos de antes y después de clientes antes de pedir la llamada." · "Rellenó el formulario de aplicación con bastante detalle." · "Pidió la llamada a las pocas horas de ver el anuncio."

### P02 · Nutrición y equilibrio hormonal para mujeres de más de 40
- **Tipo:** B2C · Salud y nutrición
- **Precio:** 2.200 € o 4 × 600 €
- **Qué es:** programa de 4 meses con nutricionista, entrenadora de fuerza y sesiones grupales semanales.
- **Cliente ideal:** mujer de 40-55 años en perimenopausia que nota cambios de peso, sueño y energía.
- **Dolores típicos:** gana peso sin cambiar nada, duerme mal, se siente "otra persona".
- **Alternativas / competencia:** dietas restrictivas, suplementos, nutricionista generalista, apps de conteo de calorías.
- **Objeciones del nicho:** "esto es cosa de la edad", "mi médico no le da importancia", "es caro".
- **Lo que el closer puede usar:** equipo de profesionales titulados; comunidad de mujeres en la misma etapa.
- **No se puede prometer:** curar o tratar síntomas médicos. No sustituye al médico.
- **Origen del lead:** webinar gratuito, anuncio en Facebook, recomendación de una amiga.
- **Frases del setter (interno):** "Asistió al webinar completo y se quedó a las preguntas." · "Descargó la guía gratuita sobre la perimenopausia." · "En el formulario marcó el descanso como su principal preocupación."

### P03 · Mentoría de trading de 6 meses
- **Tipo:** B2C · Finanzas
- **Precio:** 3.500 € o 6 × 650 €
- **Qué es:** método de trading en índices, clases en directo, revisión de la operativa propia, sala de trading y comunidad.
- **Cliente ideal:** 25-45 años, asalariado, lleva meses operando por su cuenta con resultados irregulares.
- **Dolores típicos:** pierde dinero por operar con emociones, sin método, sin gestión del riesgo.
- **Alternativas / competencia:** cursos baratos, señales de Telegram, contenido gratuito de YouTube, fondos y gestores de inversión.
- **Objeciones del nicho:** "esto está lleno de estafas", "ya he perdido dinero", "¿cuánto ganan tus alumnos?".
- **Lo que el closer puede usar:** foco en gestión del riesgo y psicología; revisión real de operaciones; mentores que muestran su operativa.
- **No se puede prometer:** rentabilidad ni ingresos concretos. El trading tiene riesgo de pérdida.
- **Origen del lead:** canal de YouTube, anuncio en Instagram, grupo gratuito de Telegram.
- **Frases del setter (interno):** "Lleva meses viendo los directos del canal." · "Está en el grupo gratuito de Telegram." · "En el formulario indicó que ya opera con una cuenta real."

### P04 · Finanzas personales e inversión para asalariados
- **Tipo:** B2C · Finanzas personales
- **Precio:** 1.900 € o 3 × 690 €
- **Qué es:** 3 meses para ordenar las finanzas: presupuesto, fondo de emergencia, inversión indexada a largo plazo y fiscalidad básica.
- **Cliente ideal:** 28-45 años, buen sueldo pero no ahorra o tiene el dinero parado en el banco.
- **Dolores típicos:** llega justo a fin de mes, inflación, ansiedad por el futuro y la jubilación.
- **Alternativas / competencia:** asesor del banco, libros y podcasts gratuitos, apps de ahorro, roboadvisors.
- **Objeciones del nicho:** "me lo explica mi banco gratis", "es mucho para aprender a ahorrar".
- **Lo que el closer puede usar:** plan personal al terminar; el coste del dinero parado frente a la inflación.
- **No se puede prometer:** rentabilidades concretas. No es asesoramiento financiero regulado.
- **Origen del lead:** newsletter, TikTok, podcast.
- **Frases del setter (interno):** "Está suscrito a la newsletter desde hace meses." · "Descargó la plantilla gratuita de presupuesto." · "Pidió la llamada tras un vídeo sobre la jubilación."

### P05 · Tu primer piso de rentabilidad en 6 meses
- **Tipo:** B2C · Inversión inmobiliaria
- **Precio:** 4.500 € o 5 × 990 €
- **Qué es:** acompañamiento hasta la compra: análisis de zonas, financiación, negociación y red de colaboradores (reformistas, gestores).
- **Cliente ideal:** 30-45 años, con 30.000-60.000 € ahorrados, quiere un ingreso extra por alquiler.
- **Dolores típicos:** no sabe por dónde empezar, miedo a equivocarse en una compra grande.
- **Alternativas / competencia:** agencia inmobiliaria tradicional, cursos online baratos, invertir por su cuenta con portales, fondos inmobiliarios.
- **Objeciones del nicho:** "el mercado está muy caro", "¿y si no encuentro piso?", "un inmobiliario me ayuda gratis".
- **Lo que el closer puede usar:** el acompañamiento continúa hasta la compra aunque pasen los 6 meses; casos con números reales.
- **No se puede prometer:** una rentabilidad concreta ni encontrar un piso en un plazo fijo.
- **Origen del lead:** podcast, webinar, anuncio en YouTube.
- **Frases del setter (interno):** "Escucha el podcast desde hace tiempo." · "Usó la calculadora de rentabilidad de la web." · "Asistió a la masterclass gratuita sobre el primer piso."

### P06 · Mentoría de ecommerce en Amazon
- **Tipo:** B2C · Emprendimiento online
- **Precio:** 3.000 € o 4 × 800 €
- **Qué es:** 6 meses, desde la elección del producto hasta el lanzamiento con marca propia: proveedores, logística y publicidad.
- **Cliente ideal:** 25-40 años, quiere un negocio propio sin dejar todavía su trabajo.
- **Dolores típicos:** depende de un sueldo, siente que el tiempo pasa sin construir nada suyo.
- **Alternativas / competencia:** dropshipping, otras mentorías de ecommerce, cursos gratuitos de YouTube, tienda propia con Shopify.
- **Objeciones del nicho:** "Amazon está saturado", "además necesito dinero para el inventario".
- **Lo que el closer puede usar:** validación del producto antes de comprar stock; comunidad de vendedores de Amazon activos.
- **No se puede prometer:** ventas ni ingresos. El inventario (3.000-5.000 €) es una inversión aparte y hay que decirlo.
- **Origen del lead:** anuncio en YouTube, webinar, Instagram.
- **Frases del setter (interno):** "Vio el webinar gratuito sobre marca propia." · "Preguntó por chat cuántas horas a la semana hacen falta." · "Descargó la guía de cómo elegir producto."

### P07 · Formación de closer remoto con bolsa de empleo
- **Tipo:** B2C · Carrera profesional
- **Precio:** 2.500 € o 5 × 550 €
- **Qué es:** 3 meses de formación en ventas high ticket, roleplays, certificación y acceso a ofertas de trabajo como closer.
- **Cliente ideal:** 20-35 años, trabajo que no le llena, quiere trabajar en remoto con ingresos variables.
- **Dolores típicos:** sueldo estancado, horarios rígidos, sensación de no avanzar.
- **Alternativas / competencia:** otras formaciones de closer, trabajo de comercial tradicional, aprender por su cuenta con contenido gratuito.
- **Objeciones del nicho:** "¿y si no valgo para vender?", "¿esto no es una pirámide?".
- **Lo que el closer puede usar:** la bolsa de empleo; alumnos trabajando; práctica real con roleplays.
- **No se puede prometer:** empleo garantizado ni ingresos concretos.
- **Origen del lead:** reel de Instagram, TikTok, recomendación de un alumno.
- **Frases del setter (interno):** "Vio el vídeo de testimonios de alumnos." · "Rellenó la aplicación con su experiencia laboral." · "Sigue la cuenta desde hace unos meses."

### P08 · Lanza tu agencia de automatizaciones con IA
- **Tipo:** B2C · Emprendimiento
- **Precio:** 3.000 € o 3 × 1.100 €
- **Qué es:** 4 meses: elegir nicho, crear la oferta, captar los primeros clientes y entregar con herramientas sin código.
- **Cliente ideal:** perfil algo técnico o de marketing, 22-40 años, quiere montar su propio negocio de servicios.
- **Dolores típicos:** ve la oportunidad de la IA pero no sabe convertirla en clientes.
- **Alternativas / competencia:** tutoriales gratuitos, otros programas de agencia, trabajar como freelance en plataformas.
- **Objeciones del nicho:** "esto es una moda", "no tengo contactos", "no soy programador".
- **Lo que el closer puede usar:** plantillas de servicios ya vendidos; acompañamiento en las primeras llamadas de venta.
- **No se puede prometer:** clientes ni facturación garantizada.
- **Origen del lead:** webinar, YouTube, LinkedIn.
- **Frases del setter (interno):** "Asistió al webinar en directo." · "Descargó las plantillas de automatización gratuitas." · "Ha visto varios vídeos del canal con casos de clientes."

### P09 · Bootcamp de análisis de datos con empleabilidad
- **Tipo:** B2C · Formación y empleo
- **Precio:** 4.900 € o financiación 12 × 440 €
- **Qué es:** 6 meses compatibles con el trabajo: SQL, Python y Power BI, proyectos reales, mentor y preparación de entrevistas.
- **Cliente ideal:** 25-40 años, quiere cambiar de sector hacia un perfil técnico con más salida.
- **Dolores típicos:** trabajo sin futuro, miedo a "quedarse atrás".
- **Alternativas / competencia:** carrera o máster universitario, cursos online baratos, aprender por su cuenta, otros bootcamps.
- **Objeciones del nicho:** "¿me contratarán sin carrera técnica?", "no sé si llego con el tiempo".
- **Lo que el closer puede usar:** portfolio de proyectos al terminar; servicio de empleo durante 6 meses después del bootcamp.
- **No se puede prometer:** un puesto de trabajo garantizado.
- **Origen del lead:** búsqueda en Google, LinkedIn, sesión informativa online.
- **Frases del setter (interno):** "Asistió a la sesión informativa online." · "Hizo la prueba de nivel gratuita." · "Descargó el temario completo."

### P10 · Inglés profesional intensivo 1:1
- **Tipo:** B2C · Idiomas
- **Precio:** 2.400 € o 6 × 420 €
- **Qué es:** 6 meses, 3 clases semanales 1:1 con profesor nativo, foco en reuniones, presentaciones y entrevistas.
- **Cliente ideal:** profesional de 28-45 años que pierde oportunidades (ascensos, ofertas) por su inglés.
- **Dolores típicos:** se bloquea al hablar, vergüenza en reuniones.
- **Alternativas / competencia:** academias grupales, apps de idiomas, profesores particulares, intercambios de idiomas.
- **Objeciones del nicho:** "llevo toda la vida intentándolo", "con una app me vale".
- **Lo que el closer puede usar:** prueba de nivel inicial y final; horarios flexibles.
- **No se puede prometer:** un nivel concreto certificado en un plazo fijo.
- **Origen del lead:** anuncio en LinkedIn, búsqueda en Google, Instagram.
- **Frases del setter (interno):** "Hizo la prueba de nivel gratuita." · "Pidió información sobre horarios." · "Llegó desde un anuncio sobre inglés para entrevistas."

### P11 · Programa de autoestima y relaciones
- **Tipo:** B2C · Desarrollo personal
- **Precio:** 1.900 € o 3 × 680 €
- **Qué es:** 3 meses de sesiones 1:1 con coach y dinámicas grupales para ganar confianza social y en las relaciones.
- **Cliente ideal:** 22-40 años, se siente inseguro al conocer gente o en sus relaciones.
- **Dolores típicos:** soledad, comparación constante, ansiedad social leve.
- **Alternativas / competencia:** terapia psicológica, libros de autoayuda, cursos online, apps de meditación.
- **Objeciones del nicho:** "esto se arregla solo", "me da vergüenza que alguien lo sepa".
- **Lo que el closer puede usar:** confidencialidad total; sesiones prácticas, no solo teoría.
- **No se puede prometer:** encontrar pareja. No sustituye a una terapia psicológica.
- **Origen del lead:** Instagram, podcast, recomendación de un conocido.
- **Frases del setter (interno):** "Sigue los directos de Instagram." · "Hizo el test gratuito de autoestima de la web." · "Escribió por mensaje privado antes de agendar."

### P12 · Oratoria y comunicación para profesionales
- **Tipo:** B2C · Habilidades profesionales
- **Precio:** 2.000 € o 2 × 1.050 €
- **Qué es:** 10 semanas con simulaciones grabadas, feedback individual y preparación de presentaciones reales.
- **Cliente ideal:** mando intermedio o profesional que tiene que presentar y se pone nervioso.
- **Dolores típicos:** ideas buenas que no defiende bien, sensación de que otros menos válidos le adelantan.
- **Alternativas / competencia:** cursos grupales de oratoria, clubes de oratoria, formación de la empresa, vídeos gratuitos.
- **Objeciones del nicho:** "eso es carácter, se nace o no", "que me lo pague la empresa".
- **Lo que el closer puede usar:** antes y después en vídeo; aplicación directa en su próxima presentación.
- **No se puede prometer:** ascensos.
- **Origen del lead:** publicación en LinkedIn, búsqueda en Google, recomendación de un compañero.
- **Frases del setter (interno):** "Comentó en una publicación de LinkedIn antes de escribir." · "Descargó la guía para preparar presentaciones." · "Pidió la llamada tras ver el antes y después de un alumno."

### P13 · Coaching ejecutivo de liderazgo
- **Tipo:** B2C (lo paga el propio directivo) · Liderazgo
- **Precio:** 6.000 €
- **Qué es:** 6 meses, 12 sesiones 1:1, evaluación 360° y plan de desarrollo.
- **Cliente ideal:** directivo o manager recién ascendido, 35-50 años, con un equipo a su cargo.
- **Dolores típicos:** sobrecarga, equipo que no responde, conflictos, miedo a no estar a la altura.
- **Alternativas / competencia:** formación de liderazgo de la empresa, mentor interno, otros coaches, programas ejecutivos de escuelas de negocio.
- **Objeciones del nicho:** "no tengo tiempo", "lo debería pagar mi empresa", "yo ya sé liderar".
- **Lo que el closer puede usar:** coach con experiencia directiva; sesiones adaptadas a su agenda.
- **No se puede prometer:** ascensos ni cambios en su equipo.
- **Origen del lead:** recomendación de otro directivo, LinkedIn, evento del sector.
- **Frases del setter (interno):** "Le recomendó el programa un directivo que lo hizo." · "Revisó el perfil del coach en LinkedIn." · "Pidió que la llamada fuera fuera del horario laboral."

### P14 · Marca personal en LinkedIn para profesionales y freelancers
- **Tipo:** B2C · Marketing personal
- **Precio:** 2.700 € o 3 × 950 €
- **Qué es:** 3 meses: posicionamiento, sistema de contenido y captación de clientes u oportunidades por LinkedIn.
- **Cliente ideal:** consultor, freelance o profesional que quiere que le lleguen oportunidades sin perseguirlas.
- **Dolores típicos:** depende del boca a boca, es invisible aunque sea bueno.
- **Alternativas / competencia:** agencias de contenido, ghostwriters, cursos online, hacerlo por su cuenta.
- **Objeciones del nicho:** "no me gusta exponerme", "no tengo tiempo para publicar".
- **Lo que el closer puede usar:** sistema de 2 horas a la semana; plantillas; perfiles de alumnos.
- **No se puede prometer:** número de clientes ni seguidores.
- **Origen del lead:** publicación en LinkedIn, newsletter, recomendación.
- **Frases del setter (interno):** "Sigue al creador del programa en LinkedIn." · "Descargó las plantillas de publicaciones." · "Ha comentado varias publicaciones antes de agendar."

### P15 · Injerto capilar en clínica
- **Tipo:** B2C · Medicina estética (servicio físico)
- **Precio:** 3.900 € o 12 × 340 €. El cierre es la reserva de fecha con una señal de 500 €.
- **Qué es:** técnica FUE realizada por equipo médico en España, revisiones durante 12 meses y tratamiento posterior.
- **Cliente ideal:** hombre de 28-50 años con entradas o coronilla, preocupado por su imagen.
- **Dolores típicos:** inseguridad, gorras, evita fotos.
- **Alternativas / competencia:** clínicas en Turquía, tratamientos médicos (pastillas y lociones), otras clínicas en España, sistemas capilares.
- **Objeciones del nicho:** "en Turquía cuesta la mitad", "¿y si no agarra?", "me da miedo el postoperatorio".
- **Lo que el closer puede usar:** médico en España y seguimiento cercano; resultados de pacientes; financiación.
- **No se puede prometer:** una densidad concreta. Requiere valoración médica previa.
- **Origen del lead:** formulario tras un anuncio en Instagram, búsqueda en Google, recomendación de un paciente.
- **Frases del setter (interno):** "Envió fotos de la zona a tratar para la valoración." · "Vio los resultados de pacientes en la web." · "Rellenó el formulario de valoración online."

### P16 · Placas solares para vivienda
- **Tipo:** B2C · Energía (servicio físico)
- **Precio:** 7.500 € llave en mano o financiación desde unos 105 €/mes
- **Qué es:** instalación de 6 kW en vivienda unifamiliar, gestión de ayudas y bonificaciones municipales, monitorización y garantía.
- **Cliente ideal:** propietario de casa, 35-60 años, con facturas de luz altas.
- **Dolores típicos:** factura de luz disparada, incertidumbre con los precios de la energía.
- **Alternativas / competencia:** otras instaladoras, cambiar de comercializadora, autoconsumo compartido, kits de autoinstalación.
- **Objeciones del nicho:** "¿cuándo lo amortizo?", "me lo tengo que pensar con mi pareja", "otra empresa me lo deja más barato".
- **Lo que el closer puede usar:** estudio de ahorro personalizado; garantía de instalación; gestión completa de ayudas.
- **No se puede prometer:** el importe exacto de las ayudas ni un ahorro exacto.
- **Origen del lead:** formulario "calcula tu ahorro", anuncio en Facebook, recomendación de un vecino.
- **Frases del setter (interno):** "Usó la calculadora de ahorro de la web." · "Subió una factura de la luz en el formulario." · "Pidió la llamada tras ver un anuncio sobre ayudas."

### P17 · Captación de pacientes para clínicas
- **Tipo:** B2B · Marketing para salud
- **Precio:** 1.800 €/mes, mínimo 3 meses. La inversión en anuncios va aparte.
- **Qué es:** campañas en Meta y Google, embudo de captación y equipo que agenda las citas.
- **Cliente ideal:** dueño o gerente de una clínica dental, estética o de fisioterapia con huecos en la agenda.
- **Dolores típicos:** agenda irregular, depende del boca a boca, agencias anteriores que solo traían "likes".
- **Alternativas / competencia:** agencias generalistas, gestionar el marketing internamente, plataformas de reserva de citas, el boca a boca.
- **Objeciones del nicho:** "ya trabajé con una agencia y fue un desastre", "lo tengo que hablar con mi socio".
- **Lo que el closer puede usar:** casos de clínicas parecidas; métricas por coste de paciente; permanencia corta.
- **No se puede prometer:** un número de pacientes garantizado.
- **Origen del lead:** mensaje directo en LinkedIn, recomendación de otra clínica, congreso del sector.
- **Frases del setter (interno):** "Respondió a un mensaje directo en LinkedIn." · "Descargó el caso de éxito de una clínica dental." · "Revisó los casos de éxito de la web antes de la llamada."

### P18 · Agente de IA para atención al cliente por WhatsApp
- **Tipo:** B2B · Tecnología
- **Precio:** 5.000 € de implementación + 250 €/mes de mantenimiento
- **Qué es:** asistente que responde dudas, cualifica y agenda por WhatsApp, conectado a su sistema.
- **Cliente ideal:** pyme con muchas consultas repetitivas (academia, inmobiliaria, ecommerce).
- **Dolores típicos:** el equipo pierde horas respondiendo lo mismo, contactos que se enfrían por tardar.
- **Alternativas / competencia:** chatbots estándar, contratar más personal, respuestas automáticas básicas, software genérico de atención al cliente.
- **Objeciones del nicho:** "¿y si responde algo mal a un cliente?", "mis clientes prefieren hablar con personas".
- **Lo que el closer puede usar:** demo con sus propias preguntas frecuentes; paso a humano cuando hace falta.
- **No se puede prometer:** cero errores ni un ahorro concreto de personal.
- **Origen del lead:** webinar para empresarios, LinkedIn, recomendación.
- **Frases del setter (interno):** "Asistió al webinar sobre IA para pymes." · "Probó la demo del asistente en la web." · "Indicó en el formulario el tipo de negocio que tiene."

### P19 · Montaje de equipo comercial para infoproductores
- **Tipo:** B2B · Consultoría de ventas
- **Precio:** 9.000 € o 3 × 3.200 €
- **Qué es:** 6 meses: procesos, CRM, contratación y formación de setters y closers, y métricas.
- **Cliente ideal:** infoproductor que factura 20.000-60.000 €/mes y todavía hace él mismo las llamadas.
- **Dolores típicos:** es el cuello de botella de su negocio, está quemado, no puede crecer.
- **Alternativas / competencia:** contratar closers por su cuenta, agencias de ventas externas, seguir haciendo él las llamadas, otras consultoras.
- **Objeciones del nicho:** "nadie vende mi producto como yo", "ya me salió mal contratar".
- **Lo que el closer puede usar:** sistema probado en otros infoproductores; selección de perfiles incluida.
- **No se puede prometer:** un aumento de facturación concreto.
- **Origen del lead:** recomendación de otro infoproductor, podcast, LinkedIn.
- **Frases del setter (interno):** "Le recomendó el servicio otro infoproductor." · "Escuchó una entrevista al fundador en un podcast." · "Indicó su facturación mensual en el formulario."

### P20 · Software de gestión para gimnasios
- **Tipo:** B2B · Software (SaaS)
- **Precio:** 3.000 €/año + 600 € de alta y migración
- **Qué es:** reservas, cobros recurrentes, app para socios e informes, en una sola herramienta.
- **Cliente ideal:** dueño de un gimnasio o estudio boutique de 200-600 socios con herramientas dispersas.
- **Dolores típicos:** impagos, Excel por todas partes, socios que se dan de baja sin aviso.
- **Alternativas / competencia:** software genérico barato, Excel y herramientas sueltas, otros softwares del sector.
- **Objeciones del nicho:** "migrar me da pánico", "mis socios mayores no usan apps".
- **Lo que el closer puede usar:** migración hecha por el equipo; formación al personal; casos de centros parecidos.
- **No se puede prometer:** una reducción concreta de bajas.
- **Origen del lead:** demo solicitada en una feria, búsqueda en Google, recomendación de otro gimnasio.
- **Frases del setter (interno):** "Pidió la demo en el stand de la feria." · "Descargó la comparativa de software para gimnasios." · "Indicó en el formulario cuántos socios tiene."

---

## 5. Perfiles de lead (20)

### C01 · El analítico meticuloso
- **Rasgos:** C · Racional · Energía media-baja · Conexión media · ●●○
- **Motivación de fondo:** Seguridad. Necesita sentir que tiene todo bajo control y que no se equivoca. Lo que compre tiene que ser una decisión sólida y bien pensada.
- **Cómo te comportas:** preguntas por cifras, plazos y qué incluye exactamente. Tomas notas. Respondes con precisión y sin emoción.
- **Lo que dices:** "¿Me lo puedes mandar todo por escrito para analizarlo?"
- **Lo que de verdad te frena:** miedo a equivocarte y a que te vendan humo.
- **Cuándo aparece:** al presentar la oferta y el precio.
- **Compras si:** el closer te da una estructura clara, responde con datos concretos, reconoce lo que no sabe y te ayuda a decidir con criterios.
- **Te enfrías si:** te mete prisa, usa frases exageradas o esquiva preguntas.
- **Frases del setter (interno):** "Respondió al formulario con mucho detalle." · "Preguntó por escrito qué incluye exactamente." · "Pidió que le mandaran información antes de la llamada."

### C02 · El ejecutivo con prisa
- **Rasgos:** D · Racional · Energía alta · Conexión baja al principio · ●●○
- **Motivación de fondo:** Estatus y reconocimiento. Quiere seguir siendo de los que rinden al máximo y que se le note. Compra lo que le haga ir un paso por delante.
- **Cómo te comportas:** avisas de que tienes poco tiempo. Interrumpes si la explicación se alarga. Quieres ir al grano.
- **Lo que dices:** "Dime en dos minutos por qué tú y no otro."
- **Lo que de verdad te frena:** no ves todavía que esto sea prioridad frente a todo lo demás.
- **Cuándo aparece:** desde el inicio, y otra vez en el cierre.
- **Compras si:** el closer toma el control con seguridad, hace pocas preguntas pero certeras, y conecta la solución con el resultado que te importa.
- **Te enfrías si:** el closer se pone nervioso, se justifica o hace un discurso largo.
- **Frases del setter (interno):** "Pidió que la llamada fuera corta." · "Contestó por chat con mensajes muy breves y directos." · "Cambió la hora de la llamada por un tema de agenda."

### C03 · El entusiasta disperso
- **Rasgos:** I · Emocional · Energía alta · Conexión alta · ●○○
- **Motivación de fondo:** Libertad. Quiere una vida que le ilusione, sin sentirse atado. Ve el producto como la puerta a algo nuevo y emocionante.
- **Cómo te comportas:** hablas mucho, cuentas anécdotas, te ilusionas con todo y te vas por las ramas.
- **Lo que dices:** "¡Me encanta! Déjame que lo piense esta noche y te digo."
- **Lo que de verdad te frena:** has comprado cosas por impulso y te has arrepentido, así que ahora te frenas al final.
- **Cuándo aparece:** justo en el cierre.
- **Compras si:** el closer reconduce la conversación con amabilidad, te ayuda a concretar el compromiso y te hace ver que esta vez es distinto.
- **Te enfrías si:** se deja llevar por tu energía y no dirige la llamada.
- **Frases del setter (interno):** "Muy majo, súper motivado." · "Contestó con mensajes largos y muchos emojis." · "Dijo que lleva tiempo con ganas de hacer algo así."

### C04 · El amable que evita el conflicto
- **Rasgos:** S · Emocional · Energía baja · Conexión alta · ●○○
- **Motivación de fondo:** Pertenencia. Quiere sentirse aceptado y no decepcionar a nadie. Compra si siente que estará acompañado y que encaja.
- **Cómo te comportas:** todo te parece bien, asientes y no llevas la contraria. Te cuesta decir que no y también que sí.
- **Lo que dices:** "Suena genial, de verdad… es que no sé."
- **Lo que de verdad te frena:** miedo al cambio y a no estar a la altura.
- **Cuándo aparece:** cuando hay que tomar la decisión.
- **Compras si:** el closer te da seguridad, te explica el acompañamiento paso a paso y te hace sentir que no vas a estar solo.
- **Te enfrías si:** notas presión o un tono agresivo.
- **Frases del setter (interno):** "Educado, algo inseguro." · "Dio las gracias varias veces por la atención." · "Preguntó si es normal sentirse un poco perdido al empezar."

### C05 · El escéptico quemado
- **Rasgos:** C/D · Racional · Energía media · Conexión baja · ●●●
- **Motivación de fondo:** Superación personal. Quiere demostrarse que esta vez sí puede conseguirlo, después de haber fallado.
- **Cómo te comportas:** desconfías desde el principio y haces preguntas trampa.
- **Lo que dices:** "Ya pagué algo parecido y no sirvió de nada. Todos decís lo mismo."
- **Lo que de verdad te frena:** te sientes estúpido por haber pagado antes, y no quieres volver a sentirte así.
- **Cuándo aparece:** pronto, y vuelve en el cierre.
- **Compras si:** el closer no se pone a la defensiva, pregunta qué falló exactamente, te explica de forma concreta en qué es distinto y te hace corresponsable del resultado.
- **Te enfrías si:** critica a la otra empresa, se defiende o promete más que nadie.
- **Frases del setter (interno):** "Preguntó si esto era como lo de otros que hay por ahí." · "Comentó que ya ha probado cosas parecidas." · "Pidió ver resultados reales antes de agendar."

### C06 · El escudo de la pareja o el socio
- **Rasgos:** S · Emocional · Energía media · Conexión media · ●●○
- **Motivación de fondo:** Pertenencia. Lo que más le importa es su gente: que en casa (o en el equipo) estén bien y orgullosos de la decisión.
- **Cómo te comportas:** mencionas a tu pareja (o socio) varias veces durante la llamada.
- **Lo que dices:** "Tengo que hablarlo con mi pareja antes de decidir."
- **Lo que de verdad te frena:** puedes decidir tú, pero tienes dudas propias y usas a tu pareja como escudo.
- **Cuándo aparece:** en el cierre.
- **Compras si:** el closer detecta pronto el tema, te pregunta qué opinaría tu pareja y qué piensas tú, y te ayuda a separar tu duda de la suya.
- **Te enfrías si:** te deja ir con un "vale, háblalo y me dices" sin explorar nada.
- **Frases del setter (interno):** "Comentó que lo suele consultar todo en casa." · "Mencionó a su pareja (o socio) un par de veces." · "Preguntó si podía conectarse alguien más a la llamada."

### C07 · El autodidacta orgulloso
- **Rasgos:** D/C · Racional · Energía media · Conexión media · ●●○
- **Motivación de fondo:** Libertad. Valora valerse por sí mismo y no depender de nadie. Compra si lo ve como una herramienta para ganar autonomía, no como dependencia.
- **Cómo te comportas:** cuentas todo lo que ya has aprendido por tu cuenta y lo valoras mucho.
- **Lo que dices:** "Todo esto está gratis en YouTube."
- **Lo que de verdad te frena:** pedir ayuda te parece reconocer que no puedes solo.
- **Cuándo aparece:** al presentar la oferta.
- **Compras si:** el closer reconoce lo que has avanzado, te hace calcular cuánto tiempo llevas estancado y te presenta la ayuda como un atajo, no como una muleta.
- **Te enfrías si:** te hace sentir ignorante.
- **Frases del setter (interno):** "Sabe bastante del tema." · "Comentó que ha aprendido mucho por su cuenta." · "Preguntó qué tiene esto que no esté en internet."

### C08 · El negociador
- **Rasgos:** D · Racional · Energía alta · Conexión media · ●●○
- **Motivación de fondo:** Estatus y reconocimiento. Le gusta sentirse listo y ganar. Una buena compra, para él, es la que puede contar como un acierto.
- **Cómo te comportas:** aceptas el valor, pero pides descuento, regalos o condiciones especiales.
- **Lo que dices:** "Si pago hoy, ¿cuánto me dejas?"
- **Lo que de verdad te frena:** nada importante: negociar es un juego para ti y no quieres sentir que pagas de más.
- **Cuándo aparece:** después del precio.
- **Compras si:** el closer mantiene el precio con seguridad, justifica el valor y, como mucho, ofrece la forma de pago que te encaje.
- **Te enfrías si:** baja el precio a la primera. Entonces sospechas y pides todavía más.
- **Frases del setter (interno):** "Preguntó si había ofertas." · "Preguntó si había descuento por pagar de una vez." · "Preguntó qué incluye exactamente por el precio."

### C09 · El callado
- **Rasgos:** S/C · Racional · Energía baja · Conexión baja · ●●●
- **Motivación de fondo:** Seguridad. Busca tranquilidad y no exponerse. Compra lo que le quite el problema de encima sin tener que ponerse en evidencia.
- **Cómo te comportas:** respuestas cortas, silencios, pocas emociones.
- **Lo que dices:** "Sí… no sé… puede ser."
- **Lo que de verdad te frena:** te da vergüenza hablar de tu problema con un desconocido.
- **Cuándo aparece:** durante toda la llamada.
- **Compras si:** el closer hace preguntas abiertas, respeta los silencios, crea confianza sin forzar y consigue que te abras. Cuando te sientes entendido, decides rápido.
- **Te enfrías si:** rellena tus silencios con un monólogo.
- **Frases del setter (interno):** "Le costaba responder por chat." · "Dejó respuestas muy cortas en el formulario." · "Tardó varios días en confirmar la llamada."

### C10 · El experto sabelotodo
- **Rasgos:** D · Racional · Energía alta · Conexión baja · ●●●
- **Motivación de fondo:** Estatus y reconocimiento. Quiere ser referente en lo suyo. Solo compra lo que le haga subir de nivel ante los demás.
- **Cómo te comportas:** corriges al closer, usas términos técnicos y pones a prueba su conocimiento.
- **Lo que dices:** "Eso que dices no es del todo así."
- **Lo que de verdad te frena:** el ego. Necesitas sentir que vas a aprender de alguien de tu nivel.
- **Cuándo aparece:** en la presentación de la solución.
- **Compras si:** el closer no compite, muestra curiosidad, te da la razón cuando la tienes y presenta el programa como el siguiente nivel para alguien como tú.
- **Te enfrías si:** entra en una discusión técnica o finge saber más.
- **Frases del setter (interno):** "Lleva tiempo metido en el tema." · "Usó bastantes términos técnicos al escribir." · "Preguntó por la experiencia de quien está detrás."

### C11 · El miedo al número
- **Rasgos:** S · Emocional · Energía media · Conexión alta · ●●○
- **Motivación de fondo:** Seguridad. Su colchón económico le da paz. Compra si siente que la inversión le dará más estabilidad, no menos.
- **Cómo te comportas:** todo va bien hasta que oyes el precio. Entonces te quedas en silencio.
- **Lo que dices:** "Uf… es mucho dinero."
- **Lo que de verdad te frena:** tienes el dinero ahorrado y te da miedo tocarlo.
- **Cuándo aparece:** justo después del precio.
- **Compras si:** el closer no se asusta, te ayuda a comparar el coste con lo que te cuesta seguir igual y te ofrece una forma de pago que te dé tranquilidad.
- **Te enfrías si:** justifica el precio con nervios o te hace sentir pobre.
- **Frases del setter (interno):** "Preguntó por el precio antes de agendar." · "Preguntó si había opciones de pago." · "Comentó que quiere estar seguro antes de invertir."

### C12 · El "ahora no es el momento"
- **Rasgos:** S/I · Emocional · Energía media · Conexión media · ●●○
- **Motivación de fondo:** Superación personal. Sabe que lleva tiempo aplazándolo y en el fondo quiere romper ese patrón y convertirse en quien quiere ser.
- **Cómo te comportas:** reconoces el problema, pero siempre hay algo antes: el verano, el trabajo, las fiestas.
- **Lo que dices:** "Me interesa, pero mejor después de [fecha]."
- **Lo que de verdad te frena:** llevas años aplazándolo, y te da miedo empezar y fallar.
- **Cuándo aparece:** en el cierre.
- **Compras si:** el closer te hace ver tu propio patrón, pregunta qué cambiaría en esa fecha y qué te ha costado esperar hasta ahora.
- **Te enfrías si:** acepta la fecha sin cuestionarla.
- **Frases del setter (interno):** "Dice que lo tiene en mente desde hace tiempo." · "Comentó que este año va muy liado." · "Agendó la llamada "solo para informarse"."

### C13 · El comparador
- **Rasgos:** C · Racional · Energía media · Conexión media · ●●○
- **Motivación de fondo:** Seguridad. Quiere tomar la decisión correcta y no arrepentirse. Compra cuando tiene claro que es la mejor opción para él.
- **Cómo te comportas:** mencionas que estás valorando otras opciones y preguntas por las diferencias.
- **Lo que dices:** "Mañana tengo otra llamada con [otra empresa]."
- **Lo que de verdad te frena:** no tienes claros los criterios para decidir y temes elegir mal.
- **Cuándo aparece:** a mitad de la llamada, y otra vez en el cierre.
- **Compras si:** el closer te ayuda a definir qué es lo importante para ti y te muestra cómo encaja su solución, sin criticar a la competencia.
- **Te enfrías si:** habla mal de los demás o te presiona para cancelar la otra llamada.
- **Frases del setter (interno):** "Está mirando varias opciones." · "Preguntó en qué se diferencia de otras alternativas." · "Comentó que tiene otras llamadas esta semana."

### C14 · El urgente desesperado
- **Rasgos:** I · Emocional · Energía alta · Conexión alta · ●●○
- **Motivación de fondo:** Seguridad. Necesita recuperar la estabilidad que ha perdido. Ve el producto como un salvavidas.
- **Cómo te comportas:** estás en un momento límite (despido, ruptura, deudas, un susto de salud) y lo cuentas con intensidad.
- **Lo que dices:** "Necesito que esto funcione sí o sí. ¿Me lo garantizas?"
- **Lo que de verdad te frena:** si esto falla, sientes que ya no te queda nada.
- **Cuándo aparece:** al hablar de resultados.
- **Compras si:** el closer te calma, te da expectativas realistas y te muestra un plan concreto en el que tú también tienes parte.
- **Te enfrías si:** te promete milagros. Entonces sospechas.
- **Frases del setter (interno):** "Le noté con mucha urgencia." · "Pidió la llamada lo antes posible." · "Escribió varios mensajes seguidos para agendar."

### C15 · El desconfiado de los vendedores
- **Rasgos:** D/C · Racional · Energía media · Conexión baja · ●●●
- **Motivación de fondo:** Libertad. Quiere decidir por sí mismo, sin que nadie le empuje. Compra si siente que la decisión es suya.
- **Cómo te comportas:** estás a la defensiva desde el principio y señalas las técnicas de venta.
- **Lo que dices:** "Esto es una llamada de ventas, ¿no? Ve al grano."
- **Lo que de verdad te frena:** no soportas sentirte manipulado.
- **Cuándo aparece:** desde el inicio.
- **Compras si:** el closer es transparente sobre el objetivo de la llamada, no usa técnicas evidentes y te deja la decisión con libertad.
- **Te enfrías si:** notas un guion, preguntas trampa o falsa escasez.
- **Frases del setter (interno):** "Algo seco." · "Preguntó si la llamada era para venderle algo." · "Pidió que no le mandaran mensajes de seguimiento."

### C16 · El cordial que se enfría
- **Rasgos:** I/S · Emocional · Energía media · Conexión alta · ●●○
- **Motivación de fondo:** Pertenencia. Disfruta de las relaciones y del buen ambiente. Le mueve formar parte de algo y compartirlo con otros.
- **Cómo te comportas:** la conversación fluye, os reís, hay buena química… hasta que llega la propuesta.
- **Lo que dices:** "Mándamelo por email y lo miro tranquilamente."
- **Lo que de verdad te frena:** en realidad no has sentido que tu problema sea tan grave como para invertir ahora.
- **Cuándo aparece:** en el cierre.
- **Compras si:** el closer profundiza en el descubrimiento, te hace poner palabras a las consecuencias de no cambiar y conecta la oferta con eso.
- **Te enfrías si:** confunde buen rollo con intención de compra y presenta la oferta sin profundizar.
- **Frases del setter (interno):** "Muy agradable, buena conversación." · "Charló un buen rato por chat antes de agendar." · "Agradeció mucho el trato."

### C17 · El precavido de la letra pequeña
- **Rasgos:** C · Racional · Energía baja · Conexión media · ●●○
- **Motivación de fondo:** Seguridad. Quiere protegerse de sorpresas y de que le engañen. Compra cuando todo está claro y por escrito.
- **Cómo te comportas:** preguntas por el contrato, la permanencia, las cancelaciones y qué pasa si algo sale mal.
- **Lo que dices:** "¿Y si a los dos meses quiero dejarlo?"
- **Lo que de verdad te frena:** te engañaron en un contrato anterior.
- **Cuándo aparece:** después del precio.
- **Compras si:** el closer responde con claridad, sin evasivas, y te ofrece verlo todo por escrito.
- **Te enfrías si:** quita importancia a tus preguntas o las responde vagamente.
- **Frases del setter (interno):** "Preguntó por condiciones." · "Preguntó si hay permanencia o contrato." · "Pidió que le mandaran las condiciones por escrito."

### C18 · El soñador
- **Rasgos:** I · Emocional · Energía alta · Conexión alta · ●●○
- **Motivación de fondo:** Libertad. Sueña con una vida sin límites ni obligaciones. Ve el producto como el atajo hacia esa vida.
- **Cómo te comportas:** tienes expectativas poco realistas de rapidez y resultados, y quieres oírlas confirmadas.
- **Lo que dices:** "¿En un mes ya estaré [resultado espectacular], no?"
- **Lo que de verdad te frena:** en el fondo sabes que es demasiado bonito y buscas a alguien honesto.
- **Cuándo aparece:** al hablar de resultados.
- **Compras si:** el closer ajusta tus expectativas con honestidad y aun así te ilusiona con un camino realista.
- **Te enfrías si:** te dice lo que quieres oír. Entonces piensas "esto huele a estafa".
- **Frases del setter (interno):** "Muy ilusionado con los resultados." · "Preguntó en cuánto tiempo se notan los resultados." · "Dijo que ha visto casos espectaculares en redes."

### C19 · El impostor
- **Rasgos:** S · Emocional · Energía baja · Conexión media · ●○○
- **Motivación de fondo:** Superación personal. Quiere demostrarse que vale tanto como los demás. Compra si cree que puede ser su punto de inflexión.
- **Cómo te comportas:** crees que el programa funciona para otros, pero dudas de ti.
- **Lo que dices:** "No sé si yo sirvo para esto."
- **Lo que de verdad te frena:** baja confianza en ti mismo.
- **Cuándo aparece:** a mitad de la llamada, y otra vez en el cierre.
- **Compras si:** el closer te muestra casos de personas como tú, valida lo que ya has hecho y te compromete con primeros pasos pequeños.
- **Te enfrías si:** minimiza tu duda con un "claro que sí, tú puedes" vacío.
- **Frases del setter (interno):** "Se infravalora un poco." · "Preguntó si esto funciona para gente sin experiencia." · "Comentó que no sabe si está a la altura."

### C20 · El emocional vulnerable
- **Rasgos:** S/I · Emocional · Energía media · Conexión muy alta · ●○○
- **Motivación de fondo:** Pertenencia. Necesita sentirse comprendido y acompañado. Compra si siente que detrás hay personas a las que de verdad les importa.
- **Cómo te comportas:** te abres mucho y cuentas cosas personales. Puede que te emociones.
- **Lo que dices:** "Perdona, es que esto me toca mucho."
- **Lo que de verdad te frena:** miedo a volver a ilusionarte y decepcionarte.
- **Cuándo aparece:** en el descubrimiento.
- **Compras si:** el closer acompaña con empatía sin perder la dirección de la llamada y te transmite que le importa tu resultado.
- **Te enfrías si:** se incomoda, cambia de tema bruscamente o aprovecha tu emoción para presionar.
- **Frases del setter (interno):** "Le noté tocado con el tema." · "Contó cosas bastante personales por chat." · "Dijo que necesita un cambio de verdad."

---

## 6. Resumen del reparto

| Rasgo | Distribución |
|---|---|
| Estilo dominante | D: 6 · I: 6 · S: 8 · C: 7 (algunos perfiles combinan dos) |
| Racional / emocional | 10 / 10 |
| Dificultad | ●○○: 4 · ●●○: 12 · ●●●: 4 |
| Momento de la objeción | Inicio, descubrimiento, precio y cierre, todos cubiertos |
| Motivación de fondo | Seguridad: 6 · Estatus y reconocimiento: 3 · Libertad: 4 · Pertenencia: 4 · Superación personal: 3 |

## 7. Notas para pulir

- La estructura está pensada para pasarla después a datos (YAML o JSON) y que el sistema combine fichas automáticamente.
- Añadir un producto o un perfil es añadir una ficha con los mismos campos. Las plantillas se pueden ampliar sin romper las existentes.
- Ideas para versiones futuras:
  - Ajustar la dificultad del perfil al nivel del closer.
  - Evitar repetir el mismo perfil a un closer en semanas seguidas.
  - Ampliar las frases del setter de cada producto y perfil.
  - Pedir a closers reales que valoren el realismo de cada ficha.
  - Generar las fichas con un LLM.
