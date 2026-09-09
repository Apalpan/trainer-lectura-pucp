# -*- coding: utf-8 -*-
"""Banco A: 150 ejercicios originales, deterministas y public-safe.

Los veinte primeros adaptan el banco histórico de la aplicación.  Los restantes
son casos nuevos: la academia solo informó la taxonomía de habilidades, nunca el
texto, preguntas ni alternativas aquí publicados.
"""
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
_spec = spec_from_file_location("trainer_lectura_legacy", ROOT / "data.py")
_legacy_module = module_from_spec(_spec)
_spec.loader.exec_module(_legacy_module)

SKILLS = {
    "Tesis / postura": "Tesis o postura",
    "Argumento central": "Argumento central",
    "Síntesis argumentativa": "Sintesis argumentativa",
    "Inferencia / se colige": "Inferencia",
    "Paráfrasis": "Parafrasis",
    "Reforzamiento": "Reforzamiento",
    "Debilitamiento / refutación": "Debilitamiento o refutacion",
    "Tono": "Tono e intencion",
    "Subtítulo / título": "Titulo o subtitulo",
    "Continuador": "Continuador",
    "Situación análoga": "Situacion analoga",
    "Destinatario / dónde aparecería": "Destinatario o contexto",
    "Coincidencia / divergencia": "Coincidencia o divergencia",
    "Análisis de imagen": "Analisis visual",
}
GROUPS = {
    "Tesis o postura": "Tesis y argumentos", "Argumento central": "Tesis y argumentos",
    "Sintesis argumentativa": "Tesis y argumentos", "Inferencia": "Inferencia y parafrasis",
    "Parafrasis": "Inferencia y parafrasis", "Reforzamiento": "Refuerzo y refutacion",
    "Debilitamiento o refutacion": "Refuerzo y refutacion", "Tono e intencion": "Tono y forma",
    "Titulo o subtitulo": "Tono y forma", "Continuador": "Tono y forma",
    "Situacion analoga": "Aplicacion", "Destinatario o contexto": "Aplicacion",
    "Coincidencia o divergencia": "Aplicacion", "Analisis visual": "Aplicacion",
}
SKILL_DISPLAY = {
    "Sintesis argumentativa": "Síntesis argumentativa", "Parafrasis": "Paráfrasis",
    "Debilitamiento o refutacion": "Debilitamiento o refutación",
    "Tono e intencion": "Tono e intención", "Titulo o subtitulo": "Título o subtítulo",
    "Situacion analoga": "Situación análoga", "Analisis visual": "Análisis visual",
}
TOPIC_DISPLAY = {
    "Ciudadania": "Ciudadanía", "Tecnologia": "Tecnología", "Educacion": "Educación",
    "Economia": "Economía", "Etica": "Ética",
}
PARAPHRASES = {
    "una decisión clínica necesita confirmar un dato antes de concluir": "Una decisión médica no debe apoyarse en una medición aislada: primero necesita ser comprobada.",
    "señalar el origen de un contenido ayuda a evaluarlo": "Conocer la procedencia de una publicación facilita juzgar su confiabilidad.",
    "reparar extiende el uso de productos y evita residuos": "Arreglar un objeto prolonga su vida útil y reduce lo que se desecha.",
    "la autoevaluación convierte el estudio en una actividad consciente": "Comprobar la propia comprensión hace que el estudio sea más deliberado.",
    "separar afirmaciones de evidencia mejora la conversación electoral": "Distinguir lo que se asegura de las pruebas disponibles eleva la calidad del debate electoral.",
    "mostrar el procedimiento de verificación fortalece una corrección": "Explicar cómo se comprobó un dato vuelve más sólida su rectificación.",
    "una recomendación de salud es más fiable cuando evita promesas absolutas": "Un consejo sanitario resulta más confiable si no ofrece garantías totales.",
    "una instrucción concreta puede reducir el riesgo de fraude digital": "Una indicación de seguridad clara puede disminuir la exposición a estafas en línea.",
    "adaptar el diseño vegetal al clima reduce costos de mantenimiento": "Elegir vegetación adecuada al entorno disminuye los recursos necesarios para cuidarla.",
    "clasificar funciones de las oraciones mejora la argumentación": "Reconocer el papel que cumple cada oración fortalece la capacidad de argumentar.",
    "asignar responsables y plazos hace verificables los acuerdos": "Un compromiso puede controlarse cuando indica quién lo atenderá y cuándo debe cumplirlo.",
    "cambiar una hipótesis ante evidencia contraria es parte del método científico": "Revisar una explicación cuando los datos la contradicen forma parte de la práctica científica.",
}
SECONDS = {"fácil": 45, "medio": 75, "difícil": 120}
STAR_SECONDS = {1: 45, 2: 60, 3: 75, 4: 95, 5: 120}
LEGACY_EVIDENCE = {
    1: "El cierre afirma: «sostengo que la red de ciclovías debe ampliarse». ",
    2: "«Menos del 2 % de la captura termina en un plato» y casi toda se transforma en harina.",
    3: "Las pancartas preguntan por «el del Tricentenario 2121» y el dirigente ironiza sobre una nueva excusa.",
    4: "El texto explica que durante el sueño se consolida lo estudiado en la memoria de largo plazo.",
    5: "La enfermedad asociada al azúcar y la caída de compra cuando sube el precio conectan daño y medida.",
    6: "El último enunciado resume una organización basada en comercio y religión, no en fuerza.",
    7: "La postura del autor depende de estudios posteriores que hallan rendimiento híbrido igual o mayor.",
    8: "Lucía dice que prohibir es «taparse los ojos»; Marco concede que la prohibición total es inaplicable.",
    9: "La última frase pide prepararse para menos agua disponible; reservorios y uso eficiente desarrollan esa salida.",
    10: "Las instrucciones, el registro y el tono práctico orientan el texto a un usuario que debe actuar.",
    11: "La argumentación distingue tareas: pantalla para explorar y papel para una comprensión profunda.",
    12: "El contraste entre nueve objetos y un teléfono, junto a «¿quién nos desconecta?», produce la crítica.",
    13: "El dato pertinente une biblioteca, acceso a internet y escolares que no tienen conexión en casa.",
    14: "Chequeos aun sin síntomas repiten la estructura de prevención temprana ante una falla silenciosa.",
    15: "Tras conceder costos, el autor llama a la gratuidad mensual «la mejor inversión cultural». ",
    16: "El texto contrapone menor transmisión familiar con nuevos espacios públicos para el quechua.",
    17: "Rosa pide cobrar ahora; Julio acepta el cobro solo después de contar con transporte digno.",
    18: "La refutación válida cuestiona que ensayos en población sana se trasladen sin más a otra población.",
    19: "El autor rechaza demonizar dispositivos y propone asignar a cada soporte una tarea distinta.",
    20: "La frase contrapone el papel como soporte con el testimonio único de vidas que ese papel preservaba.",
}
METHODS = {
    "Tesis o postura": "Ubica la conclusión defendida, sobre todo después de conectores como 'pero', 'por eso' o 'sin embargo'.",
    "Argumento central": "Separa datos y ejemplos de la razón que los conecta con la conclusión.",
    "Sintesis argumentativa": "Resume evidencia, conclusión y matiz; elimina opciones que solo recogen una parte.",
    "Inferencia": "Une dos datos explícitos y conserva su alcance: no agregues causalidad, cantidad ni certeza.",
    "Parafrasis": "Cambia las palabras, no la relación lógica: revisa sujeto, condición y grado de certeza.",
    "Reforzamiento": "Busca el dato independiente que haga más probable la premisa central, no un ejemplo simpático.",
    "Debilitamiento o refutacion": "Ataca el puente entre evidencia y conclusión con un dato comparable, no a quien escribe.",
    "Tono e intencion": "Lee marcas de lenguaje, selección de ejemplos y propósito; no confundas tema con tono.",
    "Titulo o subtitulo": "Elige la etiqueta que cubre el asunto y el hallazgo principal sin agrandar un detalle.",
    "Continuador": "Retoma la última relación del texto y avanza una consecuencia, condición o acción coherente.",
    "Situacion analoga": "Abstrae la estructura causal antes de comparar temas: misma lógica, no mismas palabras.",
    "Destinatario o contexto": "Relaciona vocabulario, detalle y llamada a la acción con la necesidad concreta del lector.",
    "Coincidencia o divergencia": "Formula la misma pregunta a ambos hablantes y compara sus respuestas, no sus temas.",
    "Analisis visual": "Lee título, escala y comparación antes de interpretar: el gráfico muestra proporciones, no causas por sí solo.",
}


