# TrainerLectura Design System

## Autoridad visual

TrainerLectura es un producto personal e independiente para preparacion. No aparenta ser una plataforma oficial de la PUCP y no usa logotipos institucionales. La fuente visual es la interfaz existente: verde profundo como accion, fondos claros neutros, tinta azul oscura y tipografia Inter con Space Grotesk para titulos.

## Principios

- El texto y la decision dominan; ningun adorno compite con la lectura.
- Un solo acento verde identifica acciones y progreso.
- Celeste pastel sereno en el workspace de lectura.
- La dificultad se muestra con estrellas y una etiqueta accesible, nunca solo con color.
- El cronometro informa sin castigar: verde, ambar al acercarse al objetivo y rojo al excederlo.
- El feedback se lee por capas: resultado, evidencia, descartes, trampa, regla y siguiente accion.

## Tokens fuente

- Accion: `#087A5B`.
- Accion intensa: `#006B4F`.
- Fondo: `#F6F8FC`.
- Superficie: `#FFFFFF`.
- Workspace: gradiente pastel desde `#EDF8FF` hasta `#F8FBFF`.
- Texto: `#172033`.
- Texto secundario: `#536176`.
- Borde: `#DCE5EF`.
- Exito: `#147D56`.
- Advertencia: `#A45E00`.
- Error: `#BF3451`.

Los componentes consumen roles semanticos y conservan estos valores sRGB como fallback. Las mezclas OKLCH son mejora progresiva.

## Tipografia y densidad

- Inter para lectura y controles; Space Grotesk para identidad, titulos y cifras.
- Texto del estimulo entre 17 y 19 px, interlineado entre 1.72 y 1.85.
- Controles tactiles de 44 px como minimo.
- Espaciado generoso, tarjetas planas y una sola elevacion tenue.

## Componentes y estados

- Acceso local veraz: `Continuar como Brenda Sofia`; no solicita contrasena.
- Inicio como vista predeterminada con una mision principal y recomendacion concreta.
- Navegacion lateral ocultable en escritorio y drawer cerrable en movil, con reapertura por teclado.
- Workspace con cierre visible, Escape, foco restaurado y progreso preservado.
- Estados reales: carga del banco, vacio, error recuperable, guardado, offline, seleccionado, correcto, incorrecto, fuera de tiempo y simulacro pendiente.
- Visualizaciones propias simples para preguntas de datos; todo visual significativo incluye alternativa textual.

## Movimiento

- Solo feedback de estado y continuidad entre vistas, 200 ms o menos.
- Sin animaciones continuas ni desplazamientos en acciones frecuentes.
- `prefers-reduced-motion` elimina traslaciones y animaciones no esenciales.

## Responsive y accesibilidad

- La lectura ocupa una sola columna comoda; las opciones nunca se comprimen en rejillas estrechas.
- 320 px y 375 px son superficies de primera clase.
- Foco visible de alto contraste, orden de tabulacion logico y nombres accesibles en controles iconicos.
- A-D y 1-4 responden; Escape cierra; Enter activa la accion primaria cuando corresponde.
- El estado nunca depende solo de color.
