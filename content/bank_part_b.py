"""Banco publico B: 150 casos originales de lectura para TrainerLectura.

Los textos fueron redactados para la aplicación. No contienen transcripciones ni
fragmentos del material privado usado solamente para reconocer tipos de pregunta.
"""

import re


SKILL_GROUP = {
    "Tesis o postura": "Comprension argumentativa",
    "Argumento central": "Comprension argumentativa",
    "Sintesis argumentativa": "Comprension argumentativa",
    "Inferencia": "Inferencia y parafrasis",
    "Parafrasis": "Inferencia y parafrasis",
    "Reforzamiento": "Evaluacion de argumentos",
    "Debilitamiento o refutacion": "Evaluacion de argumentos",
    "Tono e intencion": "Proposito y perspectiva",
    "Titulo o subtitulo": "Organizacion textual",
    "Continuador": "Organizacion textual",
    "Situacion analoga": "Aplicacion de relaciones",
    "Destinatario o contexto": "Proposito y perspectiva",
    "Coincidencia o divergencia": "Dialogos y contrastes",
    "Analisis visual": "Lectura de datos",
}

# topic, subject, proposal, support, qualification, protagonist, record
SEEDS = [
    ("Historia", "un archivo municipal de 1912", "digitalizar los padrones antes de exhibirlos", "las anotaciones permiten reconstruir rutas comerciales olvidadas", "la transcripción debe conservar las tachaduras", "la archivera", "los cuadernos de puerto"),
    ("Cultura", "una biblioteca barrial", "prestar instrumentos musicales junto con libros", "los clubes de escucha aumentaron la asistencia de adolescentes", "el préstamo requiere una breve orientación", "el bibliotecario", "las fichas de préstamo"),
    ("Literatura", "un taller de microficcion", "leer los finales en voz alta antes de corregirlos", "el sonido revela repeticiones que pasan inadvertidas en pantalla", "no todo relato necesita un giro sorpresivo", "la editora", "los borradores"),
    ("Economia", "un mercado de productores", "publicar precios de referencia cada semana", "la comparacion redujo rumores sobre intermediarios", "el precio orienta pero no obliga a vender", "la coordinadora", "la pizarra de precios"),
    ("Etica", "un programa de voluntariado", "informar tambien sus limites antes de convocar", "la transparencia evitó expectativas imposibles entre vecinos", "ayudar no autoriza a decidir por otros", "el coordinador", "el acta de acuerdos"),
    ("Sociedad", "una ruta de ciclistas escolares", "medir los cruces peligrosos antes de cambiar el recorrido", "los mapas hechos por estudiantes detectaron puntos no reportados", "una medicion no reemplaza el dialogo con familias", "la docente", "los mapas de recorrido"),
    ("Historia", "una coleccion de cartas de migrantes", "clasificarla por trayectos y no solo por fechas", "las cartas conectan empleo, idioma y redes de apoyo", "una carta aislada no describe a toda una generacion", "el historiador", "las cartas familiares"),
    ("Cultura", "un festival de danzas locales", "explicar el origen de cada pieza antes de presentarla", "el publico distinguio mejor entre adaptacion y tradicion", "la explicacion no fija una unica version autentica", "la mediadora", "el programa del festival"),
    ("Literatura", "un club de lectura de novelas policiales", "anotar sospechas antes del desenlace", "comparar hipótesis hace visibles las pistas ignoradas", "adivinar al culpable no es la unica forma de leer bien", "el moderador", "la libreta de pistas"),
    ("Economia", "una cooperativa de ahorro", "mostrar el costo total junto a cada crédito", "muchos socios confundían una cuota baja con un préstamo barato", "la explicación debe usar ejemplos comprensibles", "la asesora", "la tabla de cuotas"),
    ("Etica", "un concurso escolar", "separar la evaluacion de la amistad entre jurados", "una rubrica comun reduce decisiones caprichosas", "la rubrica no elimina la necesidad de justificar", "la jurado", "la hoja de criterios"),
    ("Sociedad", "una campaña de reciclaje", "pesar los residuos antes de celebrar resultados", "los registros mostraron que el vidrio era el material menos recuperado", "menos residuos no siempre significa menos consumo", "el promotor", "el registro semanal"),
    ("Historia", "un museo ferroviario", "ordenar las fotografías por uso y no por antigüedad", "una misma locomotora cambió de función durante décadas", "las fechas siguen siendo necesarias para contextualizar", "la curadora", "el álbum técnico"),
    ("Cultura", "un mercado de ceramica", "identificar al taller en cada pieza vendida", "los compradores valoraron conocer técnicas y procedencias", "la etiqueta no debe convertir al artesano en una marca fija", "la artesana", "las etiquetas"),
    ("Literatura", "una revista estudiantil", "publicar reseñas que declaren sus criterios", "los lectores discuten mejor cuando saben desde que expectativa se juzga", "un criterio declarado puede ser discutido", "la reseñista", "la seccion de reseñas"),
    ("Economia", "un comedor vecinal", "calcular las raciones con el numero real de asistentes", "comprar por costumbre generaba sobrantes ciertos dias", "prever variaciones sigue siendo prudente", "la tesorera", "el cuaderno de compras"),
    ("Etica", "una encuesta de aula", "permitir no responder preguntas sensibles", "la participacion voluntaria produjo respuestas mas cuidadas", "el silencio tambien puede tener causas que conviene investigar", "la investigadora", "el formulario"),
    ("Sociedad", "un parque de barrio", "reservar una franja para juego libre", "los niños usaban zonas no previstas cuando todo estaba programado", "la seguridad no equivale a vigilancia permanente", "la urbanista", "el croquis del parque"),
    ("Historia", "un proyecto sobre huelgas textiles", "contrastar el diario empresarial con testimonios obreros", "cada fuente omitía aspectos que la otra registraba", "contrastar no vuelve neutral a ninguna fuente", "la investigadora", "los recortes"),
    ("Cultura", "un archivo de recetas", "anotar quien enseñó cada preparación", "las variantes familiares explican ingredientes aparentemente extraños", "una receta puede cambiar sin perder su vinculo familiar", "la cocinera", "el recetario"),
    ("Literatura", "una lectura dramatizada", "ensayar pausas antes de añadir musica", "las pausas aclararon los cambios de voz en el poema", "la musica puede servir si no tapa las palabras", "el director", "el guion marcado"),
    ("Economia", "una feria de empleo", "distinguir ofertas temporales de puestos estables", "los asistentes comparaban salarios sin mirar la duracion", "ninguna etiqueta sustituye leer las condiciones", "la orientadora", "el panel de ofertas"),
    ("Etica", "un laboratorio escolar", "registrar los resultados inesperados", "ocultar fallas impide que otros revisen el procedimiento", "un error registrado no prueba por si solo una conclusion", "la profesora", "la bitacora"),
    ("Sociedad", "un servicio de buses", "consultar horarios con quienes viajan de noche", "el registro oficial no mostraba las esperas posteriores a las diez", "un grupo consultado no representa automaticamente a toda la ciudad", "la planificadora", "las entrevistas"),
    ("Historia", "una exposición sobre puentes", "mostrar los planos junto a relatos de mantenimiento", "las reparaciones explican por qué una obra duró más de lo previsto", "el relato técnico no reemplaza la experiencia de quienes cruzan", "el museógrafo", "los planos"),
    ("Cultura", "un cineclub comunitario", "programar conversaciones despues de las peliculas", "la asistencia se sostuvo cuando el publico pudo debatir", "debatir no obliga a llegar a un acuerdo", "la programadora", "la cartelera"),
    ("Literatura", "un curso de poesia", "comparar dos traducciones del mismo verso", "las diferencias obligan a notar decisiones de ritmo y sentido", "una traduccion distinta no es necesariamente un error", "la traductora", "las dos versiones"),
    ("Economia", "una tienda escolar", "anotar ventas por hora y no solo por dia", "el registro mostró que ciertos productos se agotaban antes del recreo largo", "vender mas temprano no demuestra mayor ganancia final", "el encargado", "la hoja de ventas"),
    ("Etica", "una colecta digital", "explicar el destino de cada aporte", "las donaciones crecieron cuando se publicaron comprobantes", "publicar cifras exige cuidar datos personales", "la organizadora", "el reporte de aportes"),
    ("Sociedad", "una radio local", "abrir un espacio para corregir noticias", "los oyentes señalaron nombres y lugares imprecisos", "corregir una nota no borra el efecto del error inicial", "la editora", "el registro de correcciones"),
    ("Historia", "un mapa colonial", "indicar que sus fronteras responden a intereses de su época", "el dibujo agranda rutas comerciales y minimiza poblados interiores", "señalar un sesgo no vuelve inutil al mapa", "el cartografo", "la lamina"),
    ("Cultura", "una escuela de musica", "alternar repertorio local y piezas conocidas", "los principiantes se animaron a proponer canciones de sus familias", "lo conocido puede ser una puerta de entrada, no un limite", "la maestra", "el repertorio"),
    ("Literatura", "un podcast de cuentos", "nombrar al narrador antes de interpretar su juicio", "la primera persona puede ocultar informacion relevante", "un narrador parcial no invalida toda la historia", "la conductora", "la grabacion"),
    ("Economia", "una asociación de pescadores", "registrar combustible y horas de faena por separado", "dos jornadas con la misma venta dejaron margenes distintos", "un margen promedio puede ocultar dias muy diferentes", "el contador", "la planilla"),
    ("Etica", "una muestra fotografica", "pedir autorizacion antes de publicar retratos", "algunas personas aceptaban ser fotografiadas pero no difundidas", "consentir una imagen no implica consentir cualquier uso", "la fotografa", "las autorizaciones"),
    ("Sociedad", "una cancha compartida", "acordar turnos visibles para los grupos", "los conflictos bajaron cuando cualquiera podía revisar la lista", "una lista visible necesita un modo de reclamar errores", "el mediador", "el tablero de turnos"),
    ("Historia", "un cuaderno de viaje", "diferenciar observacion de rumor en sus notas", "el autor describe un puerto que no visitó directamente", "los rumores pueden revelar percepciones, no hechos confirmados", "la lectora", "el cuaderno"),
    ("Cultura", "una feria del libro usado", "agrupar mesas por intereses y no por precio", "los visitantes encontraron autores nuevos al seguir temas afines", "el orden temático no impide comparar precios", "la librera", "el plano de la feria"),
    ("Literatura", "una antologia escolar", "incluir el año de cada poema", "la fecha permite leer cambios de vocabulario y contexto", "la fecha no agota el sentido de un poema", "el compilador", "el indice"),
    ("Economia", "un banco de tiempo", "registrar las horas ofrecidas y recibidas", "sin ese registro algunos intercambios parecían equilibrados solo en apariencia", "una hora no tiene el mismo costo material en todas las tareas", "la facilitadora", "el libro de horas"),
    ("Etica", "un debate sobre vigilancia", "explicar quien revisa las grabaciones", "la sola existencia de camaras no aclara el uso de los datos", "la seguridad no justifica acceso sin limites", "el defensor", "el protocolo"),
    ("Sociedad", "una asamblea estudiantil", "publicar acuerdos y desacuerdos por separado", "el acta anterior hacía parecer unanimidad donde hubo reservas", "registrar discrepancias no impide ejecutar un acuerdo", "la secretaria", "el acta"),
    ("Historia", "un taller de memoria oral", "anotar la fecha de cada entrevista", "un mismo hecho fue recordado de forma distinta treinta años después", "la variacion de memoria merece análisis, no burla", "el entrevistador", "las grabaciones"),
    ("Cultura", "una comparsa de barrio", "enseñar el significado de sus simbolos a nuevos integrantes", "el vestuario dejó de verse como simple decoracion", "explicar simbolos no obliga a usarlos siempre igual", "la capitana", "el cuaderno de la comparsa"),
    ("Literatura", "una novela epistolar", "ordenar las cartas por quien las escribe antes de reconstruir la trama", "dos personajes describen la misma visita con intereses opuestos", "la contradiccion puede ser parte del diseño narrativo", "la lectora", "el conjunto de cartas"),
    ("Economia", "una compra colectiva", "comparar calidad y duracion ademas del precio", "el articulo mas barato necesitaba reemplazo en pocas semanas", "el costo inicial no coincide siempre con el costo total", "la delegada", "las cotizaciones"),
    ("Etica", "un repositorio de trabajos", "atribuir cada idea a su fuente", "las referencias permiten distinguir propuesta propia y antecedente", "citar no vuelve cierto automaticamente un argumento", "el tutor", "la bibliografia"),
    ("Sociedad", "una plaza con huertos", "decidir los cultivos con los vecinos que los cuidaran", "las especies elegidas sin consulta se secaron por falta de riego", "participar no elimina la necesidad de asesoría tecnica", "la agronoma", "el calendario de riego"),
    ("Historia", "una cronica de epidemia", "leer los decretos junto con cartas de pacientes", "la norma anuncia medidas que los testimonios muestran incompletas", "un testimonio intenso no reemplaza una serie de fuentes", "la cronista", "los decretos"),
    ("Cultura", "un taller de lenguas originarias", "usar relatos contemporáneos junto con vocabularios", "los alumnos relacionaron palabras con situaciones actuales", "actualizar ejemplos no borra la historia de una lengua", "el facilitador", "las historias"),
    ("Literatura", "un certamen de ensayo", "pedir una contraobjecion en cada texto", "la mejor defensa reconoce un limite y responde a él", "mencionar una objecion no basta si no se la aborda", "el jurado", "la consigna"),
    ("Economia", "un presupuesto familiar", "separar gastos fijos de gastos ocasionales", "un pago anual parecía pequeño hasta dividirlo por meses", "promediar sirve para planear, no para ignorar vencimientos", "la orientadora", "la hoja de presupuesto"),
    ("Etica", "una campaña de salud", "evitar imágenes que culpen a las personas enfermas", "los mensajes punitivos redujeron las consultas tempranas", "no culpar no significa ocultar conductas de riesgo", "la comunicadora", "los afiches"),
    ("Sociedad", "un comedor universitario", "recoger opiniones tambien de quienes no asisten", "los horarios excluian a estudiantes con turnos nocturnos", "una encuesta abierta requiere interpretar quién responde", "la delegada", "el sondeo"),
    ("Historia", "un archivo de prensa", "conservar titulares y cuerpo de noticia", "el titular alarmista no siempre coincide con los datos del articulo", "comparar partes no supone desechar el periodico", "el hemerotecario", "las portadas"),
    ("Cultura", "un museo escolar", "invitar a las familias a describir los objetos donados", "una misma herramienta adquirió sentidos distintos según quien la contó", "un relato familiar complementa, no reemplaza, la ficha tecnica", "la curadora", "las fichas"),
    ("Literatura", "una adaptación teatral", "mostrar qué escenas fueron condensadas", "el cambio de ritmo altera la importancia de algunos personajes", "adaptar no equivale a traicionar necesariamente", "la dramaturga", "el libreto"),
    ("Economia", "una bodega comunal", "medir pérdidas por vencimiento", "la mercaderia más vendida no era la que más desperdicio generaba", "un dato de perdida debe compararse con el volumen comprado", "la administradora", "el inventario"),
    ("Etica", "un formulario de becas", "explicar para qué se solicita cada dato", "algunas preguntas no influian en la evaluación y fueron retiradas", "pedir menos datos no impide verificar requisitos pertinentes", "la responsable", "el formulario revisado"),
    ("Sociedad", "un grupo de mensajeria vecinal", "diferenciar alerta confirmada de aviso preliminar", "un mensaje sin confirmar provocó cierre innecesario de comercios", "la rapidez no compensa la falta de verificacion", "el moderador", "las reglas del grupo"),
    ("Historia", "una restauracion de mural", "documentar cada capa retirada", "una inscripción apareció bajo una pintura posterior", "descubrir una capa no autoriza a borrar las demás", "la restauradora", "el registro fotografico"),
    ("Cultura", "una ruta gastronomica", "mencionar temporadas de los ingredientes", "los visitantes entendieron por qué ciertos platos cambian durante el año", "la estacionalidad no reduce una cocina a una lista fija", "la guia", "el mapa culinario"),
    ("Literatura", "un diario de lectura", "separar lo que el texto dice de lo que el lector supone", "esa distinción mejoró las discusiones sobre personajes ambiguos", "una inferencia puede ser válida aunque no sea cita literal", "la profesora", "las anotaciones"),
    ("Economia", "una caja de ahorro escolar", "reportar intereses y comisiones en la misma hoja", "varios alumnos habían comparado solo el porcentaje anunciado", "una tasa aislada no permite decidir el costo", "la asesora", "el aviso financiero"),
    ("Etica", "una reunion de mediacion", "permitir que cada parte revise el resumen final", "al corregir palabras ambiguas se evitó atribuir intenciones no dichas", "un resumen aprobado no resuelve por si solo el conflicto", "la mediadora", "el resumen"),
    ("Sociedad", "una biblioteca digital", "ofrecer préstamo sin exigir conexión permanente", "algunos usuarios solo podían descargar materiales en puntos publicos", "ampliar acceso requiere revisar también formatos y dispositivos", "el diseñador", "el registro de uso"),
    ("Historia", "una serie de censos", "comparar definiciones antes de sumar cifras", "la categoria de oficio cambió entre dos años", "dos numeros parecidos pueden medir poblaciones distintas", "la demografa", "las tablas censales"),
    ("Cultura", "un taller de fotografía", "debatir el encuadre antes de calificar una imagen", "dos fotos del mismo acto sugirieron relatos opuestos", "el encuadre orienta la lectura sin determinarla por completo", "el instructor", "las fotografías"),
    ("Literatura", "una mesa de narradores", "preguntar qué se omite antes de preguntar qué sucede", "los silencios explican el conflicto de una narradora", "una omision puede ser deliberada o producto del limite narrativo", "la moderadora", "el relato"),
    ("Economia", "una encuesta de consumo", "preguntar frecuencia y cantidad por separado", "comprar pocas veces no siempre significa gastar poco", "dos variables separadas requieren interpretacion conjunta", "el analista", "el cuestionario"),
    ("Etica", "un sistema de turnos medicos", "avisar cómo se priorizan las urgencias", "la falta de criterios visibles generó sospechas entre pacientes", "un criterio visible debe poder revisarse cuando cambian los casos", "la enfermera", "el protocolo de turnos"),
    ("Sociedad", "una campaña contra rumores", "enseñar a detener una cadena antes de reenviarla", "los talleres mostraron que muchas personas compartían por urgencia, no por malicia", "comprender el motivo no excusa difundir informacion falsa", "la facilitadora", "la guia de verificacion"),
    ("Historia", "un registro de barrios reconstruidos", "comparar los planos iniciales con las reparaciones posteriores", "las modificaciones revelan necesidades que no aparecían en el proyecto original", "un plano corregido no borra las decisiones de su época", "la arquitecta", "las bitácoras de obra"),
    ("Cultura", "un laboratorio de narración oral", "guardar versiones contadas por distintas generaciones", "las variaciones muestran cómo cada familia adapta un mismo recuerdo", "una versión reciente no es menos valiosa por usar palabras actuales", "la narradora", "los audios del taller"),
    ("Economia", "un observatorio de precios de barrio", "publicar la variación mensual junto con el precio base", "un aumento porcentual puede confundir si se omite desde qué monto parte", "comparar porcentajes no reemplaza revisar el gasto concreto", "el analista", "el boletín mensual"),
]

