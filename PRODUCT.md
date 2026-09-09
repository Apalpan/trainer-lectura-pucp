# TrainerLectura PUCP

## Usuario y problema

Brenda Sofia se prepara para evaluaciones de lectura de admision. El producto actual repite 20 preguntas en un orden predecible y no distingue entre un error de comprension, una inferencia debil, un distractor elegido por apuro o una respuesta correcta fuera del tiempo objetivo.

## Promesa

En una sesion breve, Brenda practica casos variados tipo admision, responde contra un tiempo visible y termina sabiendo que habilidad debe trabajar y que hacer en el siguiente ejercicio.

## Activacion y evidencia

- Activacion: completar una primera mision mixta de 10 ejercicios.
- Evidencia inmediata: precision, ritmo efectivo, porcentaje de correctas dentro del tiempo y diagnostico por habilidad.
- Metrica principal: porcentaje de primeros intentos correctos dentro del tiempo objetivo sobre los ultimos 50 ejercicios.
- Metricas de apoyo: precision, segundos medianos por correcta, cobertura de ejercicios ineditos y reincidencia por trampa.

## Loop critico

Inicio -> mision recomendada -> lectura cronometrada -> respuesta -> retroalimentacion accionable -> caso espejo distinto -> resumen -> siguiente mision.

## Acompañamiento pedagógico

- Aecodito funciona como acompañante invitado dentro de TrainerLectura, no como marca ni certificación AECODE.
- Los consejos se seleccionan de forma determinista a partir de habilidad, trampa, resultado, tiempo y recurrencia del error.
- Se muestra como máximo un consejo en Inicio, uno después de una respuesta problemática y uno en el resumen.
- Un consejo no reaparece durante tres sesiones y siempre propone una acción observable.
- Durante la lectura y el simulacro activo no hay mascota, consejo ni movimiento que compita con el estímulo.
- Los escenarios mínimos son primer uso, error actual, respuesta correcta fuera del tiempo y error repetido.

## Modos MVP

1. Mision diaria: 10 ejercicios adaptativos y mayormente ineditos.
2. Entrenamiento: filtro por tema, habilidad y estrellas.
3. Repaso inteligente: errores vencidos y casos espejo, sin repeticion inmediata.
4. Simulacro: 20 o 30 ejercicios, tiempo global y correccion diferida.

## Seleccion y antirrepeticion

- Excluir la sesion actual y los ultimos 30 ejercicios mostrados.
- Priorizar nunca vistos; luego debilidades y repasos vencidos.
- No repetir un ejercicio correcto antes de 14 dias mientras queden ineditos.
- Un error activa primero un caso espejo con la misma habilidad o trampa, otro tema y otro texto.
- Reintentar el original aproximadamente a los 3, 7 y 21 dias.
- Evitar mas de dos ejercicios consecutivos de la misma habilidad o tema.
- Balancear estrellas y posicion de respuesta correcta.
- Guardar la semilla y el orden de cada sesion para reproducibilidad.

## Banco

El banco desplegado contiene al menos 300 ejercicios originales. Los materiales privados de academia se usan solo para aprender taxonomia, densidad, trampas y formatos; no se publican ni se copian literalmente.

Cada ejercicio debe incluir:

- identificadores estables de ejercicio, estimulo y opciones;
- tema y habilidad separados;
- nivel de 1 a 5 estrellas y tiempo objetivo;
- estimulo de texto, dialogo, datos o visual propio;
- una respuesta defendible y evidencia localizada;
- explicacion de las cuatro alternativas;
- trampa, regla rapida y metodo de resolucion;
- etiquetas para seleccionar un caso espejo;
- estado de revision estructural.

## Datos y privacidad

- Frontend estatico con backend Supabase y acceso real para Brenda Sofia.
- Supabase es la fuente de verdad; `localStorage` funciona como caché offline e importador conservador del historial anterior.
- Historial, sesiones, intentos, estado por ejercicio, recomendaciones y eventos del asistente se sincronizan con RLS por usuario.
- Migracion conservadora desde `tl_pucp_v1`.
- `Examenes/`, extracciones, vectores y fuentes Markdown permanecen fuera del despliegue publico; las cargas viven en Storage privado.
- La clave de OpenAI solo puede existir como secret de Edge Functions y nunca en el navegador.

## Inteligencia y contenido

- La personalizacion usa señales explicables: precisión, cumplimiento de tiempo, habilidad, trampa, repetición, cobertura y repaso vencido.
- Los patrones con poca evidencia se presentan como línea base o señal inicial, no como diagnóstico concluyente.
- Aecodito combina fallback determinista con una respuesta de IA opcional, limitada y registrada para auditoría.
- Las nuevas fuentes aceptan exclusivamente `.md` preprocesado con metadatos, evidencia, conceptos y restricciones de uso.
- Cada importación es idempotente por hash; los ejercicios generados nacen como borradores y requieren aprobación humana antes de incorporarse a la práctica.

## Criterios de aceptacion MVP

- Banco con 300 o mas IDs unicos, cuatro opciones por ejercicio y respuesta valida.
- Al menos 12 temas y 14 habilidades presentes.
- Tema, habilidad, estrellas y tiempo visibles antes de responder.
- Mision nueva prioriza ejercicios ineditos y no repite los recientes.
- Feedback conserva clave, descartes, trampa y regla; agrega evidencia y siguiente caso.
- Simulacro no revela correccion hasta finalizar.
- Funciona a 320 px, 375 px y escritorio; teclado A-D, 1-4 y Escape.
- Build y validaciones automaticas en verde; revision visual y accesible registrada.
- Identidad personal morado pastel, símbolo TrainerLectura consistente y Aecodito limitado a momentos pedagógicos.
- Animación inicial vinculada a carga real, sin demora artificial y con alternativa `prefers-reduced-motion`.
- Consejos distintos comprobados para primer uso, error, acierto fuera de tiempo y error repetido.
- Feedback prioriza evidencia, diagnóstico y regla; método y descartes quedan bajo divulgación progresiva.
- Un resumen con habilidad débil permite iniciar directamente cinco casos de refuerzo.

## Fuera del MVP

Cohortes, panel institucional, publicación editorial masiva, analítica de instructor, exportación automática a Google Sheets y calibración psicométrica se evaluarán después de validar uso real con Brenda.
