# -*- coding: utf-8 -*-
"""TrainerLectura PUCP — 20 ejercicios originales tipo Evaluación del Talento.
Campos: n, tipo, grupo, nivel (fácil 45 s / medio 75 s / difícil 120 s), texto,
preg, opts (A-D), ans (0-3), expl (una por alternativa), trampa, regla."""

E = [

# ── 1 · TESIS/POSTURA · fácil ────────────────────────────────────
dict(n=1, tipo="Tesis / postura", grupo="Tesis y argumentos", nivel="fácil",
texto="Cada vez que se propone una nueva ciclovía en Lima, los críticos repiten que la ciudad "
"«no es Ámsterdam». Tienen razón en algo: no lo es. Pero el argumento confunde el punto de "
"partida con el destino. Ámsterdam tampoco era Ámsterdam en 1970: sus calles estaban tomadas "
"por los autos y los accidentes mataban a cientos de niños cada año, hasta que una decisión "
"política sostenida cambió el rumbo. Lima no necesita parecerse a Europa para justificar sus "
"ciclovías; necesita reducir un tráfico que les cuesta horas de vida diaria a millones de "
"personas. Por eso, sostengo que la red de ciclovías debe ampliarse de manera continua y "
"planificada, aunque al inicio parezca subutilizada.",
preg="¿Cuál es la postura del autor?",
opts=["Lima debe copiar el modelo de Ámsterdam para resolver su caos vehicular.",
      "El tráfico de Lima les cuesta horas de vida diaria a millones de personas.",
      "La red de ciclovías limeña debe seguir ampliándose de forma sostenida y planificada.",
      "Las ciclovías de Lima son inútiles porque permanecen subutilizadas."],
ans=2,
expl=["El autor dice explícitamente que Lima «no necesita parecerse a Europa»: usa Ámsterdam como prueba de que las ciudades cambian, no como modelo a copiar.",
      "Es verdadera según el texto, pero es un dato que sirve de apoyo: responde «qué pasa», no «qué defiende el autor».",
      "Correcta: es lo que el autor anuncia con el verbo de opinión «sostengo que…», la marca más confiable de una tesis.",
      "Es lo contrario de lo que defiende: el autor admite la subutilización inicial («aunque…») y aun así pide ampliar la red."],
trampa="Argumento disfrazado de tesis (B) y distorsión del referente (A): te hacen elegir un dato cierto o una idea que el autor mencionó solo para negarla.",
regla="La tesis responde «¿qué defiende el autor?», nunca «¿qué dato menciona?». Busca los verbos de postura: sostengo, propongo, debe, es necesario."),

# ── 2 · INFERENCIA · fácil ───────────────────────────────────────
dict(n=2, tipo="Inferencia / se colige", grupo="Inferencia y paráfrasis", nivel="fácil",
texto="El Perú es el primer exportador mundial de harina de pescado, elaborada casi íntegramente "
"a partir de la anchoveta. Sin embargo, el consumo humano directo de esta especie sigue siendo "
"marginal: menos del 2 % de la captura termina en un plato. Los nutricionistas insisten en que "
"se trata de uno de los pescados más ricos en omega 3 y de los más baratos del mercado. Las "
"campañas estatales para promover su consumo han tenido resultados modestos: la anchoveta sigue "
"asociada, en el imaginario popular, a alimento para animales, y los restaurantes que la ofrecen "
"son escasos fuera del litoral.",
preg="Del texto se colige que",
opts=["el principal destino de la anchoveta peruana no es la alimentación humana.",
      "la anchoveta es el pescado más nutritivo del mundo.",
      "el Estado ha renunciado a promover el consumo de anchoveta.",
      "los peruanos rechazan la anchoveta por su precio elevado."],
ans=0,
expl=["Correcta: si menos del 2 % de la captura se come y casi toda se vuelve harina de exportación, se sigue necesariamente que su destino principal no es alimentar personas.",
      "Extremo: el texto dice «uno de los más ricos en omega 3», no «el más nutritivo del mundo». El superlativo delata la trampa.",
      "Contradice el texto: hay «campañas estatales», aunque con resultados modestos. Renunciar ≠ tener poco éxito.",
      "Invierte un dato: la anchoveta es de los pescados «más baratos»; el rechazo viene del imaginario (comida para animales), no del precio."],
trampa="Superlativo no dicho (B), negación de lo afirmado (C) e inversión de un dato (D): tres formas clásicas de romper una inferencia.",
regla="Una inferencia válida se deduce de TODO lo dicho sin añadir superlativos ni invertir datos. Si ves «el más», «todos», «nunca», verifica dos veces."),

# ── 3 · TONO · fácil ─────────────────────────────────────────────
dict(n=3, tipo="Tono", grupo="Tono y forma", nivel="fácil",
texto="Después de tres postergaciones, la municipalidad anunció que la obra del intercambio vial "
"se entregará «a más tardar» en diciembre. Los vecinos, que ya han visto pasar dos diciembres "
"con la zanja abierta frente a sus casas, recibieron la noticia con pancartas que decían: "
"«¿Este diciembre o el del Tricentenario 2121?». «Estamos ansiosos por ver qué excusa estrenarán "
"esta vez», declaró el presidente de la junta vecinal, mientras mostraba el cronograma "
"incumplido como quien exhibe una pieza de museo. La municipalidad, por su parte, aseguró que "
"esta vez «los plazos son definitivos», una frase que los vecinos escuchan, palabra por palabra, "
"desde hace tres años.",
preg="El tono que predomina en las declaraciones de los vecinos es",
opts=["conciliador.", "indiferente.", "iracundo.", "irónico."],
ans=3,
expl=["No hay búsqueda de acuerdo ni concesiones: hay burla del incumplimiento.",
      "Todo lo contrario: los vecinos están muy involucrados; salieron con pancartas.",
      "Hay molestia de fondo, pero el registro no es de furia ni insulto: es humor punzante («Bicentenario 2121», «ansiosos por ver qué excusa estrenarán»). La ira grita; la ironía sonríe con filo.",
      "Correcta: dicen lo contrario de lo que sienten («estamos ansiosos») y exageran con humor («2121») para evidenciar el incumplimiento. Eso es ironía."],
trampa="Confusión entre emociones vecinas: molestia expresada con humor (ironía) vs. molestia expresada con violencia verbal (ira). La opción C pesca a quien lee rápido.",
regla="Para el tono, fíjate en CÓMO se dice, no en QUÉ se siente: burla + exageración + decir lo contrario = ironía, aunque haya enojo de fondo."),

# ── 4 · PARÁFRASIS · fácil ───────────────────────────────────────
dict(n=4, tipo="Paráfrasis", grupo="Inferencia y paráfrasis", nivel="fácil",
texto="Durante décadas se pensó que el cerebro «se apagaba» al dormir. La neurociencia actual "
"sostiene lo contrario: mientras dormimos, el cerebro reorganiza lo aprendido durante el día, "
"descarta la información irrelevante y consolida los recuerdos importantes. Como resumió una "
"investigadora: «Dormir no es dejar de aprender, sino terminar de aprender». Por eso, los "
"especialistas recomiendan a los estudiantes dormir bien la noche previa a un examen, en lugar "
"de sacrificar horas de sueño para repasar hasta la madrugada: lo estudiado necesita esa noche "
"de sueño para fijarse en la memoria de largo plazo.",
preg="¿Cuál es la paráfrasis correcta de «Dormir no es dejar de aprender, sino terminar de aprender»?",
opts=["El sueño interrumpe el aprendizaje, pero este se retoma al despertar.",
      "El aprendizaje culmina durante el sueño, pues en ese momento se consolida lo estudiado.",
      "Quien duerme más horas siempre aprende más que quien estudia más horas.",
      "Aprender exige renunciar a dormir cuando el tiempo disponible es escaso."],
ans=1,
expl=["Invierte el sentido: la frase niega justamente que el sueño interrumpa el aprendizaje.",
      "Correcta: conserva las dos ideas de la frase (no hay pausa del aprendizaje + el sueño lo completa) con otras palabras, apoyándose en la idea de consolidación que el propio texto aporta.",
      "Añade una comparación cuantitativa («siempre», «más que») que la frase no contiene.",
      "Contradice la recomendación del texto: es la conducta que los especialistas piden evitar."],
trampa="Paráfrasis invertida (A) y paráfrasis inflada (C): o te cambian el sentido o te regalan una comparación que nunca se dijo.",
regla="Paráfrasis = mismo contenido, otras palabras: sin invertir, sin añadir, sin recortar. Verifica idea por idea contra la frase original."),

# ── 5 · ARGUMENTO CENTRAL · medio ────────────────────────────────
dict(n=5, tipo="Argumento central", grupo="Tesis y argumentos", nivel="medio",
texto="El impuesto a las bebidas azucaradas suele presentarse como una medida recaudatoria, pero "
"su verdadera justificación es sanitaria. En el Perú, la mayoría de los adultos presenta exceso "
"de peso, y la diabetes tipo 2 se ha duplicado en una década; el sistema de salud gasta cada año "
"miles de millones en tratar enfermedades asociadas al consumo excesivo de azúcar. La "
"experiencia internacional muestra, además, que cuando el precio sube, el consumo baja: en "
"México, la compra de gaseosas cayó más de 7 % en los dos primeros años del impuesto. Un Estado "
"que subsidia el tratamiento de la diabetes no puede, al mismo tiempo, abaratar su causa. Por "
"ello, mantener y reforzar este impuesto es una política pública coherente.",
preg="¿Cuál es el argumento central con el que el autor sostiene su postura?",
opts=["La diabetes tipo 2 se ha duplicado en el Perú durante la última década.",
      "El consumo excesivo de azúcar daña la salud pública y el impuesto ha demostrado reducirlo.",
      "El impuesto permite recaudar miles de millones para financiar el sistema de salud.",
      "México es un ejemplo de política tributaria exitosa que el Perú debería imitar."],
ans=1,
expl=["Es un dato puntual que apoya el argumento; por sí solo no conecta con la conclusión (mantener el impuesto).",
      "Correcta: es la razón-paraguas que agrupa todos los datos (daño sanitario + eficacia demostrada) y desemboca en la conclusión de mantener el impuesto.",
      "Distorsión: el autor abre negando que lo recaudatorio sea la justificación («su verdadera justificación es sanitaria»).",
      "México aparece solo como evidencia de que el precio modifica el consumo; el texto nunca propone «imitar» una política tributaria."],
trampa="Dato satélite vestido de argumento (A y D) y tesis contraria insinuada (C): la primera línea del texto niega justamente lo que C afirma.",
regla="El argumento central es la razón que ABARCA a las demás: pregúntate «¿este enunciado explica por qué la tesis es cierta, o solo aporta un ejemplo?»."),

# ── 6 · TÍTULO · fácil ───────────────────────────────────────────
dict(n=6, tipo="Subtítulo / título", grupo="Tono y forma", nivel="fácil",
texto="La ciudad sagrada de Caral, en el valle de Supe, floreció hace unos cinco mil años, en "
"simultáneo con las civilizaciones de Egipto y Mesopotamia. A diferencia de estas, no se han "
"hallado en Caral murallas, armas ni evidencias de guerra. Su poder parece haberse sostenido en "
"el intercambio: algodón del valle por pescado del litoral, y productos que llegaban desde la "
"sierra y la selva. Los arqueólogos han encontrado flautas hechas con huesos de cóndor y de "
"pelícano, plazas circulares para ceremonias y pirámides orientadas según los astros. Todo "
"sugiere una sociedad organizada alrededor del comercio y la religión, no de la fuerza.",
preg="¿Cuál es el mejor título para el texto?",
opts=["Caral: una civilización sustentada en el intercambio y la religión",
      "Caral: la civilización más antigua y pacífica del planeta",
      "Las flautas ceremoniales halladas en la ciudad sagrada de Caral",
      "Egipto, Mesopotamia y Caral: historia comparada de tres civilizaciones"],
ans=0,
expl=["Correcta: recoge el tema (Caral) y el rasgo dominante que cierra el texto (sociedad organizada en torno al comercio y la religión).",
      "Extremo: el texto dice que fue contemporánea de Egipto y Mesopotamia, no «la más antigua del planeta»; y «pacífica» es solo una parte.",
      "Parcial: las flautas son un detalle arqueológico entre varios, no el eje del texto.",
      "Desborde: la comparación con Egipto y Mesopotamia ocupa una línea; el texto no desarrolla una «historia comparada»."],
trampa="Título-lupa (C: agranda un detalle) y título-globo (D: promete más de lo que el texto contiene). B añade un superlativo que nadie dijo.",
regla="Título correcto = tema + rasgo dominante, ni más ni menos. Descarta lo que cubra solo un párrafo (parcial) o prometa contenido ausente (desborde)."),

# ── 7 · DEBILITAMIENTO · medio ───────────────────────────────────
dict(n=7, tipo="Debilitamiento / refutación", grupo="Refuerzo y refutación", nivel="medio",
texto="Varias empresas han ordenado el retorno total a las oficinas con un argumento: la "
"productividad cae cuando la gente trabaja desde casa. Su evidencia favorita es que, durante la "
"pandemia, los proyectos se retrasaron. El razonamiento, sin embargo, es apresurado. Aquellos "
"retrasos ocurrieron en medio de colegios cerrados, contagios masivos e incertidumbre económica "
"global; atribuirlos al trabajo remoto es confundir el contexto con la causa. Estudios "
"posteriores, realizados ya sin emergencia sanitaria, encuentran que los equipos híbridos rinden "
"igual o más que los presenciales, con menor rotación de personal. Antes de firmar el "
"certificado de defunción del trabajo remoto, conviene revisar mejor la autopsia.",
preg="¿Cuál de los siguientes hechos, de ser cierto, debilitaría MÁS la posición del autor?",
opts=["Una encuesta regional muestra que la mayoría de los trabajadores prefiere mantener el esquema híbrido.",
      "Varias empresas que ordenaron el retorno total a las oficinas registraron renuncias masivas.",
      "El autor del texto trabaja desde su casa hace cinco años, por lo que defiende su propia comodidad.",
      "Un metaanálisis de cuarenta estudios posteriores a la pandemia concluye que el trabajo remoto y los esquemas híbridos reducen de forma sostenida la productividad y la innovación."],
ans=3,
expl=["Irrelevante: las preferencias de los trabajadores no prueban nada sobre la productividad, que es el punto en disputa.",
      "Refuerza al autor en lugar de debilitarlo: sugiere que el retorno forzado tiene costos.",
      "Ad hominem: ataca al autor, no a su argumento. La situación personal de quien escribe no refuta sus datos.",
      "Correcta: destruye la evidencia central del autor (los «estudios posteriores sin emergencia») con evidencia del mismo tipo pero de mayor peso (metaanálisis de 40 estudios)."],
trampa="El señuelo ad hominem (C) y la opción-boomerang (B) que en realidad apoya al autor. Debilitar exige atacar la premisa, no a la persona.",
regla="Para debilitar: identifica la premisa que sostiene la conclusión y búscale el contraejemplo más directo y del mismo nivel de evidencia. Persona ≠ argumento."),

# ── 8 · COINCIDENCIA EN DIÁLOGOS · medio ─────────────────────────
dict(n=8, tipo="Coincidencia / divergencia", grupo="Aplicación", nivel="medio",
texto="<b>Lucía:</b> Prohibir los chatbots en el colegio es taparse los ojos. Los estudiantes los "
"usarán de todos modos y lo harán a escondidas, sin criterio. La escuela debería enseñar a "
"usarlos: a verificar sus respuestas, a citar, a detectar sus errores. Esa es hoy una "
"competencia tan básica como saber buscar en una biblioteca.<br><br>"
"<b>Marco:</b> Una herramienta que redacta por ti no es una biblioteca: es un atajo que atrofia. "
"Si un escolar delega la escritura antes de haberla dominado, nunca desarrollará pensamiento "
"propio. Coincido en que la prohibición total es inaplicable y en que los estudiantes los usarán "
"igual; por eso mismo, el uso debería postergarse hasta que dominen la redacción básica, y "
"siempre con acompañamiento docente.",
preg="¿En qué idea coinciden Lucía y Marco?",
opts=["En que los chatbots atrofian la escritura de los escolares.",
      "En que prohibir totalmente los chatbots resulta inviable en la práctica.",
      "En que los chatbots deben integrarse cuanto antes a las clases.",
      "En que el uso de chatbots debe postergarse hasta dominar la redacción."],
ans=1,
expl=["Solo Marco sostiene la atrofia; Lucía los compara con una biblioteca, herramienta que valora.",
      "Correcta: Lucía lo dice con una metáfora («taparse los ojos… los usarán de todos modos») y Marco lo concede literalmente («la prohibición total es inaplicable»).",
      "Solo Lucía: Marco pide postergar el uso, no adelantarlo.",
      "Solo Marco: es justamente el punto donde se separa de Lucía."],
trampa="Atribución cruzada: cada distractor toma la idea de UNO de los interlocutores y la presenta como si fuera de ambos.",
regla="En diálogos, subraya lo que cada uno CONCEDE al otro («coincido en…», «es verdad que…»): la coincidencia casi siempre vive en esas concesiones."),

# ── 9 · CONTINUADOR · fácil ──────────────────────────────────────
dict(n=9, tipo="Continuador", grupo="Tono y forma", nivel="fácil",
texto="El Perú concentra la mayor parte de los glaciares tropicales del mundo, y los está "
"perdiendo a una velocidad sin precedentes: en medio siglo se ha derretido más de la mitad de su "
"superficie. Ese hielo alimenta los ríos que abastecen de agua a ciudades enteras de la costa "
"durante la estación seca. Los científicos advierten que, superado cierto punto, la pérdida será "
"irreversible aun si las emisiones globales se redujeran mañana mismo. La pregunta, por lo "
"tanto, ya no es solamente cómo frenar el deshielo, sino cómo prepararse para un futuro con "
"menos agua disponible.",
preg="¿Cuál sería el mejor continuador del texto?",
opts=["Los glaciares de los Alpes europeos también retroceden de manera sostenida desde el siglo XIX.",
      "Sin embargo, el deshielo es un proceso natural que no debería causar mayor alarma.",
      "Por ello, urge que las ciudades costeras planifiquen desde ahora reservorios, siembra de agua y un uso más eficiente del recurso.",
      "El agua cubre alrededor del setenta por ciento de la superficie del planeta."],
ans=2,
expl=["Desvío geográfico: cambia el foco del problema peruano a Europa sin continuar la idea final.",
      "Contradice la advertencia científica que el texto acaba de presentar como válida.",
      "Correcta: prolonga exactamente la última idea (prepararse para tener menos agua) con acciones concretas y conector consecutivo.",
      "Dato irrelevante: no dialoga con la escasez de agua dulce estacional que plantea el texto."],
trampa="El distractor-contradicción (B) y el distractor-tema-primo (A): habla de lo mismo en general, pero no continúa la idea con la que el texto CIERRA.",
regla="El continuador se engancha a la ÚLTIMA idea del texto, no al tema general. Relee la frase final y pregunta: ¿qué oración la sigue naturalmente?"),

# ── 10 · DESTINATARIO / DÓNDE APARECERÍA · fácil ─────────────────
dict(n=10, tipo="Destinatario / dónde aparecería", grupo="Aplicación", nivel="fácil",
texto="Antes de llevar una mascota a casa, pregúntese: ¿tendrá tiempo para pasearla a diario "
"durante los próximos doce años? ¿Su presupuesto cubre vacunas, alimento y emergencias "
"veterinarias? ¿Su vivienda tiene espacio suficiente? Si alguna respuesta es «no», considere "
"esperar u ofrecer un hogar temporal. Cada año, miles de perros y gatos son abandonados en las "
"calles del país por decisiones impulsivas, especialmente después de las campañas navideñas, "
"cuando los cachorros se regalan como si fueran juguetes. Un animal de compañía no es un "
"obsequio de temporada: es un compromiso de largo plazo con un ser que dependerá de usted "
"toda su vida.",
preg="Sería más probable encontrar este texto en",
opts=["el panel informativo de una veterinaria o de un refugio de animales.",
      "un manual de zootecnia para estudiantes de agronomía.",
      "una revista científica especializada en etología canina.",
      "el reglamento interno de un condominio que prohíbe mascotas."],
ans=0,
expl=["Correcta: el texto busca persuadir a potenciales dueños comunes (usa «usted», preguntas directas, consejos), y ese público circula por veterinarias y refugios.",
      "El registro no es técnico ni académico: no hay terminología de producción animal.",
      "No presenta metodología ni hallazgos: es divulgación persuasiva, no ciencia.",
      "El propósito del texto es fomentar la tenencia responsable, no prohibir mascotas: el lugar contradiría el mensaje."],
trampa="Lugares «serios» que suenan prestigiosos (B, C) pero no calzan con el registro coloquial-persuasivo, y un lugar que contradice el propósito (D).",
regla="Primero define propósito + público por el registro (¿tutea?, ¿tecnicismos?, ¿persuade o informa?); el lugar correcto conecta ambos sin contradecirlos."),

# ── 11 · SÍNTESIS ARGUMENTATIVA · medio ──────────────────────────
dict(n=11, tipo="Síntesis argumentativa", grupo="Tesis y argumentos", nivel="medio",
texto="Los quioscos escolares venden lo que los estudiantes piden: gaseosas, frituras y "
"golosinas. Los defensores del statu quo alegan libertad de elección. Pero hablar de «elección» "
"en menores expuestos a publicidad diseñada por adultos es, cuando menos, ingenuo: la evidencia "
"muestra que los niños eligen por color, sabor y personajes, no por información nutricional. Los "
"colegios que reemplazaron sus quioscos por expendios saludables reportan, además, mejoras en la "
"atención en clase. La escuela ya regula qué libros se leen y qué se enseña en el aula; no hay "
"razón para que la comida vendida dentro de sus muros sea la excepción. Los quioscos escolares "
"deben ofrecer únicamente alimentos saludables.",
preg="¿Cuál de las siguientes alternativas sintetiza mejor la argumentación del autor?",
opts=["Los quioscos escolares venden frituras y golosinas porque eso es lo que los estudiantes piden a diario.",
      "La ley de etiquetado fracasó, por lo que los colegios deben asumir directamente la regulación de sus quioscos.",
      "Los estudiantes deben aprender a elegir alimentos saludables mediante campañas de información nutricional.",
      "Dado que los menores no eligen racionalmente y la comida saludable mejora su atención, la escuela debe regular también lo que venden sus quioscos."],
ans=3,
expl=["Repite el dato inicial del texto sin la tesis ni las razones: describe el problema, no la argumentación.",
      "Habla de un «fracaso» de la ley que el texto jamás menciona: añade información externa.",
      "Contradice al autor, que descree de la «elección informada» en niños: su solución es regular la oferta, no informar mejor.",
      "Correcta: comprime tesis (regular los quioscos) + las dos razones (los niños no eligen racionalmente; la comida saludable mejora la atención) sin añadir nada."],
trampa="Síntesis-foto (A: solo el dato inicial), síntesis-inventada (B) y síntesis-traicionera (C: propone lo que el autor rechaza).",
regla="Una síntesis argumentativa = tesis + razones principales, comprimidas y fieles. Verifica que cada pieza de la alternativa exista en el texto."),

# ── 12 · ANÁLISIS DE IMAGEN · medio ──────────────────────────────
dict(n=12, tipo="Análisis de imagen", grupo="Aplicación", nivel="medio",
texto="<i>Descripción de la imagen:</i> Una infografía muestra dos siluetas humanas idénticas, "
"una junto a la otra. La de la izquierda, rotulada «1990», aparece rodeada de nueve íconos: una "
"bicicleta, una olla, un periódico, un televisor, una radio, un teléfono fijo, una cámara, un "
"mapa y un despertador. La de la derecha, rotulada «2025», tiene un solo ícono: un teléfono "
"celular del que salen nueve flechas delgadas hacia versiones en miniatura de los mismos nueve "
"objetos. El celular está dibujado con un leve resplandor, como si brillara en la oscuridad. Al "
"pie de la imagen se lee: «Todo en uno: ¿y ahora quién nos desconecta?».",
preg="¿Cuál es la intención principal del autor de la imagen?",
opts=["Mostrar que el celular concentró las funciones de múltiples objetos y sugerir una dependencia creciente.",
      "Celebrar el avance tecnológico que simplificó la vida cotidiana de las personas.",
      "Comparar los precios de los objetos de 1990 con los precios de sus versiones digitales.",
      "Promocionar las ventajas de un nuevo modelo de teléfono celular."],
ans=0,
expl=["Correcta: la estructura 9-objetos → 1-objeto muestra la concentración, y los detalles connotativos (el resplandor «en la oscuridad» y la pregunta «¿quién nos desconecta?») sugieren dependencia.",
      "Ignora la carga crítica del pie de imagen: una celebración no preguntaría quién nos desconecta.",
      "No hay un solo precio en la descripción: compara funciones, no costos.",
      "No hay marca, modelo ni eslogan de venta: no es una pieza publicitaria."],
trampa="Leer solo lo denotado (B se queda con el «todo en uno» y omite la pregunta final, que invierte el sentido).",
regla="En imágenes, la intención se esconde en lo connotativo: pies de foto, resaltados, tamaños y preguntas retóricas pesan más que el dibujo literal."),

# ── 13 · REFORZAMIENTO · medio ───────────────────────────────────
dict(n=13, tipo="Reforzamiento", grupo="Refuerzo y refutación", nivel="medio",
texto="Quienes proponen recortar el presupuesto de las bibliotecas públicas argumentan que «todo "
"está en internet». Se equivocan de época y de país. En el Perú, uno de cada tres hogares carece "
"de conexión fija, y en las zonas rurales la mayoría depende de datos móviles caros e "
"inestables. La biblioteca pública es, para miles de escolares, el único lugar con internet "
"gratuito, mesas para estudiar y un adulto que orienta la búsqueda de información. Cerrarlas en "
"nombre de la digitalización equivale a cerrar la puerta por la que precisamente se accede a lo "
"digital. Defender las bibliotecas, hoy, es defender el internet de los que no lo tienen.",
preg="¿Cuál de los siguientes datos, de ser cierto, reforzaría MÁS el argumento del autor?",
opts=["Las bibliotecas públicas de Noruega prestan también instrumentos musicales y herramientas de carpintería.",
      "La mayoría de los limeños encuestados afirma guardar buenos recuerdos de las bibliotecas de su infancia.",
      "Un estudio nacional halla que los escolares que asisten a bibliotecas públicas acceden a internet con más frecuencia y mejor criterio que quienes no asisten.",
      "El precio promedio de los datos móviles en el Perú bajó quince por ciento durante el último año."],
ans=2,
expl=["Anécdota de otro país sobre servicios que no tocan el punto del autor (acceso digital de escolares peruanos).",
      "Dato sentimental: los recuerdos no prueban que las bibliotecas den acceso a internet a quienes no lo tienen.",
      "Correcta: conecta directamente la premisa (brecha digital) con la conclusión (las bibliotecas son la puerta de acceso), con evidencia nacional y del público relevante.",
      "Debilita en lugar de reforzar: si los datos móviles se abaratan, la brecha que justifica a las bibliotecas se reduce."],
trampa="El dato simpático pero periférico (A, B) y el dato que en realidad juega para el equipo contrario (D).",
regla="Refuerza la opción que une premisa y conclusión del MISMO argumento, en el mismo territorio (país, público). Lo emotivo y lo exótico casi nunca refuerzan."),

# ── 14 · SITUACIÓN ANÁLOGA · medio ───────────────────────────────
dict(n=14, tipo="Situación análoga", grupo="Aplicación", nivel="medio",
texto="El colapso de un puente casi nunca comienza el día del derrumbe. Empieza años antes, con "
"un perno oxidado que nadie cambió, una fisura registrada en un informe que nadie leyó, un "
"presupuesto de mantenimiento recortado porque «el puente sigue en pie». La infraestructura "
"falla en silencio mucho antes de fallar con estruendo. Por eso, los ingenieros insisten en que "
"cada sol invertido en mantenimiento preventivo ahorra hasta diez en reconstrucción, sin contar "
"las vidas. Pero el mantenimiento no corta cintas ni gana elecciones: su éxito es invisible, "
"porque consiste, exactamente, en que no pase nada.",
preg="¿Cuál de las siguientes situaciones es análoga al razonamiento del texto?",
opts=["Un conductor que compra un auto nuevo cada vez que el suyo se malogra en plena carretera.",
      "Una persona que acude a sus chequeos médicos anuales aunque se siente sana, para detectar a tiempo cualquier enfermedad silenciosa.",
      "Un estudiante que repasa intensamente la noche previa al examen para asegurar una buena nota.",
      "Una empresa que celebra con gran despliegue la inauguración de su nueva sede corporativa."],
ans=1,
expl=["Replica el problema, no la solución: reemplazar tras la falla es lo contrario de prevenir.",
      "Correcta: misma estructura — invertir poco y temprano (chequeo) contra un daño silencioso (enfermedad sin síntomas) para evitar un costo mayor y tardío; y su éxito también es «que no pase nada».",
      "Actúa a última hora contra un riesgo inminente: es lo opuesto a la prevención temprana y sostenida.",
      "Es la «cinta» que el texto critica: celebración visible sin relación con el cuidado invisible."],
trampa="Analogías de tema y no de estructura: C y D comparten superficie (esfuerzo, obras) pero invierten la lógica del texto.",
regla="Para la analogía, primero abstrae la ESTRUCTURA (poco + temprano + invisible evita mucho + tarde + catastrófico) y busca quién la repite, sin importar el tema."),

# ── 15 · TESIS/POSTURA · medio ───────────────────────────────────
dict(n=15, tipo="Tesis / postura", grupo="Tesis y argumentos", nivel="medio",
texto="Cada primer domingo del mes, los museos estatales del Perú abren gratis. Ese día, las "
"salas se llenan de familias que jamás habían cruzado sus puertas. Algunos administradores se "
"quejan: el visitante «gratuito» no compra en la tienda, congestiona las salas y eleva los "
"costos de limpieza y seguridad. Todo eso es verdad y, sin embargo, la gratuidad mensual es la "
"mejor inversión cultural del país. Un museo vacío es un depósito caro; su valor no está en las "
"piezas que guarda, sino en las personas que las miran. Si el costo de la gratuidad es el precio "
"de formar nuevos públicos, es un precio bajo. Lo que debería preocuparnos no es que entren "
"gratis, sino que no vuelvan.",
preg="¿Cuál es la postura del autor?",
opts=["Los museos estatales deberían ser gratuitos absolutamente todos los días del año.",
      "Los visitantes gratuitos elevan los costos de limpieza y de seguridad de los museos.",
      "La gratuidad mensual de los museos es una inversión cultural valiosa que debe mantenerse.",
      "El valor de un museo reside en las piezas que custodia y en su correcta conservación."],
ans=2,
expl=["Extremo: el autor defiende la gratuidad del primer domingo del mes; nunca pide gratuidad total.",
      "Es la queja de los administradores, que el autor concede («todo eso es verdad») justo antes de rebatirla con su «sin embargo».",
      "Correcta: es la idea que el autor afirma tras la concesión: «la gratuidad mensual es la mejor inversión cultural del país».",
      "Invierte una frase del texto: el autor dice que el valor NO está en las piezas, sino en quienes las miran."],
trampa="La concesión disfrazada de postura (B): el autor la menciona solo para admitirla y rebatirla. Y el clásico extremo (A) que estira la tesis.",
regla="Cuando veas «es verdad que… / sin embargo…», la tesis SIEMPRE está después del conector adversativo, nunca en lo concedido."),

# ── 16 · INFERENCIA · medio ──────────────────────────────────────
dict(n=16, tipo="Inferencia / se colige", grupo="Inferencia y paráfrasis", nivel="medio",
texto="En el censo de 2017, cerca de 3,8 millones de peruanos declararon el quechua como lengua "
"materna, la cifra más alta jamás registrada en un censo nacional. El dato sorprendió a quienes daban por hecho la "
"extinción progresiva del idioma. Los especialistas, sin embargo, matizan el entusiasmo: el "
"crecimiento absoluto convive con un retroceso en la transmisión familiar, pues muchos padres "
"quechuahablantes ya no enseñan la lengua a sus hijos por temor a la discriminación. Al mismo "
"tiempo, el quechua gana espacios que hace una década parecían impensables: hay noticieros "
"estatales, tesis universitarias, doblajes de películas y hasta conciertos de rap en quechua.",
preg="Del texto se colige que el futuro del quechua",
opts=["está plenamente asegurado por el crecimiento registrado en el último censo.",
      "depende de fuerzas contrapuestas: retrocede en los hogares, pero gana espacios públicos.",
      "se encuentra sentenciado por la discriminación que sufren sus hablantes.",
      "quedará exclusivamente en manos de las instituciones estatales y universitarias."],
ans=1,
expl=["Ignora el matiz central de los especialistas: el propio texto niega el triunfalismo.",
      "Correcta: integra las dos tendencias en tensión que el texto presenta (menos transmisión familiar + más espacios públicos), sin decidir por ninguna.",
      "Extremo pesimista: la discriminación explica un retroceso, pero el texto también registra expansión.",
      "El adverbio «exclusivamente» lo arruina: los conciertos de rap o los doblajes no son instituciones estatales ni universitarias."],
trampa="Alternativas monoculares: cada distractor mira solo UNA de las dos tendencias (o la estira al extremo con «plenamente», «sentenciado», «exclusivamente»).",
regla="Si el texto plantea dos fuerzas en tensión, la inferencia correcta las integra. Toda alternativa que absolutice una sola cara es parcial."),

# ── 17 · DIVERGENCIA EN DIÁLOGOS · difícil ───────────────────────
dict(n=17, tipo="Coincidencia / divergencia", grupo="Aplicación", nivel="difícil",
texto="<b>Rosa:</b> Cobrar por entrar en auto al centro en hora punta no es un impuesto más: es "
"la medida que más rápido ha reducido la congestión donde se aplicó. Londres y Estocolmo "
"bajaron su tráfico en más de veinte por ciento en pocos meses. El que congestiona impone un "
"costo a los demás; es justo que lo pague. Lo recaudado, además, debe financiar buses y "
"trenes.<br><br>"
"<b>Julio:</b> Nadie discute que quien genera un daño deba compensarlo; el problema es a quién "
"le cobras. En Lima, quien maneja al centro no siempre es el que más tiene, sino el que no "
"tiene un transporte público digno. Primero construyamos la alternativa: cuando exista una red "
"decente de buses y trenes, el cobro será justo; hoy sería un castigo a la falta de opciones.",
preg="¿En qué punto DIVERGEN Rosa y Julio?",
opts=["En si quien genera un daño a los demás debe compensarlo económicamente.",
      "En si el peaje urbano redujo efectivamente el tráfico en Londres y Estocolmo.",
      "En si lo recaudado por el peaje debería financiar el transporte público.",
      "En el momento de aplicar el cobro: hacerlo ya o solo después de mejorar el transporte público."],
ans=3,
expl=["Ambos aceptan el principio: Rosa lo enuncia y Julio abre con «nadie discute que…».",
      "Julio nunca niega esas cifras; su objeción va por otro lado (a quién golpea el cobro en Lima).",
      "Rosa lo propone y Julio, lejos de oponerse, exige esa red como condición previa: están del mismo lado en ese punto.",
      "Correcta: Rosa pide aplicar el cobro ahora; Julio lo acepta solo DESPUÉS de que exista transporte público digno. Ahí sus respuestas serían opuestas."],
trampa="Divergencia de superficie: los distractores señalan puntos donde uno habló y el otro calló (o incluso concedió). La discrepancia real es de oportunidad, no de principio.",
regla="Para hallar la divergencia, hazle a ambos la misma pregunta de sí/no: solo hay divergencia donde responderían distinto. Lo no negado no es divergencia."),

# ── 18 · REFUTACIÓN · difícil ────────────────────────────────────
dict(n=18, tipo="Debilitamiento / refutación", grupo="Refuerzo y refutación", nivel="difícil",
texto="El mercado peruano de multivitamínicos crece a dos dígitos cada año, impulsado por la "
"promesa de «reforzar las defensas». La evidencia, sin embargo, es tercamente modesta: los "
"grandes ensayos clínicos en población sana y bien nutrida no encuentran que los "
"multivitamínicos reduzcan infecciones, enfermedades cardiovasculares ni mortalidad. Los "
"nutrientes necesarios están en la dieta, y los excedentes hidrosolubles simplemente se "
"eliminan. Salvo indicación médica —embarazo, anemia diagnosticada, dietas restrictivas—, "
"comprar multivitamínicos equivale a pagar por la orina más cara de la ciudad. La industria lo "
"sabe, y por eso vende sensaciones: energía, vitalidad, inmunidad; palabras que ningún ensayo "
"clínico está obligado a demostrar.",
preg="¿Cuál de los siguientes enunciados constituiría la refutación MÁS sólida contra el autor?",
opts=["«Los ensayos que cita se hicieron en población sana y bien nutrida, pero gran parte de los peruanos presenta deficiencias de micronutrientes, de modo que esas conclusiones no son trasladables al país».",
      "«El autor no es médico ni nutricionista, de modo que su opinión sobre suplementos carece de todo valor».",
      "«Millones de personas en el mundo consumen multivitamínicos a diario y están plenamente convencidas de sus beneficios».",
      "«La industria farmacéutica también exagera los beneficios de otros productos, como los energizantes y los colágenos»."],
ans=0,
expl=["Correcta: acepta los ensayos pero limita su alcance atacando la premisa oculta (que esa población equivale a la peruana). Es la refutación técnica: mismo terreno, evidencia pertinente.",
      "Ad hominem: descalifica al autor en vez de a sus datos. La validez de un ensayo clínico no depende del título de quien lo cita.",
      "Ad populum: millones de convencidos no constituyen evidencia de eficacia; el texto justamente denuncia que se venden «sensaciones».",
      "Irrelevante (y hasta lo refuerza): que la industria exagere en otros productos no rehabilita a los multivitamínicos."],
trampa="Tres falacias vestidas de refutación: ataque a la persona (B), apelación a la mayoría (C) y desvío hacia terceros (D). Solo A discute la evidencia.",
regla="La refutación sólida concede los datos y ataca su ALCANCE o pertinencia. Descarta en bloque: persona, mayoría y «otros también»: son falacias, no argumentos."),

# ── 19 · SÍNTESIS ARGUMENTATIVA · medio ──────────────────────────
dict(n=19, tipo="Síntesis argumentativa", grupo="Tesis y argumentos", nivel="medio",
texto="Leer en pantalla no es leer peor, pero sí leer distinto. Los estudios de seguimiento "
"ocular muestran que, frente a una pantalla, tendemos al escaneo: saltamos, buscamos palabras "
"clave, abandonamos antes. En papel, en cambio, la lectura lineal profunda se sostiene mejor, y "
"la comprensión de textos largos y complejos mejora de manera consistente, sobre todo en "
"lectores jóvenes. No se trata de demonizar los dispositivos —son imbatibles para buscar, "
"comparar y acceder—, sino de asignar a cada soporte su tarea: pantalla para explorar, papel "
"para comprender a fondo. Las escuelas que digitalizaron toda su biblioteca deberían, cuando "
"menos, conservar en papel las lecturas que exigen concentración sostenida.",
preg="¿Cuál alternativa resume mejor la argumentación del autor?",
opts=["Los estudios demuestran que leer en pantalla es peor que leer en papel, por lo que las bibliotecas escolares no deberían digitalizarse.",
      "La lectura de escaneo frente a las pantallas es un hábito adquirido que puede corregirse con el entrenamiento adecuado.",
      "Dado que cada soporte favorece un tipo de lectura, conviene usar la pantalla para explorar y el papel para comprender a fondo, también en las escuelas.",
      "Los dispositivos digitales son imbatibles para buscar, comparar y acceder a la información disponible."],
ans=2,
expl=["Extremo doble: el texto abre negando que pantalla sea «leer peor» y no pide frenar la digitalización, solo conservar papel para ciertas lecturas.",
      "Idea que el texto jamás plantea: nunca habla de corregir el escaneo con entrenamiento.",
      "Correcta: recoge la tesis (asignar a cada soporte su tarea) + la evidencia (cada soporte favorece un tipo de lectura) + la aplicación escolar, sin exagerar.",
      "Parcial: es solo la concesión sobre los dispositivos, no la argumentación completa."],
trampa="La síntesis-extremista (A) que endurece lo que el autor matizó, y la síntesis-concesión (D) que confunde una cesión retórica con el resumen.",
regla="En la síntesis, respeta los MATICES: si el autor dijo «no es peor, es distinto», cualquier resumen con «es peor» queda eliminado al instante."),

# ── 20 · PARÁFRASIS · difícil ────────────────────────────────────
dict(n=20, tipo="Paráfrasis", grupo="Inferencia y paráfrasis", nivel="difícil",
texto="Tras el incendio que destruyó parte del archivo regional, un historiador escribió: «No se "
"quemaron papeles: se quemaron las únicas pruebas de que miles de personas comunes existieron». "
"Los registros notariales, las partidas de bautismo y las actas de tierras eran, para familias "
"enteras, el único rastro documental de sus antepasados: campesinos, artesanas, migrantes que no "
"aparecen en los libros de historia. Los grandes personajes sobreviven en bibliotecas enteras "
"dedicadas a su memoria; los anónimos, en cambio, dependen de un folio amarillento guardado en "
"una caja. Cuando ese folio arde, arde con él la posibilidad misma de reconstruir sus vidas.",
preg="¿Cuál es la paráfrasis correcta de «No se quemaron papeles: se quemaron las únicas pruebas de que miles de personas comunes existieron»?",
opts=["El incendio no destruyó documentos, sino objetos materiales de valor histórico incalculable.",
      "Las personas comunes dejaron de existir legalmente cuando ardieron los archivos regionales.",
      "Deberían digitalizarse los archivos históricos para evitar que futuros incendios destruyan las pruebas.",
      "Lo perdido no fue el soporte material, sino el único testimonio documental de la existencia de gente anónima."],
ans=3,
expl=["Lee la negación al pie de la letra: sí eran documentos; la frase niega que lo importante fuera el papel como objeto.",
      "Literaliza el sentido figurado hasta el absurdo: la existencia pasada de esas personas no depende del archivo; lo que se pierde es la prueba, no la existencia.",
      "Propuesta sensata, pero ausente: la frase constata una pérdida, no formula recomendaciones.",
      "Correcta: traduce la estructura retórica «no X, sino Y» a su sentido real — lo valioso no era el papel (soporte), sino su condición de testimonio único de vidas anónimas."],
trampa="Literalismo (A y B toman la figura retórica al pie de la letra) y paráfrasis-consejo (C, que convierte una constatación en propuesta).",
regla="En frases con «no X: Y», la paráfrasis debe recuperar el CONTRASTE de sentido (no importa el soporte, importa el testimonio), jamás leerlo literalmente."),
]

NIVEL_T = {"fácil": 45, "medio": 75, "difícil": 120}
for e in E:
    e["t"] = NIVEL_T[e["nivel"]]