def _legacy_item(item):
    skill = SKILLS[item["tipo"]]
    correct = f"o{item['ans'] + 1}"
    kind = "visual" if skill == "Analisis visual" else "dialogue" if "<b>" in item["texto"] else "text"
    return dict(
        id=f"tl-{item['n']:03d}", passage_id=f"legacy-{item['n']:03d}", skill=skill,
        group=GROUPS[skill], topic=("Ciudadania" if item["n"] % 3 == 0 else "Ciencia"),
        stars={"fácil": 2, "medio": 3, "difícil": 4}[item["nivel"]],
        target_seconds=STAR_SECONDS[{"fácil": 2, "medio": 3, "difícil": 4}[item["nivel"]]], stimulus_kind=kind, text=item["texto"],
        visual={"title": "Lectura visual original", "type": "described-visual", "data": []} if kind == "visual" else None,
        question=item["preg"],
        options=[dict(id=f"o{i + 1}", text=value, explanation=item["expl"][i],
                      trap="respuesta correcta" if i == item["ans"] else "distractor de lectura")
                 for i, value in enumerate(item["opts"])],
        correct_option_id=correct, evidence="Evidencia localizada: " + LEGACY_EVIDENCE[item["n"]],
        trap=item["trampa"], rule=item["regla"],
        method=METHODS[skill],
        mirror_tags=[skill.lower(), "legado", "lectura"], review_status="structurally-reviewed",
    )


E = [_legacy_item(x) for x in _legacy_module.E]

