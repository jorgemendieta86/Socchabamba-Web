# Aula de aprendizaje

La página de Materiales reúne los módulos de refuerzo y el catálogo de secundaria bajo el mismo dominio.

- `aritmetica/`: contenido integrado desde `jorgemendieta86/JMRefuerzo`.
- `yachay/`: salida estatica generada desde `jorgemendieta86/Yachay`.
- `ea/`: EA. Enseñanza Aprendizaje, catálogo de materiales 2027.

Las aplicaciones conservan sus estilos, logica de ejercicios y almacenamiento local para evitar colisiones con la web institucional. Para actualizar YACHAY se debe generar nuevamente su salida estatica con `npm run build` en el repositorio original y reemplazar el contenido de `yachay/`.

## Catálogo de EA

Para abrir Materiales desde la carpeta local, abre `aprendizaje/index.html` en el navegador. En ese modo, los PDF se abren en otra pestaña y se pueden guardar desde el visor. También puedes ejecutar `python -m http.server 8000` desde la raíz del repositorio y abrir [Materiales](http://localhost:8000/aprendizaje/). En EA, selecciona área, grado y competencia. La dirección conserva los filtros y se puede compartir dentro de la misma instalación.

El catálogo `ea/catalogo.js` contiene las diez áreas y 26 competencias recogidas en el consolidado institucional. Cada competencia tiene cinco propuestas para cada grado del 1.º al 5.º. Los identificadores siguen el patrón `área-competencia-grado-posición`, por ejemplo `mat-cantidad-3-01`. Conserva esas claves al editar títulos o estados.

| Actividades en el plan | Listas | En borrador | Previstas |
| ---: | ---: | ---: | ---: |
| 650 | 650 | 0 | 0 |

Las diez áreas están completas: las 26 competencias suman 650 actividades con materiales, con cinco propuestas por grado. Cada actividad tiene su ficha estudiantil y su guía docente en Word y PDF.

Las fichas incluyen un caso, una lectura, datos o una consigna de trabajo contextualizada, con un ejemplo guiado, pasos, práctica adicional y preguntas para revisar la entrega. Las guías incluyen una secuencia de clase, respuestas o ejemplos de referencia, una rúbrica de cuatro niveles y orientaciones para retroalimentar.

- **Prevista.** Propuesta temática con referencia curricular por grado. Queda por desarrollar la ficha y la guía.
- **En borrador.** Tiene tarea, evidencia y apoyos definidos. Quedan por completar y revisar los documentos.
- **Lista.** Tiene una ficha estudiantil y una guía docente con rúbrica, cada una en Word editable y PDF. Los cuatro archivos corresponden a una sola actividad.

Las propuestas se editan en `areas[].competencias[].grados`. En `fichas`, la clave es el identificador de la actividad. Una ficha terminada registra los cuatro archivos (`estudiante.docx`, `estudiante.pdf`, `docente.docx`, `docente.pdf`) en `ea/materiales/<identificador>/` y declara sus rutas en `archivos`. Comprueba el contenido y abre los cuatro archivos desde el servidor local antes de asignar el estado `lista`.

Los casos y las fichas de partida se editan en `ea/_tools/casos_contextualizados.json`, `ea/_tools/fichas_manuales.json`, `ea/_tools/plantillas.py` y `ea/_tools/generar_material.py`. Las orientaciones por competencia y grado están en `ea/_tools/desarrollo.py`. Con Python (`python-docx` y `reportlab`) y Node.js instalados, puedes regenerar y comprobar la colección desde la raíz del repositorio.

```sh
python aprendizaje/ea/_tools/generar_material.py --todos
node aprendizaje/ea/_tools/registrar.mjs
node aprendizaje/ea/_tools/exportar_catalogo.mjs
node aprendizaje/ea/_tools/verificar.mjs --require-all
```

Para un video o enlace complementario, `externos` admite `titulo`, `autor`, `tipo`, `anioOriginal`, `url`, `destinatario` (`estudiante` o `docente`) y `verificadoEl` en formato `AAAA-MM-DD`. Abre primero el recurso original y verifica que se pueda consultar. La ficha muestra su procedencia junto con el área, grado, competencia y demás datos de la actividad. Las actividades listas de esta revisión se resuelven con sus propios materiales.

## Base curricular y prioridades

`paginas` remite a la numeración impresa del Programa Curricular de Educación Secundaria. `desempeno` resume el desempeño seleccionado para la planificación. Los grados 1.º y 2.º corresponden al ciclo VI y los grados 3.º a 5.º al ciclo VII. El catálogo usa las áreas evaluadas en la institución. [Programa Curricular de Educación Secundaria del MINEDU](https://www.gob.pe/institucion/minedu/informes-publicaciones/6791708-programa-curricular-de-educacion-secundaria)

Se agruparon los niveles de logro registrados en los cuatro bimestres de 2026 por área y grado. Matemática tuvo la mayor proporción de registros en C, con especial incidencia en 3.º y 4.º. En 2.º y 3.º también se reforzarán comprensión y producción en Comunicación y el uso de evidencia en Ciencia y Tecnología. En Inglés fue frecuente el nivel B, lo que orientó la práctica guiada. Los resultados orientan los apoyos y el orden de elaboración, y se calcularon sobre los registros con nivel válido. Los datos individuales se conservan en el consolidado institucional.