# Las etiquetas canónicas de tema/habilidad se mantienen sin tilde por contrato,
# pero el español que Brenda lee dentro de cada ejercicio sí debe estar cuidado.
_ACCENTS = {
    "microficcion": "microficción", "coleccion": "colección", "generacion": "generación",
    "publico": "público", "publicos": "públicos", "distinguio": "distinguió",
    "adaptacion": "adaptación", "tradicion": "tradición", "explicacion": "explicación",
    "unica": "única", "version": "versión", "credito": "crédito", "creditos": "créditos",
    "confundian": "confundían", "participacion": "participación", "tambien": "también",
    "limite": "límite", "limites": "límites", "medicion": "medición", "dialogo": "diálogo",
    "seccion": "sección", "evaluacion": "evaluación", "rubrica": "rúbrica",
    "vinculo": "vínculo", "musica": "música", "duracion": "duración", "dia": "día",
    "bitacora": "bitácora", "tecnico": "técnico", "tecnica": "técnica",
    "lamina": "lámina", "inutil": "inútil", "cartografo": "cartógrafo",
    "grabacion": "grabación", "fotografica": "fotográfica", "autorizacion": "autorización",
    "camara": "cámara", "camaras": "cámaras", "simbolos": "símbolos",
    "decoracion": "decoración", "articulo": "artículo", "periodico": "periódico",
    "cronica": "crónica", "contraobjecion": "contraobjeción", "objecion": "objeción",
    "mercaderia": "mercadería", "perdida": "pérdida", "influian": "influían",
    "inscripcion": "inscripción", "restauracion": "restauración", "gastronomica": "gastronómica",
    "guia": "guía", "reunion": "reunión", "mediacion": "mediación", "categoria": "categoría",
    "demografa": "demógrafa", "fotografia": "fotografía", "fotografias": "fotografías",
    "omision": "omisión", "medicos": "médicos", "informacion": "información",
    "verificacion": "verificación", "agronoma": "agrónoma", "cuidaran": "cuidarán",
    "poesia": "poesía", "traduccion": "traducción", "orientacion": "orientación",
    "prestamo": "préstamo", "prestamos": "préstamos", "funcion": "función",
    "antiguedad": "antigüedad", "transcripcion": "transcripción", "numero": "número",
    "comun": "común", "mas": "más",
    "ademas": "además", "autentica": "auténtica", "automaticamente": "automáticamente",
    "bibliografia": "bibliografía", "ceramica": "cerámica", "conclusion": "conclusión",
    "contradiccion": "contradicción", "comparacion": "comparación", "dias": "días",
    "despues": "después", "excluian": "excluían", "indice": "índice",
    "interpretacion": "interpretación", "margenes": "márgenes", "observacion": "observación",
    "peliculas": "películas", "poblacion": "población", "poblaciones": "poblaciones",
    "numeros": "números", "fotografa": "fotógrafa", "fotografico": "fotográfico",
    "analisis": "análisis", "sintesis": "síntesis",
}


