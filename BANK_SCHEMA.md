# TrainerLectura Bank Schema

Cada modulo `content/bank_part_*.py` exporta una lista `E`. Cada elemento usa este contrato:

```python
dict(
    id="tl-001",
    passage_id="passage-001",
    skill="Inferencia",
    group="Inferencia y parafrasis",
    topic="Ciencia",
    stars=3,
    target_seconds=75,
    stimulus_kind="text",  # text | dialogue | data | visual
    text="Estimulo original autosuficiente",
    visual=None,  # o un dict serializable con titulo, tipo y datos propios
    question="Pregunta",
    options=[
        dict(id="o1", text="...", explanation="...", trap="dato parcial"),
        dict(id="o2", text="...", explanation="...", trap="respuesta correcta"),
        dict(id="o3", text="...", explanation="...", trap="extremo no dicho"),
        dict(id="o4", text="...", explanation="...", trap="idea opuesta"),
    ],
    correct_option_id="o2",
    evidence="Frase o relacion precisa que justifica la clave.",
    trap="Diagnostico de la trampa principal.",
    rule="Regla breve y transferible.",
    method="Accion concreta para resolver este tipo de pregunta.",
    mirror_tags=["inferencia", "extremo", "ciencia"],
    review_status="structurally-reviewed",
)
```

Habilidades canonicas:

- Tesis o postura
- Argumento central
- Sintesis argumentativa
- Inferencia
- Parafrasis
- Reforzamiento
- Debilitamiento o refutacion
- Tono e intencion
- Titulo o subtitulo
- Continuador
- Situacion analoga
- Destinatario o contexto
- Coincidencia o divergencia
- Analisis visual

Temas canonicos:

- Sociedad
- Ciudadania
- Ciencia
- Salud
- Tecnologia
- Ambiente
- Historia
- Cultura
- Literatura
- Educacion
- Economia
- Etica

Reglas duras:

- Cuatro opciones con IDs estables y textos unicos.
- Una opcion correcta presente en `options`.
- Estrellas entre 1 y 5 y tiempos 45, 60, 75, 95 o 120 segundos.
- Texto, pregunta, evidencia, explicaciones, trampa, regla y metodo no vacios.
- Nada del corpus privado se copia literalmente ni se publica.
- Los casos compartidos pueden reutilizar `passage_id`, pero no deben programarse juntos salvo en simulacro agrupado.
