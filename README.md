# TrainerLectura

Entrenador personal de velocidad y comprensión lectora para Brenda Sofia. Es una herramienta independiente de práctica tipo admisión y no una aplicación oficial de la PUCP.

**Aplicación:** https://apalpan.github.io/trainer-lectura-pucp/

## Qué incluye

- 300 ejercicios originales, 225 pasajes y 4 alternativas por pregunta.
- 14 habilidades: tesis, argumento, síntesis, inferencia, paráfrasis, reforzamiento, refutación, tono, título, continuador, analogía, destinatario, diálogos y análisis visual.
- 12 temas: sociedad, ciudadanía, ciencia, salud, tecnología, ambiente, historia, cultura, literatura, educación, economía y ética.
- Cinco niveles en estrellas con objetivos de 45, 60, 75, 95 y 120 segundos.
- Misión diaria adaptativa, entrenamiento filtrado, repaso espaciado y simulacros de 20 o 30 preguntas.
- Selección que prioriza ejercicios inéditos, evita los 30 recientes y no repite un acierto antes de 14 días mientras queden casos nuevos.
- Alternativas barajadas de forma reproducible, feedback por opción, evidencia, trampa, regla rápida, método y caso espejo.
- Identidad personal morado pastel, símbolo propio de lectura y Aecodito como acompañante con consejos contextuales no repetitivos.
- Animación inicial breve vinculada a la carga real; el espacio de lectura permanece estable y respeta `prefers-reduced-motion`.
- Historial, métricas y sesiones guardados localmente en el navegador; no existe una cuenta en línea ni un login ficticio.

## Construir y validar

```powershell
python tools/validate_bank.py .
python build.py
python -m http.server 4173
```

`build.py` genera `index.html` como un único archivo estático, sin dependencias en tiempo de ejecución. El banco editable vive en `content/` y el contrato de cada ejercicio está documentado en `BANK_SCHEMA.md`.

## Corpus privado y vectorización local

Los materiales de academia se analizan solo para reconocer formatos, habilidades, densidad y tipos de trampa. No se copian al banco público ni se incluyen en el despliegue.

```powershell
python tools/extract_source_corpus.py "Examenes\LECTURA PRACTICA" --output ".local\academy-source-index.json"
python tools/analyze_source_patterns.py ".local\academy-source-index.json" --output ".local\academy-pattern-report.json"
```

El índice local usa fragmentación y vectores TF-IDF normalizados para búsqueda y deduplicación. `Examenes/` y `.local/` permanecen ignorados por Git.

## Estado de revisión

El validador comprueba estructura, cobertura, tiempos, claves, equilibrio, evidencia citada, diversidad y coherencia numérica de gráficos. La dificultad inicial es una calibración de producto; debe ajustarse con resultados reales de Brenda y revisión pedagógica continuada.