def _polish_spanish(value):
    if not isinstance(value, str):
        return value
    value = value.replace("por que", "por qué").replace("por si solo", "por sí solo")
    # Only whole-word contractions: this deliberately avoids changing a word
    # that merely contains either sequence.
    value = re.sub(r"\bde el\b", "del", value, flags=re.IGNORECASE)
    value = re.sub(r"\ba el\b", "al", value, flags=re.IGNORECASE)
    value = value.replace("desde que expectativa", "desde qué expectativa")
    value = value.replace("anotar quien", "anotar quién").replace("explicar quien", "explicar quién")
    value = value.replace("cartas por quien", "cartas por quién")
    for plain, accented in _ACCENTS.items():
        value = re.sub(rf"\b{plain}\b", accented, value)
    # Seed data is assembled into several discourse orders.  A lower-case
    # article after a full stop is a sentence boundary, not a continuation.
    value = re.sub(
        r"([.!?]\s+)([a-záéíóúüñ])",
        lambda match: match.group(1) + match.group(2).upper(),
        value,
    )
    return value


SEEDS = [tuple(seed[:1]) + tuple(_polish_spanish(value) for value in seed[1:]) for seed in SEEDS]

PARAPHRASES = {
    "no todo relato necesita un giro sorpresivo": "Un cuento breve puede funcionar aunque su final no revele una sorpresa.",
    "ayudar no autoriza a decidir por otros": "Brindar apoyo no concede el derecho de sustituir las decisiones de quien recibe la ayuda.",
    "una medición no reemplaza el diálogo con familias": "Los datos del recorrido deben complementarse con lo que expresan las familias, no sustituirlo.",
    "adivinar al culpable no es la única forma de leer bien": "Comprender una novela policial no se reduce a anticipar quién cometió el crimen.",
    "las fechas siguen siendo necesarias para contextualizar": "Ordenar las fotografías por uso no vuelve prescindibles las fechas: estas permiten situarlas en su época.",
    "el silencio también puede tener causas que conviene investigar": "No responder también puede deberse a razones que la encuesta todavía necesita explorar.",
    "un error registrado no prueba por sí solo una conclusión": "Anotar un resultado fallido permite revisar el método, pero no basta para demostrar una tesis.",
    "corregir una nota no borra el efecto del error inicial": "Rectificar una noticia es necesario, aunque no elimina las consecuencias que produjo el dato equivocado.",
    "los rumores pueden revelar percepciones, no hechos confirmados": "Un rumor sirve para estudiar lo que la gente creía, pero no confirma que el hecho ocurriera.",
    "explicar símbolos no obliga a usarlos siempre igual": "Dar significado a los símbolos no exige que su uso permanezca invariable.",
    "mencionar una objeción no basta si no se la aborda": "Nombrar una crítica no equivale a responderla.",
    "un dato de pérdida debe compararse con el volumen comprado": "Para interpretar una merma hay que relacionarla con la cantidad total que se adquirió.",
    "un resumen aprobado no resuelve por sí solo el conflicto": "Que ambas partes acepten el resumen no significa que la disputa haya terminado.",
    "comprender el motivo no excusa difundir información falsa": "Entender por qué alguien compartió un rumor no vuelve aceptable propagarlo.",
}

