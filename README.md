# TrainerLectura · PUCP

Entrenador de **Lectura PUCP / Evaluación del Talento**: 20 ejercicios originales tipo examen para entrenar **velocidad y precisión** por patrones, no teoría.

**Live:** https://apalpan.github.io/trainer-lectura-pucp/

## Qué entrena

14 patrones de pregunta: tesis/postura, argumento central, síntesis argumentativa, inferencia («se colige»), paráfrasis, reforzamiento, debilitamiento/refutación, tono, título/subtítulo, continuador, situación análoga, destinatario/dónde aparecería, coincidencia/divergencia en diálogos y análisis de imagen descrita.

- **Microtextos originales** de 80–160 palabras, una pregunta y 4 alternativas cada uno.
- **Cronómetro por objetivo**: fácil 45 s · medio 75 s · difícil 120 s (ámbar al 25% restante, rojo si te pasas).
- **La clave nunca se muestra antes de responder.** Tras marcar, la corrección completa: ① clave ② por qué es correcta ③ por qué se descarta cada una de las otras tres ④ tipo de trampa usada ⑤ regla rápida para no volver a fallar ⑥ tu tiempo vs. el objetivo.
- **Ronda completa (20)**: simulacro sin correcciones hasta el final, con hoja de claves, tiempo por ejercicio y corrección uno por uno.
- Precisión por tipo de pregunta + progreso en `localStorage` (`tl_pucp_v1`). Teclado: `A–D`/`1–4`, `←/→`, `Esc`.

## Regenerar

```
python build.py   →  index.html   (single-file, sin dependencias)
```

`data.py` contiene los 20 ejercicios. Claves balanceadas (5 por letra) y verificadas por re-resolución independiente (4 agentes, 0 desacuerdos). Calibrado con el material oficial de repaso hasta la semana 6 (Lectura 2026.7).
