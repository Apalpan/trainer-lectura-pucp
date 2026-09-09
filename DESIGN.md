# TrainerLectura Design System

## Autoridad visual

TrainerLectura es un producto personal e independiente para Brenda Sofia. No aparenta ser una plataforma oficial de la PUCP y no usa logotipos institucionales. La dirección aprobada es morado pastel claro, con un símbolo propio de libro y trayectoria de lectura. Aecodito participa únicamente como acompañante pedagógico invitado: no convierte la interfaz en un producto AECODE ni introduce su paleta, navegación o lenguaje institucional.

Activos canónicos:

- Símbolo TrainerLectura: `assets/trainerlectura-mark.svg`.
- Aecodito oficial optimizado para web: `assets/aecodito.webp`, derivado del activo maestro de marca y publicado sin rutas locales.

## Principios

- El texto y la decision dominan; ningun adorno compite con la lectura.
- Un solo acento violeta identifica acciones y progreso.
- Celeste-lavanda pastel sereno en el workspace de lectura.
- La dificultad se muestra con estrellas y una etiqueta accesible, nunca solo con color.
- El cronometro informa sin castigar: verde, ambar al acercarse al objetivo y rojo al excederlo.
- El feedback se lee por capas: resultado, evidencia, descartes, trampa, regla y siguiente accion.

## Tokens fuente

- Acción: `#7451C8`.
- Acción intensa: `#5B3AA8`.
- Fondo: `#FBF9FF`.
- Superficie: `#FFFFFF`.
- Superficie suave: `#F1EBFC`.
- Workspace: `linear-gradient(145deg, #EEF8FF, #F5F0FF 68%, #FBF9FF)`.
- Texto: `#241D35`.
- Texto secundario: `#6B637D`.
- Borde: `#E6DDF2`.
- Exito: `#147D56`.
- Advertencia: `#A45E00`.
- Error: `#BF3451`.

Los componentes consumen roles semanticos y conservan estos valores sRGB como fallback. Las mezclas OKLCH son mejora progresiva.

## Tipografia y densidad

- `Segoe UI Variable` con fallback de sistema para identidad, lectura, controles y cifras; no se cargan fuentes externas.
- Texto del estimulo entre 17 y 19 px, interlineado entre 1.72 y 1.85.
- Controles tactiles de 44 px como minimo.
- Espaciado generoso, tarjetas planas y una sola elevacion tenue.

## Componentes y estados

- Acceso privado real con usuario y contraseña gestionados por Supabase Auth; no simula autenticación local.
- Inicio como vista predeterminada con una mision principal y recomendacion concreta.
- Navegacion lateral ocultable en escritorio y drawer cerrable en movil, con reapertura por teclado.
- Workspace con cierre visible, Escape, foco restaurado y progreso preservado.
- Estados reales: carga del banco, autenticando, sincronizando, sincronizado, pendiente, offline, vacío, error recuperable, seleccionado, correcto, incorrecto, fuera de tiempo y simulacro pendiente.
- Visualizaciones propias simples para preguntas de datos; todo visual significativo incluye alternativa textual.
- Aecodito aparece en acceso, consejo de Inicio, feedback o resumen; nunca compite con el estímulo ni aparece durante un simulacro activo.
- El tip visible es una sola acción observable y mantiene enfriamiento para no repetirse en tres sesiones.
- En móvil, el feedback conserva la decisión inmediata y repliega método y descartes en un `details` accesible.
- Progreso convierte datos en próxima acción; Biblioteca separa carga, validación, generación y revisión editorial.

## Movimiento

- Gate: revelado del símbolo y entrada de Aecodito una sola vez, vinculados a la carga real y sin retrasos artificiales.
- Vistas: opacidad y desplazamiento máximo de 6 px durante 180 ms.
- Feedback: entrada desde `scale(.95)` y opacidad durante 160 ms.
- Aecodito: entrada ocasional de 10 px durante 220 ms.
- Sin bucles, parallax, confeti, timer pulsante, texto por caracteres ni animación de alternativas frecuentes.
- `prefers-reduced-motion` elimina traslaciones y animaciones no esenciales sin ocultar estados.

## Responsive y accesibilidad

- La lectura ocupa una sola columna comoda; las opciones nunca se comprimen en rejillas estrechas.
- 320 px y 375 px son superficies de primera clase.
- Foco visible de alto contraste, orden de tabulacion logico y nombres accesibles en controles iconicos.
- A-D y 1-4 responden; Escape cierra; Enter activa la accion primaria cuando corresponde.
- El estado nunca depende solo de color.