ANALOGIES = [
    "Una clínica prueba recordatorios de citas, compara las ausencias y revisa el piloto con pacientes antes de ampliarlo.",
    "Una escuela cambia el orden de una práctica, contrasta los resultados con su línea base y consulta a los estudiantes antes de mantenerlo.",
    "Un municipio ensaya señales en dos cruces, mide los incidentes y solo extiende la medida después de una nueva observación.",
    "Una biblioteca reorganiza una sala, registra los préstamos y escucha a sus usuarios antes de convertir el cambio en regla.",
    "Una cooperativa modifica un turno de atención, mide las esperas y ajusta la decisión con los reclamos recibidos.",
    "Un museo prueba una guía breve, compara la comprensión de dos grupos y conserva el cambio sujeto a revisión.",
    "Un mercado separa una fila rápida, registra tiempos reales y corrige el piloto al detectar efectos en las otras filas.",
    "Un equipo de transporte prueba una ruta, compara duración y accesibilidad, y consulta a los viajeros antes de adoptarla.",
    "Una asociación vecinal publica sus gastos, detecta una diferencia y corrige el registro antes de afirmar que el presupuesto está equilibrado.",
    "Una editora compara dos versiones de un artículo, explica qué cambió y deja constancia de una duda que aún debe verificarse.",
    "Un equipo de salud prueba un nuevo horario, registra quiénes lograron atenderse y ajusta el plan sin prometer que servirá para todos los turnos.",
    "Una escuela revisa sus normas con estudiantes, contrasta las quejas con las actas y modifica solo lo que la evidencia y el diálogo justifican.",
    "Un archivo clasifica cartas por recorrido, contrasta una fecha dudosa con otras fuentes y conserva la nota de incertidumbre en su catálogo.",
    "Un comedor compara desperdicio y raciones servidas, cambia una compra y revisa el efecto antes de concluir que el problema desapareció.",
    "Un museo añade el origen de cada objeto, escucha a las familias y corrige una etiqueta cuando una fuente aporta un contexto distinto.",
    "Una cooperativa separa dos tipos de gasto, compara los meses y explica a sus socios qué conclusión permite el registro y cuál no.",
    "Un grupo de lectura anota pistas antes del final, contrasta sus hipótesis y conserva las que el texto realmente respalda.",
    "Una radio publica una corrección, revisa cómo circuló el error y ajusta su protocolo sin fingir que el daño inicial no existió.",
    "Una brigada mide tres cruces, conversa con familias y ensaya una señalización; después conserva los datos que justifican mantener o cambiar la medida.",
]

QUOTAS = [
    ("Tesis o postura", 12), ("Argumento central", 11), ("Sintesis argumentativa", 11),
    ("Inferencia", 16), ("Parafrasis", 14), ("Reforzamiento", 10),
    ("Debilitamiento o refutacion", 10), ("Tono e intencion", 9), ("Titulo o subtitulo", 9),
    ("Continuador", 8), ("Situacion analoga", 8), ("Destinatario o contexto", 7),
    ("Coincidencia o divergencia", 10), ("Analisis visual", 15),
]
SKILLS = [skill for skill, amount in QUOTAS for _ in range(amount)]

# Intercalamos las habilidades para que dos preguntas de un mismo estímulo no sean
# variaciones de la misma consigna.
_remaining = {skill: amount for skill, amount in QUOTAS}
PAIR_SKILLS = []
while _remaining:
    available = sorted(_remaining, key=lambda item: (-_remaining[item], item))
    first, second = available[0], available[1]
    PAIR_SKILLS.extend((first, second))
    for selected in (first, second):
        _remaining[selected] -= 1
        if _remaining[selected] == 0:
            del _remaining[selected]