# Los 130 casos nuevos. Cada tupla contiene un microcaso original, su idea eje y tema.
SCENARIOS = [
    ("Ciencia", "Un equipo de astronomía instaló sensores en una loma urbana. Tras apagar luces cercanas durante dos semanas, detectó el doble de meteoros débiles que en el registro anterior.", "reducir la luz artificial mejora la observación de fenómenos tenues"),
    ("Salud", "Un centro de salud envió recordatorios por mensaje para las vacunas infantiles. En tres meses, las citas perdidas bajaron de 18 a 9 por cada cien programadas.", "los recordatorios oportunos reducen las citas de vacunación perdidas"),
    ("Tecnologia", "Una biblioteca probó un buscador que muestra por qué recomienda cada libro. Los usuarios encontraron fuentes pertinentes con menos consultas y reportaron mayor confianza.", "hacer visible el criterio de una recomendación mejora su uso"),
    ("Ambiente", "En un mercado se colocaron contenedores para restos orgánicos y se capacitó a los vendedores. Al mes, el volumen enviado al relleno sanitario cayó 27 por ciento.", "separar residuos orgánicos reduce la basura destinada al relleno"),
    ("Educacion", "Dos aulas resolvieron problemas de física: una explicó en voz alta cada paso y otra solo revisó la respuesta final. La primera corrigió más errores de razonamiento.", "explicar el procedimiento permite detectar errores antes que revisar solo el resultado"),
    ("Ciudadania", "El municipio publicó los gastos de parques en un tablero con montos y contratos descargables. Las consultas vecinales cambiaron de rumores generales a preguntas concretas.", "la información verificable mejora la calidad del control ciudadano"),
    ("Ciencia", "Una investigadora comparó semillas guardadas en seco y semillas expuestas a humedad. Las primeras germinaron con mayor frecuencia al inicio de la temporada.", "controlar la humedad conserva mejor la viabilidad de las semillas"),
    ("Salud", "Un comedor escolar sustituyó bebidas azucaradas por agua saborizada con fruta sin azúcar. Al finalizar el trimestre, la compra de gaseosas disminuyó sin bajar la asistencia.", "una alternativa atractiva puede desplazar un consumo menos saludable"),
    ("Tecnologia", "Un equipo de programación añadió pruebas automáticas antes de cada actualización. Los fallos detectados después de publicar una versión descendieron durante cuatro meses.", "las pruebas previas reducen errores que llegan a los usuarios"),
    ("Ambiente", "En una avenida se plantaron árboles jóvenes con riego temporal y protectores. Dos años después, sobrevivió una proporción mayor que en campañas sin seguimiento.", "el cuidado posterior determina el éxito de una reforestación"),
    ("Educacion", "Una profesora devolvió las evaluaciones con un error priorizado y una tarea breve de mejora. Sus estudiantes revisaron más sus procedimientos que cuando recibían solo una nota.", "la retroalimentación accionable promueve revisión y mejora"),
    ("Ciudadania", "Un barrio trasladó sus reuniones a horarios alternos y ofreció cuidado infantil. La participación de personas que antes no asistían aumentó de forma sostenida.", "el diseño de una participación inclusiva elimina barreras concretas"),
    ("Ciencia", "Un laboratorio repitió un experimento con una muestra mayor. El efecto apareció nuevamente, aunque fue menor que en el ensayo inicial.", "replicar con más datos permite estimar un efecto con mayor cautela"),
    ("Salud", "Un hospital redujo el ruido nocturno en una sala y registró menos despertares de pacientes. No cambió la medicación ni el número de enfermeras.", "el ambiente de descanso puede influir en la recuperación"),
    ("Tecnologia", "Una aplicación permitió guardar artículos para leer sin conexión. En zonas con señal irregular, aumentó la cantidad de lecturas terminadas.", "el acceso sin conexión evita que la conectividad interrumpa el aprendizaje"),
    ("Ambiente", "Una comunidad midió el caudal de un manantial antes y después de cercar la zona de recarga. En la estación seca, el caudal dejó de caer con la misma rapidez.", "proteger la recarga ayuda a sostener el agua en época seca"),
    ("Educacion", "Un instituto cambió una clase magistral por una sesión con preguntas breves intercaladas. La asistencia no varió, pero las respuestas correctas al final subieron.", "recuperar activamente información mejora la comprensión durante una clase"),
    ("Ciudadania", "Una oficina pública simplificó su formulario y agregó ejemplos de llenado. Los expedientes observados por errores formales se redujeron a la mitad.", "un trámite claro disminuye errores evitables de la ciudadanía"),
    ("Ciencia", "Una estación meteorológica escolar tomó medidas a la misma hora durante seis meses. Así distinguió una tendencia de temperatura de las variaciones de un solo día.", "medir de manera constante permite separar tendencia y anécdota"),
    ("Salud", "Una campaña de prevención usó imágenes claras y lenguaje sencillo para explicar el lavado de manos. Las familias recordaron mejor los pasos que con un afiche técnico.", "la claridad del mensaje facilita adoptar una práctica preventiva"),
    ("Tecnologia", "Un taller enseñó a verificar la fuente, fecha y autor de una publicación antes de compartirla. Luego, sus participantes detectaron más contenidos descontextualizados.", "la verificación básica mejora el juicio frente a información digital"),
    ("Ambiente", "Un edificio instaló medidores por piso y publicó el consumo semanal. Los pisos con mayor gasto identificaron fugas y ajustaron horarios de riego.", "medir y transparentar el consumo permite corregir desperdicios"),
    ("Educacion", "Un club de lectura pidió a sus integrantes formular una pregunta antes de abrir cada capítulo. Las conversaciones posteriores citaron más detalles del texto.", "preguntar antes de leer orienta la atención hacia evidencias"),
    ("Ciudadania", "Una radio local abrió un espacio para comparar propuestas de presupuesto participativo. Los participantes debían indicar costo, beneficio y responsable de cada idea.", "pedir criterios comparables mejora la deliberación pública"),
    ("Ciencia", "Una exposición mostró que una misma planta crece distinto según la luz recibida, pero mantuvo iguales el suelo y el agua en todos los recipientes.", "controlar variables permite atribuir con mayor seguridad un resultado"),
    ("Salud", "Un consultorio ofreció citas por videollamada para seguimientos sencillos y mantuvo atención presencial para señales de alarma. Bajaron los traslados innecesarios sin sustituir emergencias.", "la teleatención es útil cuando se aplica a casos apropiados"),
    ("Tecnologia", "Una plataforma pidió confirmar antes de borrar un archivo compartido y mostró quién podría perder acceso. Los borrados accidentales disminuyeron.", "una pausa informada previene errores digitales costosos"),
    ("Ambiente", "Pescadores y biólogos acordaron vedas breves cuando los registros mostraban juveniles en abundancia. La captura posterior fue más estable que en temporadas sin acuerdo.", "ajustar la extracción a evidencia protege la continuidad del recurso"),
    ("Educacion", "Una estudiante alternó ejercicios fáciles y difíciles en vez de practicar solo los que ya dominaba. Al final de la semana, identificaba mejor cuándo debía cambiar de estrategia.", "la práctica con dificultad variada desarrolla autorregulación"),
    ("Ciudadania", "Una escuela simuló una audiencia pública: grupos con posiciones distintas debían resumir primero el argumento contrario antes de responderlo.", "comprender fielmente una postura ajena mejora el desacuerdo razonado"),
    ("Ciencia", "Un museo comparó etiquetas con tecnicismos y etiquetas con ejemplos cotidianos. Los visitantes respondieron más preguntas correctas con la segunda versión.", "conectar un concepto con ejemplos favorece su comprensión"),
    ("Salud", "Un programa de actividad física permitió que los participantes eligieran entre caminar, bailar o pedalear. La permanencia fue mayor que en un plan único obligatorio.", "ofrecer opciones puede sostener hábitos saludables"),
    ("Tecnologia", "Un colegio enseñó a crear contraseñas largas y únicas con un gestor. Después de una simulación, disminuyó el uso de claves repetidas.", "herramientas simples pueden facilitar una conducta digital segura"),
    ("Ambiente", "Una cafetería cobró un pequeño monto por vasos descartables y ofreció descuento a quien llevaba termo. El uso de vasos reutilizables se triplicó.", "los incentivos alineados cambian decisiones cotidianas de consumo"),
    ("Educacion", "En un examen de comprensión, un grupo subrayó la evidencia antes de mirar las opciones. Ese grupo eligió menos alternativas extremas.", "volver al texto protege contra respuestas que exageran"),
    ("Ciudadania", "Una plataforma de denuncias permitió adjuntar foto, fecha y ubicación, pero informó que esos datos serían revisados antes de publicar el caso.", "combinar evidencia y revisión protege la utilidad de una denuncia pública"),
    ("Ciencia", "Un reportaje explicó que un resultado aislado no basta para anunciar una cura y comparó varios estudios con resultados distintos.", "la evidencia científica requiere considerar el conjunto de estudios"),
    ("Salud", "Un mercado colocó frutas cortadas junto a la caja y redujo el espacio destinado a dulces. Las compras de fruta aumentaron durante el piloto.", "el entorno de compra influye en elecciones alimentarias"),
    ("Tecnologia", "Una oficina creó una guía para nombrar archivos por fecha, proyecto y versión. Cuando un integrante se ausentó, el equipo encontró los documentos sin depender de él.", "una organización consistente vuelve el trabajo digital más recuperable"),
    ("Ambiente", "Un colegio reparó grifos que goteaban antes de lanzar una campaña de ahorro. El consumo bajó aun cuando las charlas se mantuvieron iguales.", "resolver pérdidas físicas es parte esencial del ahorro de agua"),
    ("Educacion", "Una docente pidió que sus alumnos compararan dos fuentes sobre un mismo hecho y anotaran qué información coincidía y qué información faltaba.", "contrastar fuentes entrena una lectura más crítica"),
    ("Ciudadania", "Una municipalidad difundió un mapa de rutas accesibles y lo corrigió con recorridos de usuarios con movilidad reducida.", "incorporar experiencia directa mejora el diseño de servicios públicos"),
    ("Ciencia", "Una clase observó bacterias en placas selladas y registró solo cambios visibles, sin abrirlas. El protocolo evitó transformar una demostración en un riesgo.", "un procedimiento científico responsable combina observación y seguridad"),
    ("Salud", "Una enfermera explicó que un valor alto de presión en una medición no diagnostica por sí solo; pidió repetir la medición en condiciones comparables.", "una decisión clínica necesita confirmar un dato antes de concluir"),
    ("Tecnologia", "Una red social añadió etiquetas para avisar cuando una imagen había sido modificada digitalmente. En pruebas, los usuarios distinguieron mejor el material alterado.", "señalar el origen de un contenido ayuda a evaluarlo"),
    ("Ambiente", "Una feria reparó electrodomésticos pequeños en lugar de desecharlos. Los objetos recuperados siguieron funcionando y se redujo el volumen de residuos electrónicos.", "reparar extiende el uso de productos y evita residuos"),
    ("Educacion", "Una guía de estudio propuso sesiones de veinte minutos con pausa y una pregunta de autoevaluación. Los estudiantes detectaron antes cuándo solo releían sin comprender.", "la autoevaluación convierte el estudio en una actividad consciente"),
    ("Ciudadania", "Un grupo juvenil verificó las promesas de candidatos contra documentos públicos y publicó una tabla que distinguía propuesta, evidencia y dato no comprobado.", "separar afirmaciones de evidencia mejora la conversación electoral"),
    ("Ciencia", "Un programa de radio corrigió una noticia viral sobre un eclipse al mostrar el cálculo de fechas y consultar a un observatorio.", "mostrar el procedimiento de verificación fortalece una corrección"),
    ("Salud", "Una campaña no prometió que dormir bien resolviera todos los problemas, pero explicó que el descanso regular favorece atención y estado de ánimo.", "una recomendación de salud es más fiable cuando evita promesas absolutas"),
    ("Tecnologia", "Un banco avisó que jamás pediría claves por enlace y enseñó a entrar escribiendo la dirección oficial. Los reportes de suplantación disminuyeron.", "una instrucción concreta puede reducir el riesgo de fraude digital"),
    ("Ambiente", "Un distrito reemplazó parte del césped de alto riego por especies nativas y registró menos consumo de agua sin perder sombra en las veredas.", "adaptar el diseño vegetal al clima reduce costos de mantenimiento"),
    ("Educacion", "Una estudiante confundía opinión y evidencia. Al clasificar cada oración de una columna periodística, comenzó a justificar sus respuestas con citas.", "clasificar funciones de las oraciones mejora la argumentación"),
    ("Ciudadania", "Un centro vecinal publicó sus acuerdos, responsables y fecha de revisión. En la siguiente reunión fue posible preguntar por compromisos precisos.", "asignar responsables y plazos hace verificables los acuerdos"),
    ("Ciencia", "Un equipo descartó su primera hipótesis cuando nuevos datos no coincidieron con la predicción. Luego ajustó el modelo y explicó el cambio.", "cambiar una hipótesis ante evidencia contraria es parte del método científico"),
    ("Salud", "Un folleto de primeros auxilios indicó llamar a emergencias ante dificultad respiratoria y no recomendó remedios caseros para ese caso.", "un mensaje responsable distingue consejos generales de situaciones urgentes"),
    ("Tecnologia", "Una aplicación educativa no premió solo respuestas correctas: mostró qué pista usó cada estudiante y sugirió un ejercicio equivalente cuando fallaba.", "el feedback útil explica el proceso y ofrece una práctica cercana"),
    ("Ambiente", "Una cooperativa pesó los residuos por tipo antes de decidir qué contenedor comprar. Descubrió que el mayor problema era cartón limpio, no plástico mezclado.", "medir antes de intervenir evita soluciones basadas en suposiciones"),
    ("Educacion", "En un debate, la regla fue responder a la mejor versión del argumento rival, no a una frase aislada. Las réplicas se volvieron menos caricaturescas.", "discutir una postura en su mejor forma eleva la calidad del debate"),
    ("Ciudadania", "Una campaña explicó dónde presentar una queja y qué comprobante guardar. Las personas lograron hacer seguimiento sin depender de intermediarios.", "informar los pasos y la evidencia necesaria fortalece el acceso a derechos"),
    ("Ciencia", "Una muestra de agua parecía transparente, pero el análisis de laboratorio detectó bacterias. La apariencia no bastó para evaluar su seguridad.", "un indicador visible puede ser insuficiente para una conclusión científica"),
    ("Salud", "Una escuela permitió botellas de agua en clase y colocó puntos de recarga. Los estudiantes reportaron menos compra de bebidas azucaradas.", "facilitar una opción saludable puede modificar una decisión repetida"),
    ("Tecnologia", "Un equipo adoptó una lista de verificación antes de enviar correos masivos: destinatarios, enlaces, adjuntos y tono. Los mensajes con errores bajaron.", "una revisión breve previene fallos repetitivos en comunicación digital"),
    ("Ambiente", "Una asociación registró aves antes y después de recuperar una ribera con vegetación local. Con el tiempo aparecieron más especies, aunque no todas volvieron.", "la restauración puede mejorar un ecosistema sin devolverlo de inmediato a un estado ideal"),
    ("Educacion", "Una prueba pidió elegir la conclusión que respetaba un texto lleno de matices. Quienes buscaban palabras como 'siempre' y 'nunca' cometieron menos errores.", "atender a los cuantificadores ayuda a detectar distorsiones de lectura"),
    ("Ciudadania", "Un cabildo reservó minutos para que personas jóvenes y adultas mayores hablaran antes de la votación. Surgieron problemas de movilidad que no estaban en la propuesta inicial.", "ampliar quién participa revela necesidades que una sola perspectiva omite"),
]