def _stimulus(seed, index, visual=False, dialogue=False):
    topic, subject, proposal, support, qualifier, actor, record = seed
    actor_genitive = actor.replace("el ", "del ", 1)
    if dialogue:
        return (f"En la reunión sobre {subject}, {actor} abrió {record} antes de hablar.\n\n"
                f"{actor.capitalize()}: «Propongo {proposal}. No es una intuición: {support}».\n"
                f"Vecino: «Coincido en que hay que revisar esa evidencia; aun así, {qualifier}».\n"
                f"{actor.capitalize()}: «De acuerdo. Entonces el acta debe registrar el límite y fijar una revisión dentro de un mes».\n\n"
                "Los asistentes aprobaron comparar los resultados posteriores, no declarar resuelto el asunto esa misma tarde."), None, "dialogue"
    if visual:
        values = [18 + (len(subject) * 3) % 27, 32 + (len(record) * 2) % 31, 24 + (len(proposal) % 29)]
        visual_data = {"title": f"Registro de {subject}", "type": "bar", "labels": ["Semana 1", "Semana 2", "Semana 3"], "values": values, "unit": "casos registrados"}
        visual_openings = ["La ficha de seguimiento presenta", "El tablero comparativo registra", "En el informe semanal aparecen", "La gráfica de control reúne", "El equipo organizó en barras", "La hoja de monitoreo muestra", "Este registro visual ordena", "La bitácora convertida en gráfico exhibe", "La comparación semanal despliega", "El resumen estadístico consigna", "La lámina de resultados reúne", "El panel de observación marca", "La serie de barras describe", "El cuadro de seguimiento contrasta", "La síntesis numérica reporta", "El registro acumulado separa", "La medición periódica ilustra", "El reporte de campo ordena", "La gráfica elaborada por el equipo muestra", "La tabla transformada en barras detalla"]
        opening_index = (sum(ord(char) for char in subject + record) + index) % len(visual_openings)
        visual_forms = [
            f"{visual_openings[opening_index]} tres semanas de seguimiento sobre {subject}. A partir de esos datos, {actor} propone {proposal}, pues {support}. Sin embargo, precisa que {qualifier}. Por eso el equipo contrasta el gráfico con notas de campo y con {record}: las barras informan cantidades, no explican por sí solas sus causas.",
            f"Para discutir {subject}, {actor} presentó el registro visual y planteó {proposal}. Su razón fue concreta: {support}. La ficha conserva una advertencia que no debe perderse: {qualifier}. Antes de decidir, el grupo revisará {record} y separará lo que las cifras muestran de lo que todavía habría que investigar.",
            f"El gráfico resume una parte del seguimiento de {subject}. Al leerlo, {actor} defendió {proposal} porque {support}; no obstante, recordó que {qualifier}. La recomendación queda así condicionada: se leerán las barras junto con {record}, sin atribuir intenciones ni motivos que no fueron medidos.",
            f"En la sesión de trabajo, el tablero sobre {subject} acompañó una propuesta: {proposal}. {actor.capitalize()} la justificó señalando que {support}. También dejó claro que {qualifier}. El reporte pide usar los valores para comparar semanas y consultar {record} antes de convertir una diferencia numérica en una explicación general.",
        ]
        return visual_forms[index % len(visual_forms)], visual_data, "visual"
    forms = [
        f"Cuando revisó {record} para analizar {subject}, {actor} encontró un detalle que había pasado inadvertido: {support}. En vez de anunciar una solución inmediata, planteó {proposal}. La propuesta generó interés porque conecta un problema concreto con una acción verificable. Sin embargo, en la conversación insistió en que {qualifier}. El grupo acordó probar el cambio durante un periodo breve, recoger observaciones de quienes participan y discutir después si el resultado justifica mantenerlo.",
        f"Una nota de trabajo sobre {subject} parte de una pregunta sencilla: ¿qué conviene hacer antes de decidir? Su responsable, {actor}, responde que conviene {proposal}. La razón presentada es que {support}. El texto no vende la medida como fórmula universal: advierte que {qualifier}. Para no convertir esa advertencia en una excusa para no actuar, propone revisar {record}, comparar el antes y el después, y publicar el criterio con el que se evaluará la experiencia.",
        f"Durante una visita vinculada con {subject}, {actor} observó que varias personas discutían sin contar con el mismo registro. Entonces mostró {record} y explicó que {support}. A partir de ese hallazgo defendió {proposal}. Su intervención no busca imponer una respuesta cerrada, sino ordenar la discusión: reconoce que {qualifier}. El cierre del informe pide ensayar la alternativa, documentar sus efectos y corregirla si las nuevas evidencias contradicen la expectativa inicial.",
        f"El debate sobre {subject} suele reducirse a una elección apresurada. Frente a ello, {actor} propone {proposal}. Según su argumento, {support}. Esa relación es el núcleo de su propuesta, no una promesa de éxito automático. De hecho, aclara que {qualifier}. El documento recomienda conservar {record}, invitar a quienes usan el servicio a revisar los resultados y distinguir entre un dato útil y una conclusión que todavía requiere contraste.",
        f"En una crónica breve, {actor} cuenta cómo cambió la conversación sobre {subject}. Al inicio predominaban opiniones opuestas; luego apareció {record}. Su lectura mostró que {support}. Por eso sugirió {proposal}. La crónica no presenta el cambio como definitivo: anota que {qualifier}. La escena termina con un acuerdo modesto: volver a medir, escuchar objeciones y decidir con un registro más completo que el disponible al comienzo.",
        f"Para orientar una decisión sobre {subject}, {actor} organizó una ficha con hallazgos y dudas. El hallazgo principal fue que {support}. De allí deriva su propuesta de {proposal}. La ficha incluye una advertencia deliberada: {qualifier}. Esa cautela no cancela la recomendación; delimita lo que puede esperarse de ella. Como siguiente paso, se pide revisar {record}, identificar cambios no previstos y explicar públicamente por qué se conserva o modifica la medida.",
        f"Un editorial local analiza {subject} sin recurrir a consignas. Su autor, {actor}, defiende {proposal} porque {support}. Luego introduce una reserva: {qualifier}. Con esa reserva evita confundir una correlación o una experiencia puntual con una ley general. El editorial concluye que {record} debe quedar disponible para que otros revisen el razonamiento, cuestionen sus supuestos y propongan ajustes antes de transformar la propuesta en una regla permanente.",
        f"La reunión dedicada a {subject} terminó con una propuesta concreta: {proposal}. {actor} la justificó señalando que {support}. Algunos asistentes querían ejecutar el cambio sin demora; otros preferían no mover nada. La síntesis final eligió una tercera vía: actuar con seguimiento, pues {qualifier}. El acta encarga revisar {record} en la siguiente sesión y comparar los resultados con el problema que motivó el acuerdo, no con impresiones aisladas.",
    ]
    return forms[index % len(forms)], None, "text"


def _content(skill, seed, passage_text, visual):
    topic, subject, proposal, support, qualifier, actor, record = seed
    actor_genitive = f"del {actor[3:]}" if actor.startswith("el ") else f"de {actor}"
    variant = sum(ord(char) for char in subject + proposal) % 4
    correct = ""
    if skill == "Tesis o postura":
        q = [
            f"¿Cuál es la postura principal {actor_genitive} sobre {subject}?",
            f"¿Qué decisión defiende el texto al tratar {subject}?",
            f"¿Qué idea organiza la intervención {actor_genitive}?",
            f"¿Con qué planteamiento se compromete el autor en este caso?",
        ][variant]
        correct = f"Conviene {proposal}, con revisión del contexto."
    elif skill == "Argumento central":
        q = ["¿Qué razón sostiene directamente la propuesta del texto?", "¿Cuál es el apoyo más cercano a la recomendación?", "¿En qué dato se apoya la medida planteada?", "¿Qué premisa convierte la propuesta en una acción razonada?"][variant]
        correct = support.capitalize() + "."
    elif skill == "Sintesis argumentativa":
        q = ["¿Cuál sintetiza mejor la argumentación?", "¿Qué opción conserva propuesta, razón y reserva?", "¿Cuál resume el razonamiento sin borrar su límite?", "¿Qué formulación recoge con mayor precisión el argumento completo?"][variant]
        correct = f"El texto propone {proposal} porque {support}; al mismo tiempo advierte que {qualifier}."
    elif skill == "Inferencia":
        q = ["¿Qué se puede inferir válidamente?", "A partir del caso, ¿qué conclusión prudente se sostiene?", "¿Qué consecuencia metodológica se desprende del estímulo?", "¿Cuál es una lectura posible sin añadir hechos externos?"][variant]
        correct = (f"El equipo necesita contrastar el registro con {record} antes de atribuir causas." if visual else
                   f"La decisión no debería tomarse solo por costumbre, sino tras revisar {record}.")
    elif skill == "Parafrasis":
        q = [
            f"¿Qué opción parafrasea mejor la precisión «{qualifier}»?",
            f"¿Cómo se puede reformular «{qualifier}» sin alterar el matiz?",
            f"¿Qué enunciado expresa el mismo límite que «{qualifier}»?",
            f"Elige la versión equivalente de la advertencia del texto.",
        ][variant]
        correct = PARAPHRASES.get(qualifier, "La cautela expresada conserva su importancia aunque se aplique la propuesta.")
    elif skill == "Reforzamiento":
        q = [f"¿Qué dato reforzaría más la propuesta {actor_genitive}?", "¿Qué nueva evidencia daría mayor respaldo al razonamiento?", "¿Qué hallazgo vuelve más sólida la recomendación?", "¿Qué observación pondría a prueba la razón central y la apoyaría?"][variant]
        confirmations = 38 + (sum(ord(char) for char in subject) % 17)
        correct = f"En un segundo seguimiento, tras aplicar la medida, {confirmations} de 60 registros mostraron de nuevo que {support}."
    elif skill == "Debilitamiento o refutacion":
        q = [f"¿Qué hallazgo debilitaría más la propuesta {actor_genitive}?", "¿Qué resultado cuestionaría con más fuerza el vínculo central?", "¿Qué evidencia obligaría a revisar la recomendación?", "¿Qué dato afecta directamente la razón ofrecida para actuar?"][variant]
        correct = f"En un caso comparable se aplicó la medida, pero el seguimiento no volvió a mostrar que {support}."
    elif skill == "Tono e intencion":
        q = "¿Qué tono predomina en el texto?"
        correct = "Propositivo y cauteloso: recomienda una acción sin ocultar su límite."
    elif skill == "Titulo o subtitulo":
        q = "¿Cuál es el título más adecuado?"
        correct = f"Decidir con registros: una propuesta para {subject}"
    elif skill == "Continuador":
        q = "¿Cuál sería un continuador coherente?"
        correct = f"El siguiente paso será comparar {record} con nuevas observaciones y ajustar la medida si es necesario."
    elif skill == "Situacion analoga":
        q = ["¿Qué situación es análoga al razonamiento del texto?", "¿En cuál caso se sigue una relación semejante entre evidencia, acción y cautela?", "¿Qué ejemplo traslada la lógica del caso a otro ámbito?", "¿Dónde se decide de modo comparable, sin convertir un dato parcial en certeza?"][variant]
        correct = ANALOGIES[(sum(ord(char) for char in subject) + variant) % len(ANALOGIES)]
    elif skill == "Destinatario o contexto":
        q = "¿A qué destinatario parece dirigirse principalmente el texto?"
        correct = f"A personas que participan en decisiones prácticas sobre {subject}."
    elif skill == "Coincidencia o divergencia":
        q = "¿En qué coinciden los interlocutores?"
        correct = "En que la evidencia debe revisarse antes de presentar el acuerdo como definitivo."
    else:
        vals = visual["values"]
        labels = visual["labels"]
        highest_index = max(range(len(vals)), key=vals.__getitem__)
        q = ["Según el gráfico, ¿qué afirmación está mejor respaldada?", "¿Qué comparación puede afirmarse solo con los valores mostrados?", "¿Cuál enunciado describe correctamente el punto más alto del registro?", "Sin explicar causas, ¿qué dato permite sostener la gráfica?"][variant]
        correct = f"La {labels[highest_index]} registra el valor más alto ({vals[highest_index]} casos), por encima de las otras semanas."
    wrongs_by_skill = {
        "Tesis o postura": [f"Conviene conservar la práctica actual aunque {support}.", f"Debe decidirse sin consultar {record}.", f"La reserva del texto obliga a abandonar toda medida."],
        "Argumento central": [f"{record.capitalize()} ya existe y por eso basta para decidir.", f"El asunto interesa a muchas personas, aunque no se explique por qué.", f"La propuesta evita cualquier discusión futura."],
        "Sintesis argumentativa": [f"El texto rechaza toda intervención porque {qualifier}.", f"El texto afirma que un registro sustituye la deliberación.", f"El texto presenta una solución segura sin condiciones."],
        "Inferencia": [f"La revisión de {record} garantiza que nadie discrepará.", f"El texto demuestra que el problema desaparecerá pronto.", f"La propuesta fue aplicada y evaluada con éxito definitivo."],
        "Parafrasis": ["La medida funciona en cualquier circunstancia y no requiere revisión.", "La advertencia impide intentar cualquier cambio.", "La medida solo importa si no se registra su resultado."],
        "Reforzamiento": ["Un comentario favorable afirma que la medida gusta, pero no compara ningún resultado.", "Un caso aislado describe una mejora sin aplicar la propuesta ni medir el efecto.", "Una noticia sobre otro asunto celebra una actividad relacionada, pero no evalúa el vínculo central."],
        "Debilitamiento o refutacion": ["Una encuesta confirma que el problema preocupa a los vecinos.", "El equipo publica el registro que usó para decidir.", "Un participante repite la propuesta con otras palabras."],
        "Tono e intencion": ["Triunfalista y definitivo: declara cerrado el debate.", "Burlón y despectivo: desacredita a quienes discrepan.", "Indiferente: enumera hechos sin proponer un curso de acción."],
        "Titulo o subtitulo": [f"Historia completa de {subject}", "Una certeza sin necesidad de pruebas", "Reglas para evitar toda discusión"],
        "Continuador": [f"Con los datos actuales, se prohibirá cuestionar la medida.", "La experiencia se declarará exitosa antes de medirla.", f"Se destruirá {record} para no retrasar la decisión."],
        "Situacion analoga": ["Una persona elige un tratamiento solo porque un anuncio lo promete.", "Un jurado decide sin leer los trabajos ni explicar criterios.", "Una administración repite una regla aun cuando los registros muestran otro problema."],
        "Destinatario o contexto": ["A lectores que buscan una narración fantástica sin decisiones reales.", "A especialistas que ya conocen el resultado y no necesitan evidencia.", "A un público al que se le pide memorizar fechas sin relacionarlas con un problema."],
        "Coincidencia o divergencia": ["En que la revisión de evidencia es innecesaria.", "En que el cambio debe declararse definitivo hoy mismo.", "En que el límite mencionado invalida cualquier prueba."],
        "Analisis visual": [f"La Semana 2 explica por sí sola por qué cambiaron los resultados.", f"La Semana 1 y la Semana 3 tienen el mismo valor, aunque el gráfico muestra cifras distintas.", "El gráfico demuestra una tendencia futura fuera de las tres semanas medidas."],
    }
    wrongs = wrongs_by_skill[skill]
    # The demanding skills receive competing readings tied to this very case,
    # rather than a stock list of obviously extreme statements.
    if skill == "Analisis visual":
        vals, labels = visual["values"], visual["labels"]
        highest = max(range(len(vals)), key=vals.__getitem__)
        lower = min(range(len(vals)), key=vals.__getitem__)
        remaining = next(position for position in range(len(vals)) if position not in {highest, lower})
        wrongs = [
            f"La {labels[remaining]} es la más alta ({vals[remaining]} casos), por lo que supera a la {labels[highest]}.",
            f"La diferencia entre semanas demuestra que {proposal} fue la causa del cambio.",
            f"Como la {labels[lower]} registra {vals[lower]} casos, el mismo descenso continuará necesariamente la semana siguiente.",
        ]
    elif skill == "Situacion analoga":
        wrongs = [
            "Un comité adopta una regla porque la mayoría la prefiere, sin revisar los registros ni sus efectos.",
            "Una oficina reúne datos de varios meses, pero los archiva y decide mantener una práctica por tradición.",
            "Un equipo encuentra una cifra llamativa y anuncia una solución definitiva sin contrastarla con otras fuentes.",
        ]
    elif skill == "Reforzamiento":
        wrongs = [
            f"Un participante dice que le parece conveniente {proposal}, pero no ofrece datos de seguimiento.",
            f"Una experiencia distinta obtuvo un resultado positivo, aunque no aplicó la medida ni examinó si {support}.",
            f"El registro creció en cantidad de entradas, pero no permite saber si se confirmó la observación central: {support}.",
        ]
    elif skill == "Debilitamiento o refutacion":
        wrongs = [
            f"El equipo confirma que {subject} merece atención, aunque no pone a prueba la relación con {support}.",
            f"Una nueva persona consulta {record} y llega a la misma propuesta sin presentar un resultado comparable.",
            f"La propuesta recibe comentarios favorables, pero no se mide si vuelve a ocurrir que {support}.",
        ]
    elif skill == "Parafrasis":
        wrongs = [
            "La reserva indica que la propuesta carece de valor y debe descartarse antes de probarla.",
            "El matiz permite aplicar la medida sin revisar circunstancias ni resultados posteriores.",
            "La advertencia equivale a afirmar que el registro ya demuestra una regla universal.",
        ]
    # Replace accidental duplicate if the correct uses comparable terms; options stay distinct.
    return q, correct, wrongs