TARGET = {
    "Tesis o postura": 12, "Argumento central": 11, "Sintesis argumentativa": 11,
    "Inferencia": 16, "Parafrasis": 14, "Reforzamiento": 10,
    "Debilitamiento o refutacion": 10, "Tono e intencion": 9, "Titulo o subtitulo": 9,
    "Continuador": 8, "Situacion analoga": 8, "Destinatario o contexto": 7,
    "Coincidencia o divergencia": 10, "Analisis visual": 15,
}


def _case(skill, index, scenario, correct_id):
    topic, text, claim = scenario
    frames = [
        f"El informe delimita una prueba concreta antes de proponer una conclusión. {text} El equipo mantuvo un registro antes y después, y advierte que una sola experiencia no es una ley universal. Aun así, el cambio es suficiente para ajustar la práctica local y volver a medirla en el siguiente periodo. La propuesta no promete milagros: identifica qué relación merece ser comprobada.",
        f"La discusión empezó con una duda razonable: quizá el cambio fue solo una coincidencia. Para responderla, se comparó el indicador con el punto de partida y se anotaron las condiciones de la prueba. {text} El reporte no borra sus límites; separa lo observado de lo que todavía debe estudiarse. Precisamente por eso, recomienda una mejora revisable en lugar de una regla rígida.",
        f"No fue una campaña abstracta, sino una intervención pequeña frente a un problema cotidiano. Las personas responsables definieron qué observar, realizaron el cambio y registraron las consecuencias. {text} El resultado orienta una decisión concreta, aunque no permite atribuir toda variación a una única causa. Antes de extender la medida, el texto propone repetirla y comparar nuevas evidencias.",
        f"La secuencia del caso tiene tres momentos: reconocer una dificultad, aplicar una medida y revisar el registro resultante. {text} La nota evita ignorar el dato por ser local y también exagerarlo hasta convertirlo en garantía. Su interés es práctico: conservar lo que parece funcionar, detectar condiciones y corregir el camino si nuevos datos contradicen la primera lectura.",
        f"Una nota técnica advierte contra las explicaciones rápidas. El resultado debe leerse junto con las condiciones en que fue recogido y con la comparación disponible. {text} De allí no se desprende una receta para toda situación; se desprende una razón para evaluar una mejora específica. El texto invita a decidir con evidencia y a mantener abierta la revisión posterior.",
        f"Antes de actuar se fijaron un indicador, una comparación y un periodo de observación. Después, los datos se discutieron con quienes participaron en la experiencia. {text} Ese procedimiento no elimina la incertidumbre, pero reduce la dependencia de impresiones aisladas. La conclusión propone aprovechar el hallazgo en el caso descrito y comprobar su estabilidad antes de generalizarlo.",
        f"Al comienzo, varias personas dudaban de que cambiar la rutina justificara el esfuerzo. {text} El contraste verificable cambió la discusión. El aprendizaje no consiste en hallar una solución mágica, sino en someter una decisión a resultados observables. Por eso, el texto sugiere mantener la mejora mientras se controla si se repite bajo condiciones semejantes.",
        f"El boletín explica qué ocurrió, qué se modificó y qué cautela requiere la lectura del resultado. {text} La información se presenta para orientar una acción verificable, no para reemplazar futuros controles. Así, la comunidad puede distinguir una evidencia situada de un eslogan y exigir que la decisión se revise cuando aparezcan nuevos registros.",
    ]
    # Abrimos con el hecho propio de cada caso y usamos el marco solo como desarrollo.
    # Así la sesión no repite una misma muletilla de entrada y el hecho aparece una vez.
    frame = frames[index % len(frames)]
    base = f"{text} {frame.replace(text, '', 1).strip()}"
    kind = "text"
    visual = None
    if skill == "Analisis visual":
        kind = "visual"
        lower_is_better = any(word in claim for word in ("reduce", "disminuye", "baja", "evita", "menos", "caer"))
        before, after = (100, 73) if lower_is_better else (73, 100)
        visual = {"title": f"Indicador de {topic}", "type": "bar-data", "data": [
            {"label": "Antes", "value": before}, {"label": "Después", "value": after}
        ]}
        direction = "menor" if after < before else "mayor"
        base += f" El gráfico propio acompaña el caso: el índice posterior ({after}) es {direction} que el inicial ({before}); la figura compara magnitudes, no demuestra por sí sola la causa."
    if skill == "Coincidencia o divergencia":
        kind = "dialogue"
        base = (f"<b>Elena:</b> {text} Como el cambio es relevante, aplicaría la medida desde ahora en todos los casos semejantes; esperar más datos prolongaría el problema.<br><br>"
                f"<b>Tomás:</b> Valoro el resultado y también creo que la medida merece seguimiento. Sin embargo, no la extendería aún a todos los casos: primero la probaría en otros contextos y fijaría una revisión. Ambos aceptan la evidencia; discrepan sobre si basta hoy para generalizar la decisión.")
    base += " La lectura responsable exige distinguir el dato registrado, la interpretación que permite y la pregunta que todavía permanece abierta para el equipo responsable."

    visual_answer = ("El índice posterior es menor que el inicial; la figura respalda una disminución observada, pero no prueba por sí sola su causa."
                     if "lower_is_better" in locals() and lower_is_better else
                     "El índice posterior es mayor que el inicial; la figura respalda un aumento observado, pero no prueba por sí sola su causa.")
    analogy_answer = [
        "Una brigada prueba una ruta de evacuación, mide el tiempo antes y después, conserva la mejora y la vuelve a evaluar en otro simulacro.",
        "Una biblioteca cambia la ubicación de sus avisos, compara cuántos usuarios los leen y mantiene el cambio mientras repite la medición.",
        "Un hospital ensaya una lista de verificación en una sala, contrasta los errores con el mes anterior y revisa el protocolo antes de extenderlo.",
        "Una escuela modifica el orden de una práctica, compara resultados con su línea base y vuelve a probarla antes de convertirla en regla.",
        "Una cooperativa ajusta el horario de atención, registra las esperas antes y después y conserva el ajuste sujeto a una nueva evaluación.",
        "Un municipio prueba señalización en dos cruces, mide incidentes y decide ampliar la medida solo si el patrón se repite.",
        "Un museo cambia la guía de una sala, compara la comprensión de visitantes y revisa la propuesta con otra muestra.",
        "Un mercado separa una fila rápida, mide tiempos reales y mantiene el piloto mientras controla sus efectos en otras filas.",
    ][index % 8]
    prompts = {
        "Tesis o postura": (f"¿Cuál es la postura principal del texto?", claim),
        "Argumento central": ("¿Cuál es la razón central que respalda la conclusión?", claim),
        "Sintesis argumentativa": ("¿Qué alternativa sintetiza mejor la argumentación?", claim),
        "Inferencia": ("Del texto se puede inferir válidamente que", claim),
        "Parafrasis": (f"¿Cuál paráfrasis conserva el sentido de que {claim}?", PARAPHRASES.get(claim, claim)),
        "Reforzamiento": ("¿Qué hallazgo reforzaría más la conclusión?", f"Un registro independiente confirma que {claim}."),
        "Debilitamiento o refutacion": ("¿Qué dato debilitaría más la conclusión propuesta?", f"En condiciones comparables, no se observó que {claim}."),
        "Tono e intencion": ("La intención predominante del texto es", f"explicar con evidencia por qué {claim}"),
        "Titulo o subtitulo": ("¿Cuál es el título más adecuado?", f"{TOPIC_DISPLAY.get(topic, topic)}: evidencia para entender por qué {claim}"),
        "Continuador": ("¿Cuál es el continuador más coherente?", f"Por ello, conviene aplicar la lección del caso: {claim}."),
        "Situacion analoga": ("¿Qué situación es análoga a la lógica del texto?", analogy_answer),
        "Destinatario o contexto": ("¿Para qué destinatario o contexto sería más apropiado este texto?", f"Una guía breve para personas que necesitan comprender por qué {claim}."),
        "Coincidencia o divergencia": ("¿En qué punto discrepan Elena y Tomás?", "En si la observación basta para generalizar la conclusión a todos los contextos."),
        "Analisis visual": ("Según el gráfico y el texto, ¿qué lectura es más defendible?", visual_answer),
    }
    question, answer = prompts[skill]
    # Cada variante conserva la operación cognitiva. No usamos consignas genéricas:
    # Brenda debe reconocer qué le piden incluso cuando cambia la formulación.
    question_variants = {
        "Tesis o postura": [question, "¿Qué idea defiende principalmente el autor?", "¿Cuál es la conclusión que el texto sostiene?", "¿Qué postura organiza la argumentación del caso?"],
        "Argumento central": [question, "¿Qué razón conecta mejor la evidencia con la conclusión?", "¿Cuál es el fundamento principal de la propuesta?", "¿Qué argumento sostiene de manera directa la decisión descrita?"],
        "Sintesis argumentativa": [question, "¿Qué opción reúne la evidencia, la conclusión y su cautela?", "¿Cuál es la síntesis más fiel del razonamiento completo?", "¿Qué alternativa resume el caso sin omitir su límite?"],
        "Inferencia": [
            question,
            "¿Qué conclusión se desprende del caso sin exceder sus datos?",
            "A partir de la evidencia, ¿qué afirmación es defendible?",
            "¿Qué idea puede deducirse sin convertir el resultado en una regla universal?",
            "¿Cuál consecuencia está implícita en los datos descritos?",
            "¿Qué alternativa se infiere sin ampliar indebidamente el alcance del texto?",
            "Si se respeta la cautela del informe, ¿qué conclusión resulta válida?",
            "¿Qué lectura va más allá de repetir el texto, pero sigue respaldada por él?",
        ],
        "Parafrasis": [question, f"¿Qué opción expresa con otras palabras que {claim}?", f"¿Cuál reformulación mantiene el sentido y el alcance de «{claim}»?", f"Sin añadir ni quitar información, ¿cómo se puede reformular que {claim}?"],
        "Reforzamiento": [question, "¿Qué nueva evidencia haría más sólida la conclusión?", "¿Qué dato adicional respaldaría de forma más directa la propuesta?", "¿Cuál hallazgo aumentaría la probabilidad de que la conclusión sea correcta?"],
        "Debilitamiento o refutacion": [question, "¿Qué evidencia cuestionaría directamente la relación propuesta?", "¿Cuál hallazgo reduciría más la fuerza del argumento?", "¿Qué dato pondría en duda el vínculo entre la medida y el resultado?"],
        "Tono e intencion": [question, "¿Con qué propósito se presenta la evidencia del caso?", "¿Qué intención comunicativa predomina en el texto?", "Por su lenguaje y cierre, ¿qué busca principalmente el autor?"],
        "Titulo o subtitulo": [question, "¿Qué encabezado cubre el tema y la idea principal?", "¿Cuál título representa mejor el alcance del texto?", "¿Qué título evita tanto el detalle aislado como la generalización?"],
        "Continuador": [question, "¿Qué oración prolonga de forma lógica la idea final?", "¿Cuál enunciado podría seguir al texto sin cambiar su dirección?", "¿Qué continuación respeta la relación y la cautela del cierre?"],
        "Situacion analoga": [question, "¿Qué caso distinto reproduce la misma relación entre prueba, resultado y revisión?", "¿Cuál situación aplica un razonamiento equivalente al del texto?", "¿Qué ejemplo conserva la estructura lógica aunque cambie el tema?"],
        "Destinatario o contexto": [question, "¿En qué tipo de guía sería más pertinente este texto?", "¿En qué contexto sería más útil este mensaje?", "¿Dónde encajaría mejor esta orientación basada en evidencia?"],
        "Coincidencia o divergencia": [question, "¿Cuál es el desacuerdo preciso entre ambos interlocutores?", "Aunque valoran la evidencia, ¿en qué decisión se separan Elena y Tomás?", "¿Qué punto distingue la postura de Elena de la de Tomás?"],
        "Analisis visual": [
            question,
            "¿Qué afirmación combina correctamente los valores y el límite del gráfico?",
            "Al comparar ambas barras, ¿qué conclusión está respaldada?",
            "¿Qué lectura describe el cambio sin atribuir una causa no medida?",
            "¿Cuál opción interpreta las magnitudes sin confundir asociación con causalidad?",
            "¿Qué conclusión se sostiene al leer juntas las barras y la advertencia del texto?",
            "¿Cuál es la lectura más precisa de la variación representada?",
            "¿Qué alternativa respeta tanto los valores mostrados como los límites de la figura?",
        ],
    }[skill]
    question = question_variants[index % len(question_variants)]
    wrongs = {
        "Tesis o postura": [f"La relación {claim} es una regla definitiva para toda situación.", "No debe usarse ningún dato local para cambiar una práctica.", "El texto solo describe un problema y no plantea una decisión."],
        "Argumento central": ["Una persona dudó de la medida antes de conocer los registros.", f"El tema pertenece al campo de {topic.lower()}.", "El caso podría cambiar en un futuro aún no observado."],
        "Sintesis argumentativa": ["Toda mejora registrada una vez debe repetirse automáticamente en cualquier lugar.", "El texto solo cuenta una experiencia sin vincular medida y resultado.", "Como existe cautela, el registro no sirve para orientar decisiones."],
        "Inferencia": ["La medida producirá el mismo efecto en todas las comunidades y épocas.", "El resultado demuestra que antes nadie intentó resolver el problema.", "No puede extraerse ninguna conclusión práctica hasta tener certeza absoluta."],
        "Parafrasis": ["La relación observada se cumple siempre aunque cambien las condiciones.", "El resultado carece de valor porque no responde por todos los contextos.", "Una impresión personal reemplaza a los registros."],
        "Reforzamiento": ["Una encuesta revela que la medida es popular, aunque no registra efectos.", "Un caso de otro tema obtuvo un resultado distinto con otra intervención.", "Quien dirigió la medida declara estar convencido de su utilidad."],
        "Debilitamiento o refutacion": ["Más personas dicen preferir la medida después de conocerla.", "El caso fue comentado por un medio especializado.", "La medida cuesta menos que otra alternativa, sin datos sobre el resultado."],
        "Tono e intencion": ["Ridiculizar a quienes dudaron del resultado.", "Celebrar un éxito definitivo y cerrar toda discusión.", "Advertir que ningún dato puede utilizarse para decidir."],
        "Titulo o subtitulo": [f"La solución universal que elimina cualquier problema de {TOPIC_DISPLAY.get(topic, topic).lower()}", "Una anécdota sin datos ni revisión", f"Historia completa de {TOPIC_DISPLAY.get(topic, topic)} desde sus orígenes"],
        "Continuador": ["Por ello, ya no sería necesario registrar resultados ni revisar condiciones.", "En cambio, el tema recuerda que existen problemas en muchos países.", "La medida debe aplicarse a toda población aun sin comparación posterior."],
        "Situacion analoga": ["Una persona compra un producto por un anuncio sin revisar su funcionamiento.", "Un equipo atribuye un cambio a una causa que nunca midió.", "Una institución fija una regla permanente solo porque fue popular una vez."],
        "Destinatario o contexto": ["Una pieza publicitaria que promete resultados garantizados.", "Un relato de ficción que no necesita datos ni decisiones.", "Un lector que busca una historia completa del tema."],
        "Coincidencia o divergencia": ["En si el resultado merece atención: ambos lo valoran.", "En si es útil revisar otros contextos: ambos lo aceptan.", "En si los datos permiten ignorar el problema: ninguno lo sostiene."],
        "Analisis visual": ["El gráfico demuestra que la medida es la única causa posible de toda variación.", "La barra posterior mayor confirma que el indicador aumentó.", "La figura permite conocer todos los detalles del contexto aunque no haya texto."],
    }[skill]
    if skill == "Analisis visual" and not lower_is_better:
        wrongs = ["El gráfico demuestra que la medida es la única causa posible de toda variación.", "La barra posterior menor confirma que el indicador disminuyó.", "La figura permite conocer todos los detalles del contexto aunque no haya texto."]
    # Presentación comparable: ninguna clave se delata por comenzar en minúscula.
    answer = answer[0].upper() + answer[1:]
    wrongs = [value[0].upper() + value[1:] for value in wrongs]
    opts = []
    wrong_iter = iter(wrongs)
    wrong_feedback = {
        "Tesis o postura": [("Vuelve universal una conclusión que el texto mantiene situada y revisable.", "generalización indebida"), ("Niega que la evidencia local pueda orientar una decisión, justo lo contrario del cierre.", "inversión de postura"), ("Reduce el caso a descripción y omite la decisión que el autor sí propone.", "tesis omitida")],
        "Argumento central": [("Recoge una reacción inicial, no la razón que enlaza el registro con la conclusión.", "detalle de contexto"), ("Nombra el campo temático, pero no ofrece una premisa a favor de la propuesta.", "tema por argumento"), ("Menciona una posibilidad futura que no sustenta la decisión presente.", "dato no pertinente")],
        "Sintesis argumentativa": [("Transforma una mejora revisable en una orden automática para cualquier contexto.", "alcance inflado"), ("Borra la relación entre intervención y resultado que estructura el caso.", "relación omitida"), ("Confunde cautela con inutilidad y elimina la conclusión práctica.", "matiz invertido")],
        "Inferencia": [("Extiende el resultado a toda población y momento sin evidencia para hacerlo.", "universalización"), ("Atribuye una historia previa que el estímulo nunca informa.", "dato inventado"), ("Exige certeza absoluta, aunque el texto sí permite una conclusión limitada.", "escepticismo extremo")],
        "Parafrasis": [("Sustituye una relación condicionada por una afirmación que se cumpliría siempre.", "cuantificador añadido"), ("Convierte la cautela en ausencia total de valor, cambio que el original no hace.", "sentido reducido"), ("Reemplaza registros por impresiones, idea ajena al enunciado que se reformula.", "información añadida")],
        "Reforzamiento": [("Mide agrado, no el efecto que sostiene la conclusión.", "popularidad irrelevante"), ("Cambia intervención, tema y resultado; no prueba la relación discutida.", "caso no comparable"), ("La convicción de quien dirige el caso no constituye evidencia independiente.", "opinión por evidencia")],
        "Debilitamiento o refutacion": [("Una preferencia no cuestiona si la medida produjo el resultado atribuido.", "preferencia irrelevante"), ("La difusión del caso no cambia la validez de su evidencia.", "autoridad aparente"), ("Compara costos, pero deja intacta la relación causal que debe refutarse.", "criterio desplazado")],
        "Tono e intencion": [("El texto no se burla: describe datos y explicita cautelas.", "tono inventado"), ("No declara una victoria final; insiste en volver a medir.", "triunfalismo añadido"), ("No rechaza el uso de datos: propone emplearlos con límites.", "intención invertida")],
        "Titulo o subtitulo": [("Promete una solución universal que el texto no demuestra.", "título desbordado"), ("Niega la presencia de datos y revisión que sí organizan el caso.", "título contrario"), ("Amplía el contenido a toda la historia del tema, fuera del alcance del estímulo.", "alcance excesivo")],
        "Continuador": [("Cancela la revisión futura que el cierre considera necesaria.", "continuación contradictoria"), ("Se desvía al tema general y abandona la relación final del caso.", "cambio de foco"), ("Generaliza la medida antes de comprobar su estabilidad.", "salto lógico")],
        "Situacion analoga": [("Decide por persuasión sin prueba ni comparación, la lógica opuesta al caso.", "estructura opuesta"), ("Atribuye causalidad sin medir el cambio, paso que el texto evita.", "causa no medida"), ("Convierte popularidad inicial en regla permanente y elimina la revisión.", "generalización prematura")],
        "Destinatario o contexto": [("El tono no promete resultados: explica cómo evaluar una decisión.", "género incorrecto"), ("No es ficción; presenta evidencia y una acción verificable.", "propósito incompatible"), ("El texto no reconstruye toda la historia del tema, sino que orienta una decisión concreta.", "necesidad distinta")],
        "Coincidencia o divergencia": [("Ambos conceden que el resultado merece atención; allí no discrepan.", "coincidencia por divergencia"), ("Los dos aceptan revisar otros contextos, aunque asignan distinto ritmo a la acción.", "acuerdo parcial"), ("Ninguno propone ignorar el problema, de modo que esa oposición no existe.", "desacuerdo inventado")],
        "Analisis visual": [("Las barras comparan magnitudes; no aíslan una causa única.", "causalidad no demostrada"), ("Invierte la dirección visible entre el valor inicial y el posterior.", "lectura numérica invertida"), ("El gráfico no contiene todo el contexto ni autoriza prescindir del texto.", "alcance visual inflado")],
    }[skill]
    wrong_number = 0
    for n in range(1, 5):
        oid = f"o{n}"
        if oid == correct_id:
            opts.append(dict(id=oid, text=answer,
                explanation=f"Correcta: conserva el registro concreto —{text}— y mantiene su alcance limitado; por eso responde a {SKILL_DISPLAY.get(skill, skill).lower()}.", trap="respuesta correcta"))
        else:
            wrong = next(wrong_iter)
            why, trap_name = wrong_feedback[wrong_number]
            wrong_number += 1
            opts.append(dict(id=oid, text=wrong,
                explanation=f"Incorrecta: {why} Frente al caso, no conserva que {claim}.", trap=trap_name))
    return dict(
        id=f"tl-{index:03d}", passage_id=f"original-{index:03d}", skill=skill,
        group=GROUPS[skill], topic=topic, stars={
            "Titulo o subtitulo": 2, "Destinatario o contexto": 2, "Tono e intencion": 2,
            "Tesis o postura": 3, "Argumento central": 3, "Inferencia": 3, "Parafrasis": 3, "Continuador": 3,
            "Sintesis argumentativa": 4, "Reforzamiento": 4, "Debilitamiento o refutacion": 4,
            "Situacion analoga": 4, "Coincidencia o divergencia": 5, "Analisis visual": 3,
        }[skill],
        target_seconds=STAR_SECONDS[{ "Titulo o subtitulo": 2, "Destinatario o contexto": 2, "Tono e intencion": 2, "Tesis o postura": 3, "Argumento central": 3, "Inferencia": 3, "Parafrasis": 3, "Continuador": 3, "Sintesis argumentativa": 4, "Reforzamiento": 4, "Debilitamiento o refutacion": 4, "Situacion analoga": 4, "Coincidencia o divergencia": 5, "Analisis visual": 3 }[skill]], stimulus_kind=kind, text=base,
        visual=visual, question=question, options=opts, correct_option_id=correct_id,
        evidence=f"Evidencia localizada: «{text}». Además, el estímulo pide revisar el resultado antes de generalizarlo.",
        trap="La trampa toma un término del caso y lo transforma en certeza total, causa única o detalle irrelevante.",
        rule="Conserva dato, alcance y condición: si una alternativa borra uno de los tres, descártala.",
        method=METHODS[skill],
        mirror_tags=[skill.lower(), topic.lower(), "evidencia"], review_status="structurally-reviewed",
    )


current = Counter(item["skill"] for item in E)
new_skills = []
for skill, total in TARGET.items():
    new_skills.extend([skill] * (total - current[skill]))

option_count = Counter(x["correct_option_id"] for x in E)
for offset, skill in enumerate(new_skills):
    # La opción menos usada mantiene la clave equilibrada en todo el módulo.
    correct = min((f"o{i}" for i in range(1, 5)), key=lambda oid: (option_count[oid], oid))
    number = 21 + offset
    E.append(_case(skill, number, SCENARIOS[offset % len(SCENARIOS)], correct))
    option_count[correct] += 1


assert len(E) == 150
assert Counter(x["skill"] for x in E) == TARGET
assert len({x["id"] for x in E}) == 150
assert len({x["passage_id"] for x in E}) >= 60
assert max(Counter(x["passage_id"] for x in E).values()) <= 3