def _make_exercise(index, skill, seed):
    topic, subject, proposal, support, qualifier, actor, record = seed
    pair_index = (index - 151) // 2
    pair = PAIR_SKILLS[pair_index * 2 : pair_index * 2 + 2]
    visual_needed = "Analisis visual" in pair
    dialogue_needed = not visual_needed and "Coincidencia o divergencia" in pair
    text, visual, kind = _stimulus(seed, pair_index, visual=visual_needed, dialogue=dialogue_needed)
    # The forms insert roles after seed normalization; pass the assembled
    # stimulus through the same conservative Spanish cleanup.
    text = _polish_spanish(text)
    question, correct, wrongs = _content(skill, seed, text, visual)
    prompts = {
        "Inferencia": [f"Relaciona los indicios de {subject}.", f"No añadas causas que el caso no ofrece sobre {subject}.", f"Distingue lo necesario de lo posible en {subject}.", f"Parte de lo dicho sobre {subject}, no de supuestos externos."],
        "Parafrasis": [f"Conserva el sentido preciso del caso de {subject}.", f"Evita ampliar la reserva expresada en {subject}.", f"Busca una reformulación equivalente para {subject}.", f"Mantén el matiz, no solo las palabras, en {subject}."],
        "Analisis visual": [f"Lee primero etiquetas y valores de {subject}.", f"Compara las tres barras antes de interpretar {subject}.", f"Diferencia una cifra observada de una causa en {subject}.", f"Responde solo con lo medido en {subject}."],
    }
    defaults = [f"Vincula tu elección con el caso de {subject}.", f"Elige a partir de la evidencia de {subject}.", f"Atiende a la relación central planteada en {subject}.", f"Descarta alternativas que exceden el caso de {subject}."]
    if skill == "Tesis o postura":
        defaults = ["Distingue la propuesta de los datos que la apoyan.", "Elige la idea que el autor busca defender.", "No confundas la conclusión con una reserva del caso.", "Identifica qué decisión organiza el razonamiento."]
    question = f"{question} {(prompts.get(skill, defaults))[(index - 151) % 4]}"
    correct_id = f"o{(index - 151) % 4 + 1}"
    def distractor_feedback(answer, position):
        if skill == "Reforzamiento":
            if "parece conveniente" in answer:
                return ("Expresa una opinión favorable, pero no aporta resultados que comprueben la razón central.", "opinión sin datos")
            if "experiencia distinta" in answer:
                return ("Describe un caso no comparable: no aplicó la medida ni evaluó la relación que se quiere reforzar.", "caso no comparable")
            return ("Aumenta la cantidad de registros, pero no confirma la relación central del argumento.", "evidencia insuficiente")
        if skill == "Titulo o subtitulo":
            if answer.startswith("Historia completa"):
                return ("Reduce el texto a una historia total, cuando aborda una decisión y su justificación.", "alcance excesivo")
            if answer.startswith("Una certeza"):
                return ("Atribuye certeza sin pruebas, opuesta al llamado a revisar registros.", "tesis opuesta")
            return ("Presenta reglas para cerrar el diálogo, aunque el texto propone contraste y ajuste.", "propósito invertido")
        if skill == "Tono e intencion":
            if answer.startswith("Triunfalista") or answer.startswith("Burlón"):
                return ("Inventa un tono que no aparece en la formulación razonada y cautelosa del estímulo.", "tono inventado")
            return ("Confunde una recomendación razonada con indiferencia; el texto sí orienta una acción.", "intención invertida")
        if skill == "Tesis o postura":
            if answer.startswith("Conviene conservar"):
                return ("Conserva la práctica actual en vez de recoger la medida que el texto defiende.", "postura desplazada")
            if answer.startswith("Debe decidirse sin consultar"):
                return ("Invierte el procedimiento: el estímulo pide consultar registros antes de decidir.", "procedimiento invertido")
            return ("Convierte una cautela en abandono total de la propuesta.", "falso dilema")
        skill_feedback = {
            "Titulo o subtitulo": [
                ("Reduce el texto a una historia total, cuando aborda una decisión y su justificación.", "alcance excesivo"),
                ("Atribuye certeza sin pruebas, opuesta al llamado a revisar registros.", "tesis opuesta"),
                ("Presenta reglas para cerrar el diálogo, aunque el texto propone contraste y ajuste.", "propósito invertido"),
                ("No nombra la relación central entre propuesta, evidencia y cautela.", "título desenfocado"),
            ],
            "Tono e intencion": [
                ("Inventa un cierre triunfalista que el texto evita al conservar reservas.", "tono inventado"),
                ("Inventa burla hacia interlocutores que el estímulo no desacredita.", "tono inventado"),
                ("Confunde una recomendación razonada con indiferencia; el texto sí orienta una acción.", "intención invertida"),
                ("Atribuye una certeza absoluta pese a la revisión prevista.", "certeza indebida"),
            ],
            "Tesis o postura": [
                ("Conserva la práctica actual en vez de recoger la medida que el texto defiende.", "postura desplazada"),
                ("Invierte el procedimiento: el estímulo pide consultar registros antes de decidir.", "procedimiento invertido"),
                ("Convierte una cautela en abandono total de la propuesta.", "falso dilema"),
                ("Presenta una postura ajena a la medida formulada.", "postura ajena"),
            ],
        }
        if skill in skill_feedback:
            return skill_feedback[skill][(position - 1) % 4]
        if "garantiza" in answer:
            return ("Convierte una revisión necesaria en una garantía de acuerdo; el caso solo propone contrastar información.", "garantía indebida")
        if "desaparecerá" in answer:
            return ("Atribuye un desenlace futuro que ningún dato del caso anticipa.", "pronóstico sin base")
        if "éxito definitivo" in answer or "definitivo hoy" in answer:
            return ("Confunde una prueba o un registro parcial con una conclusión definitiva.", "cierre prematuro")
        if "sin datos" in answer:
            return ("Apela a popularidad, pero no conecta la opinión con el efecto que la propuesta intenta demostrar.", "evidencia irrelevante")
        if "narración fantástica" in answer:
            return ("Cambia el género y el propósito: el texto orienta una decisión práctica sustentada en registros.", "destinatario ajeno")
        if "especialistas" in answer:
            return ("Supone un público que no necesita justificación, pese a que el texto explica razones y cautelas.", "contexto incompatible")
        if "memorizar fechas" in answer:
            return ("Reduce el texto a memorización, cuando propone usar información para decidir y revisar.", "propósito reducido")
        fallback = {
            1: ("Desplaza la propuesta hacia una conclusión más amplia que el caso no formula.", "ampliación indebida"),
            2: ("Niega o invierte un matiz que el texto conserva expresamente.", "inversión del matiz"),
            3: ("Introduce una condición ajena al procedimiento descrito en el estímulo.", "condición añadida"),
            4: ("Confunde el registro disponible con una afirmación que requeriría otra evidencia.", "evidencia insuficiente"),
        }[position]
        return (f"{fallback[0]} La frase «{answer}» no queda respaldada por el caso.", fallback[1])

    raw = []
    wi = iter(wrongs)
    for n in range(1, 5):
        oid = f"o{n}"
        answer = correct if oid == correct_id else next(wi)
        is_correct = oid == correct_id
        raw.append(dict(
            id=oid,
            text=answer,
            explanation=(f"Correcta: «{answer}» conserva el significado de «{qualifier}» sin agregar una regla absoluta." if is_correct and skill == "Parafrasis" else
                         f"Correcta: «{answer}» se apoya en que el texto exige contrastar el registro con otras fuentes antes de explicar causas." if is_correct and visual and skill == "Inferencia" else
                         f"Correcta: «{answer}» se sostiene en los valores del gráfico y no atribuye una causa que este no mide." if is_correct and skill == "Analisis visual" else
                         f"Correcta: «{answer}» recoge la propuesta, la razón o el límite que el estímulo visual formula de manera explícita." if is_correct and visual else
                         f"Correcta: «{answer}» conserva la propuesta y la relación explícita con «{support}»." if is_correct else
                         f"Incorrecta: {distractor_feedback(answer, n)[0]}"),
            trap=("respuesta correcta sustentada" if is_correct else distractor_feedback(answer, n)[1]),
        ))
    if skill == "Analisis visual":
        highest_index = max(range(len(visual["values"])), key=visual["values"].__getitem__)
        evidence = f"En el gráfico, la {visual['labels'][highest_index]} tiene {visual['values'][highest_index]} casos, el mayor valor mostrado."
    elif skill == "Parafrasis":
        evidence = f"La frase que debe reformularse aparece de manera literal: «{qualifier}». La clave conserva esa precisión sin ampliarla ni negarla."
    elif skill == "Tesis o postura":
        evidence = f"El texto propone «{proposal}» y lo justifica con «{support}»; la reserva «{qualifier}» limita su alcance, pero no anula la postura."
    elif skill == "Argumento central":
        evidence = f"La razón que enlaza el problema con la propuesta aparece de forma explícita: «{support}»."
    elif skill == "Sintesis argumentativa":
        evidence = f"La síntesis debe integrar «{proposal}», la razón «{support}» y el límite «{qualifier}»."
    elif skill == "Coincidencia o divergencia":
        evidence = "Ambos interlocutores aceptan revisar la evidencia y acuerdan registrar el límite antes de presentar el resultado como definitivo."
    elif skill == "Inferencia":
        evidence = f"El texto conserva {record} para contrastar el resultado y evita atribuir causas sin revisión; de allí se desprende la clave."
    elif skill in {"Reforzamiento", "Debilitamiento o refutacion"}:
        evidence = f"El vínculo que la nueva evidencia debe confirmar o cuestionar es «{support}», presentado como razón para «{proposal}»."
    else:
        evidence = f"La evidencia está en «{support}» y «{qualifier}», ambas afirmaciones literales del estímulo."
    return dict(
        id=f"tl-{index}",
        passage_id=f"passage-{((index - 151) // 2) + 151:03d}",
        skill=skill,
        group=SKILL_GROUP[skill],
        topic=topic,
        stars={"Titulo o subtitulo": 2, "Destinatario o contexto": 2, "Tono e intencion": 2,
               "Tesis o postura": 3, "Argumento central": 3, "Continuador": 3,
               "Parafrasis": 3, "Coincidencia o divergencia": 5, "Analisis visual": 1,
               "Inferencia": 4, "Situacion analoga": 4, "Reforzamiento": 4,
               "Debilitamiento o refutacion": 4, "Sintesis argumentativa": 4}[skill],
        target_seconds={1: 45, 2: 60, 3: 75, 4: 95, 5: 120}[{"Titulo o subtitulo": 2, "Destinatario o contexto": 2, "Tono e intencion": 2,
               "Tesis o postura": 3, "Argumento central": 3, "Continuador": 3,
               "Parafrasis": 3, "Coincidencia o divergencia": 5, "Analisis visual": 1,
               "Inferencia": 4, "Situacion analoga": 4, "Reforzamiento": 4,
               "Debilitamiento o refutacion": 4, "Sintesis argumentativa": 4}[skill]],
        stimulus_kind=kind,
        text=text,
        visual=visual,
        question=question,
        options=raw,
        correct_option_id=correct_id,
        evidence=evidence,
        trap=("Tomar una recomendación condicionada como si fuera una garantía." if skill not in {"Analisis visual", "Coincidencia o divergencia"} else
              "Sustituir la relación visible por una afirmación no mostrada."),
        rule=("La respuesta debe conservar propuesta, evidencia y condición; un extremo cambia el sentido." if skill != "Analisis visual" else
              "En una visualización, compara etiquetas y valores antes de interpretar causas."),
        method=("Localiza la propuesta, su razón y su límite; verifica que la alternativa conserve los tres." if skill != "Analisis visual" else
                "Lee título, unidad y valores; identifica el mayor o menor valor y responde solo lo que el gráfico permite."),
        mirror_tags=[skill.lower(), topic.lower(), "evidencia", "lectura-admision"],
        review_status="structurally-reviewed",
    )


E = [_make_exercise(151 + i, PAIR_SKILLS[i], SEEDS[(i // 2) % len(SEEDS)]) for i in range(150)]

assert len(E) == 150
assert len({item["id"] for item in E}) == 150
assert len({item["passage_id"] for item in E}) == 75
assert all(sum(o["id"] == x["correct_option_id"] for o in x["options"]) == 1 for x in E)
