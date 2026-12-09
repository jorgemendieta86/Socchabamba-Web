# -*- coding: utf-8 -*-
"""Banco de contenido de las actividades EA.

Cada entrada describe una actividad completa: ficha para estudiantes y guia
docente con respuestas y rubrica. Los metadatos (area, competencia, ciclo,
titulo y referencia) se completan desde catalogo.js al generar.

Este modulo se amplia por competencia. Las entradas ya generadas se conservan.
"""

CONTENIDO = [
    # ------------------------------------------------------------------
    # mat-regularidad · 2.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "mat-regularidad-2-01",
        "title": "Crecimiento de filas en una tribuna dibujada",
        "grade": "2",
        "tarea": "Completa la tabla de asientos de una tribuna, reconoce la diferencia constante y predice cuántos asientos tendrá la fila 8.",
        "evidencia": "Tabla completa, diferencia constante identificada, expresión de la fila n y predicción verificada para la fila 8.",
        "apoyo": "Tabla con las tres primeras filas y una recta para marcar el aumento entre filas antes de generalizar.",
        "student": {
            "reto": [
                "En el dibujo de una tribuna para el patio, la primera fila tiene 4 asientos y cada fila siguiente tiene 3 asientos más que la anterior. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Fila (n)", "1", "2", "3", "4", "5"],
                "rows": [["Asientos", "4", "7", "10", "13", "16"]],
            },
            "steps": [
                "Completa la tabla contando los asientos de cada fila y comprueba que el aumento sea siempre el mismo.",
                "Escribe cuántos asientos se agregan de una fila a la siguiente y explica si ese aumento es constante.",
                "Encuentra una expresión que permita calcular los asientos de la fila n. Comprueba con n = 3 y n = 5.",
                "Usa la expresión para predecir la fila 8 y verifica el resultado prolongando la tabla.",
            ],
            "entrega": [
                "Entrega la tabla completa, la diferencia constante, la expresión de la fila n y la predicción para la fila 8 con su comprobación.",
            ],
        },
        "teacher": {
            "proposito": "Reconoce una progresión aritmética en una situación de conteo y la representa con una expresión que permite predecir.",
            "evidencia": "Tabla correcta, diferencia 3 identificada, expresión a_n = 3n + 1 y fila 8 con 25 asientos.",
            "secuencia": [
                ("Modelado breve (10 min).", "Completa con el grupo las dos primeras filas y escribe en la pizarra el aumento entre filas. Pregunta si el aumento se mantiene."),
                ("Práctica en parejas (20 min).", "Una persona completa la tabla y la otra verifica el aumento. Luego buscan juntos la expresión y la comprueban con dos filas."),
                ("Cierre (15 min).", "Pide la fila 8 y que expliquen cómo la obtuvieron. Si suman de uno en uno, pregunta cómo usar la expresión para una fila lejana."),
            ],
            "respuestas": [
                "La tabla es 4, 7, 10, 13 y 16 asientos para las filas 1 a 5.",
                "El aumento es constante: 3 asientos por fila.",
                "Expresión: a_n = 4 + 3(n - 1) = 3n + 1.",
                "Fila 8: a_8 = 3(8) + 1 = 25 asientos.",
            ],
            "criterios": [
                ["Reconoce el patrón", "No identifica el aumento.", "Confunde algunos valores de la tabla.", "Completa la tabla y señala la diferencia constante.", "Explica por qué el patrón es aritmético y lo comprueba con varios casos."],
                ["Representa la regla", "No logra escribir una expresión.", "Escribe una expresión que falla en algunos casos.", "Obtiene a_n = 3n + 1 y la comprueba.", "Justifica la equivalencia entre la tabla y la expresión."],
                ["Predice y verifica", "Da un valor sin comprobar.", "Calcula con errores la fila 8.", "Predice 25 asientos y verifica.", "Generaliza el procedimiento para cualquier fila."],
            ],
        },
    },
    {
        "id": "mat-regularidad-2-02",
        "title": "El punto de equilibrio entre dos tarifas de impresión",
        "grade": "2",
        "tarea": "Completa la tabla de costos de dos tarifas de impresión, ubica el punto de equilibrio y decide cuál conviene según la cantidad de copias.",
        "evidencia": "Tabla de costos, punto de equilibrio resuelto con una ecuación y recomendación según la cantidad de copias.",
        "apoyo": "Tabla con las dos tarifas y una recta para comparar los costos en cada cantidad de copias.",
        "student": {
            "reto": [
                "Una copistería ofrece dos tarifas simuladas. La tarifa A cobra S/ 0.60 por copia sin costo fijo. La tarifa B cobra S/ 10 de costo fijo más S/ 0.40 por copia.",
            ],
            "table": {
                "headers": ["Copias", "0", "25", "50", "75", "100"],
                "rows": [
                    ["Tarifa A (S/)", "0", "15", "30", "45", "60"],
                    ["Tarifa B (S/)", "10", "20", "30", "40", "50"],
                ],
            },
            "steps": [
                "Completa la tabla calculando el costo de cada tarifa para las cantidades indicadas.",
                "Observa en qué columna las dos tarifas cuestan lo mismo y explica qué significa ese punto.",
                "Plantea una ecuación que iguale los costos y resuélvela para comprobar el punto de equilibrio.",
                "Decide qué tarifa conviene para 30 copias y para 80 copias, y justifica con los cálculos.",
            ],
            "entrega": [
                "Entrega la tabla, la ecuación con su solución y una recomendación para 30 y 80 copias.",
            ],
        },
        "teacher": {
            "proposito": "Interpreta dos funciones lineales de costo y usa el punto de equilibrio para tomar una decisión.",
            "evidencia": "Tabla correcta, equilibrio en 50 copias con costo S/ 30 y recomendación coherente para 30 y 80 copias.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo el costo de 10 copias en cada tarifa y escribe las dos expresiones. Señala dónde podrían cruzarse."),
                ("Práctica en parejas (20 min).", "Una persona completa la tabla y la otra resuelve la ecuación del cruce. Comparan y verifican el costo en ese punto."),
                ("Cierre (15 min).", "Pide decidir para 30 y 80 copias. Si solo miran una tarifa, pregunta en qué cantidad deja de convenir."),
            ],
            "respuestas": [
                "Tarifa A: C_A = 0.60x. Tarifa B: C_B = 10 + 0.40x.",
                "Igualando: 0.60x = 10 + 0.40x, entonces 0.20x = 10 y x = 50 copias.",
                "En 50 copias ambas cuestan S/ 30.",
                "Para 30 copias conviene A (S/ 18 frente a S/ 22); para 80 copias conviene B (S/ 42 frente a S/ 48).",
            ],
            "criterios": [
                ["Modela los costos", "No distingue costo fijo y variable.", "Escribe una tarifa con errores.", "Plantea C_A y C_B correctamente.", "Explica el significado de cada término de las expresiones."],
                ["Resuelve el equilibrio", "No plantea la igualdad.", "Resuelve con errores de cálculo.", "Obtiene x = 50 y S/ 30.", "Verifica el equilibrio en la tabla y con la ecuación."],
                ["Decide y justifica", "Elige sin comparar.", "Compara solo una cantidad.", "Recomienda según 30 y 80 copias.", "Generaliza para cualquier cantidad y explica el cambio."],
            ],
        },
    },
    {
        "id": "mat-regularidad-2-03",
        "title": "Comparación de ritmos de una caminata",
        "grade": "2",
        "tarea": "Compara dos caminatas con velocidades y posiciones iniciales distintas, encuentra el instante de encuentro y decide quién va adelante a los 5 minutos.",
        "evidencia": "Tabla de distancias, sistema o igualdad resuelta y explicación del encuentro y de la ventaja a los 5 minutos.",
        "apoyo": "Recta de tiempo y tabla de distancias para comparar las dos caminatas antes de plantear la igualdad.",
        "student": {
            "reto": [
                "Dos estudiantes caminan por una misma ruta simulada. Ana parte del inicio a 80 m por minuto. Beto parte 200 m más adelante a 60 m por minuto.",
            ],
            "table": {
                "headers": ["Tiempo (min)", "0", "2", "4", "6", "8", "10"],
                "rows": [
                    ["Ana (m)", "0", "160", "320", "480", "640", "800"],
                    ["Beto (m)", "200", "320", "440", "560", "680", "800"],
                ],
            },
            "steps": [
                "Completa la tabla calculando la distancia recorrida por cada caminante en los tiempos indicados.",
                "Identifica en qué tiempo ambos están en la misma posición y explica cómo lo viste en la tabla.",
                "Escribe una expresión para cada distancia e iguala para comprobar el instante de encuentro.",
                "Responde quién está adelante a los 5 minutos y justifica con los cálculos.",
            ],
            "entrega": [
                "Entrega la tabla completa, la igualdad resuelta y la respuesta sobre quién va adelante a los 5 minutos.",
            ],
        },
        "teacher": {
            "proposito": "Relaciona dos funciones lineales de distancia y usa su intersección para interpretar un encuentro.",
            "evidencia": "Tabla correcta, encuentro a los 10 minutos en 800 m y Beto adelante a los 5 minutos.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo la distancia de Ana y de Beto a los 2 minutos y escríbelas en la pizarra. Pregunta cuándo estarán juntos."),
                ("Práctica en parejas (20 min).", "Una persona completa la tabla y la otra plantea la igualdad. Verifican el encuentro y comparan a los 5 minutos."),
                ("Cierre (15 min).", "Pide explicar por qué Beto empieza adelante y por qué Ana lo alcanza. Si confunden velocidad con posición, vuelve a la tabla."),
            ],
            "respuestas": [
                "Ana: d_A = 80t. Beto: d_B = 200 + 60t.",
                "Igualando: 80t = 200 + 60t, entonces 20t = 200 y t = 10 minutos.",
                "Se encuentran a los 10 minutos, cuando ambos han llegado a 800 m.",
                "A los 5 minutos Ana está en 400 m y Beto en 500 m, así que Beto va adelante.",
            ],
            "criterios": [
                ["Representa las caminatas", "No usa la velocidad.", "Confunde posición inicial y distancia.", "Escribe d_A y d_B correctamente.", "Explica el papel de la posición inicial y de la velocidad."],
                ["Encuentra el encuentro", "No plantea la igualdad.", "Resuelve con errores.", "Obtiene t = 10 en 800 m.", "Verifica el encuentro en la tabla y en las expresiones."],
                ["Interpreta la ventaja", "Responde sin calcular.", "Compara mal a los 5 minutos.", "Indica que Beto va adelante con datos.", "Explica el cambio de ventaja antes y después del encuentro."],
            ],
        },
    },
    {
        "id": "mat-regularidad-2-04",
        "title": "Igualdades para repartir tarjetas de lectura",
        "grade": "2",
        "tarea": "Plantea y resuelve una ecuación para encontrar cuántas tarjetas lleva cada sobre de una repartición de lectura.",
        "evidencia": "Ecuación planteada, solución comprobada y explicación del significado de la incógnita.",
        "apoyo": "Tabla de ensayo con valores de x y un ejemplo resuelto con otros números.",
        "student": {
            "reto": [
                "Para una actividad de lectura, se preparan 4 sobres con la misma cantidad de tarjetas y quedan 7 tarjetas sueltas. En total hay 43 tarjetas. Los datos son simulados.",
            ],
            "table": {
                "headers": ["x", "7", "8", "9", "10"],
                "rows": [["4x + 7", "35", "39", "43", "47"]],
            },
            "steps": [
                "Define qué representa la incógnita x en la situación.",
                "Escribe una ecuación que represente los 4 sobres y las 7 tarjetas sueltas.",
                "Prueba los valores de la tabla o despeja x, y comprueba cuál hace que la igualdad se cumpla.",
                "Explica qué significa la solución y verifica sustituyéndola en la ecuación.",
            ],
            "entrega": [
                "Entrega la ecuación, el valor de x, la comprobación y una frase que interprete la solución.",
            ],
        },
        "teacher": {
            "proposito": "Traduce una situación de reparto a una ecuación lineal y resuelve comprobando la solución.",
            "evidencia": "Ecuación 4x + 7 = 43, solución x = 9 y comprobación correcta.",
            "secuencia": [
                ("Modelado breve (10 min).", "Representa con el grupo la situación usando cajas y tarjetas. Escribe la ecuación en la pizarra y prueba un valor."),
                ("Práctica en parejas (20 min).", "Una persona plantea la ecuación y la otra resuelve despejando. Luego cambian y comprueban con la tabla."),
                ("Cierre (15 min).", "Pide explicar por qué x = 9 y no x = 8. Si adivinan sin despejar, muestra el despeje paso a paso."),
            ],
            "respuestas": [
                "Sea x la cantidad de tarjetas por sobre.",
                "Ecuación: 4x + 7 = 43.",
                "Despejando: 4x = 36, entonces x = 9.",
                "Comprobación: 4(9) + 7 = 43. Cada sobre tiene 9 tarjetas.",
            ],
            "criterios": [
                ["Plantea la ecuación", "No identifica la incógnita.", "Escribe una ecuación incompleta.", "Plantea 4x + 7 = 43.", "Explica por qué cada término representa la situación."],
                ["Resuelve", "Prueba sin método.", "Despeja con errores.", "Obtiene x = 9.", "Justifica cada paso del despeje."],
                ["Comprueba e interpreta", "No verifica.", "Verifica con errores.", "Comprueba y explica la solución.", "Propone una situación semejante y la resuelve."],
            ],
        },
    },
    {
        "id": "mat-regularidad-2-05",
        "title": "Predicción de piezas en un mosaico modular",
        "grade": "2",
        "tarea": "Reconoce el patrón de piezas de un mosaico modular y predice cuántas piezas tendrá el módulo 12.",
        "evidencia": "Tabla de piezas, expresión del módulo n y predicción verificada para el módulo 12.",
        "apoyo": "Tabla con los tres primeros módulos y una marca para contar el aumento de piezas.",
        "student": {
            "reto": [
                "Un mosaico se arma con módulos cuadrados. El módulo 1 tiene 5 piezas y cada módulo siguiente agrega 4 piezas. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Módulo (n)", "1", "2", "3", "4", "5"],
                "rows": [["Piezas", "5", "9", "13", "17", "21"]],
            },
            "steps": [
                "Completa la tabla contando las piezas de cada módulo.",
                "Calcula cuántas piezas se agregan de un módulo al siguiente y comprueba si el aumento es constante.",
                "Escribe una expresión para las piezas del módulo n y compruébala con dos módulos.",
                "Usa la expresión para predecir el módulo 12 y verifica el resultado.",
            ],
            "entrega": [
                "Entrega la tabla, la expresión del módulo n y la predicción para el módulo 12 con su comprobación.",
            ],
        },
        "teacher": {
            "proposito": "Generaliza un patrón aritmético y lo usa para predecir un término lejano.",
            "evidencia": "Tabla correcta, diferencia 4, expresión a_n = 4n + 1 y módulo 12 con 49 piezas.",
            "secuencia": [
                ("Modelado breve (10 min).", "Cuenta con el grupo las piezas de los dos primeros módulos y escribe el aumento. Pregunta si se mantiene."),
                ("Práctica en parejas (20 min).", "Una persona completa la tabla y la otra busca la expresión. Verifican con el módulo 5 y predicen el 12."),
                ("Cierre (15 min).", "Pide explicar cómo pasar de la tabla a la expresión. Si suman 4 doce veces, compara con el cálculo directo."),
            ],
            "respuestas": [
                "La tabla es 5, 9, 13, 17 y 21 piezas.",
                "El aumento es constante: 4 piezas por módulo.",
                "Expresión: a_n = 5 + 4(n - 1) = 4n + 1.",
                "Módulo 12: a_12 = 4(12) + 1 = 49 piezas.",
            ],
            "criterios": [
                ["Reconoce el patrón", "No identifica el aumento.", "Completa la tabla con errores.", "Completa la tabla y señala la diferencia 4.", "Justifica que el patrón es aritmético."],
                ["Generaliza", "No escribe expresión.", "Escribe una expresión incorrecta.", "Obtiene a_n = 4n + 1.", "Explica la equivalencia entre la tabla y la expresión."],
                ["Predice", "No responde el módulo 12.", "Calcula con errores.", "Obtiene 49 piezas.", "Verifica y generaliza el procedimiento."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # mat-regularidad · 4.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "mat-regularidad-4-01",
        "title": "Área máxima de un panel con borde fijo",
        "grade": "4",
        "tarea": "Modela el área de un panel rectangular con perímetro fijo, encuentra el máximo y justifica las dimensiones elegidas.",
        "evidencia": "Expresión del área, tabla de valores, vértice identificado e interpretación de las dimensiones óptimas.",
        "apoyo": "Tabla de anchos y áreas y una recta para ubicar el máximo antes de usar el vértice.",
        "student": {
            "reto": [
                "Para un panel rectangular se dispone de 40 m de borde. Se quiere que el área sea la mayor posible. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Ancho x (m)", "4", "6", "8", "10", "12", "14", "16"],
                "rows": [["Área (m²)", "64", "84", "96", "100", "96", "84", "64"]],
            },
            "steps": [
                "Si el ancho es x, expresa el largo en función de x usando el perímetro de 40 m.",
                "Escribe la expresión del área y completa la tabla para los anchos indicados.",
                "Ubica el valor de x que produce el área máxima y compruébalo con la fórmula del vértice.",
                "Interpreta las dimensiones del panel y explica por qué el máximo ocurre en ese valor.",
            ],
            "entrega": [
                "Entrega la expresión del área, la tabla, el vértice con su interpretación y las dimensiones del panel de área máxima.",
            ],
        },
        "teacher": {
            "proposito": "Modela un área con una función cuadrática y usa el vértice para optimizar bajo una restricción.",
            "evidencia": "Área A = x(20 - x), máximo en x = 10 con 100 m² y panel cuadrado de 10 m por lado.",
            "secuencia": [
                ("Modelado breve (10 min).", "Escribe con el grupo el perímetro como 2x + 2l = 40 y despeja l. Muestra por qué el área es cuadrática."),
                ("Práctica en parejas (20 min).", "Una persona completa la tabla y la otra calcula el vértice. Comparan el máximo de la tabla con el de la fórmula."),
                ("Cierre (15 min).", "Pide explicar por qué el máximo está en x = 10. Si creen que siempre es el mayor ancho, vuelve a la tabla."),
            ],
            "respuestas": [
                "Perímetro: 2x + 2l = 40, entonces l = 20 - x.",
                "Área: A(x) = x(20 - x) = 20x - x² = -x² + 20x.",
                "Vértice: x = -20 / (2 · -1) = 10; A(10) = 10 · 10 = 100 m².",
                "El panel de área máxima es un cuadrado de 10 m por lado.",
            ],
            "criterios": [
                ["Modela el área", "No usa el perímetro.", "Confunde área y perímetro.", "Obtiene A = x(20 - x).", "Explica la restricción y el dominio 0 < x < 20."],
                ["Optimiza", "No ubica el máximo.", "Usa un valor sin justificar.", "Calcula el vértice y el área máxima.", "Relaciona tabla, fórmula y simetría."],
                ["Interpreta", "No da dimensiones.", "Da dimensiones incoherentes.", "Indica el panel de 10 m por lado.", "Justifica por qué el cuadrado maximiza el área."],
            ],
        },
    },
    {
        "id": "mat-regularidad-4-02",
        "title": "Modelos para una cadena de difusión simulada",
        "grade": "4",
        "tarea": "Reconoce una progresión geométrica en una cadena de difusión, escribe su expresión y predice la ronda 6.",
        "evidencia": "Tabla de nuevos informados, razón constante, expresión de la ronda n y predicción con una limitación del modelo.",
        "apoyo": "Tabla de las primeras rondas y un ejemplo de multiplicación por la razón antes de generalizar.",
        "student": {
            "reto": [
                "En una cadena de difusión simulada, 3 estudiantes cuentan el aviso a 2 personas nuevas cada uno en la primera ronda. En cada ronda siguiente, cada persona nueva hace lo mismo. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Ronda (n)", "1", "2", "3", "4", "5"],
                "rows": [["Nuevos informados", "3", "6", "12", "24", "48"]],
            },
            "steps": [
                "Completa la tabla multiplicando por la razón que corresponde a cada ronda.",
                "Calcula la razón entre rondas consecutivas y explica si es constante.",
                "Escribe una expresión para los nuevos informados en la ronda n y compruébala.",
                "Predice la ronda 6 y señala una limitación del modelo.",
            ],
            "entrega": [
                "Entrega la tabla, la razón, la expresión de la ronda n, la predicción para la ronda 6 y una limitación del modelo.",
            ],
        },
        "teacher": {
            "proposito": "Representa una progresión geométrica y la usa para predecir, reconociendo los límites del modelo.",
            "evidencia": "Razón 2, expresión a_n = 3 · 2^(n-1), ronda 6 con 96 nuevos informados y una limitación explicada.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo la primera y la segunda ronda y escribe la multiplicación por 2. Pregunta qué pasaría en la ronda 4."),
                ("Práctica en parejas (20 min).", "Una persona completa la tabla y la otra escribe la expresión. Verifican la ronda 5 y predicen la 6."),
                ("Cierre (15 min).", "Pide una limitación del modelo, por ejemplo que la población es finita. Relaciona la razón con el crecimiento."),
            ],
            "respuestas": [
                "Cada ronda duplica la anterior: la razón es 2.",
                "Expresión: a_n = 3 · 2^(n-1).",
                "Ronda 6: a_6 = 3 · 2^5 = 96 nuevos informados.",
                "Limitación: la cantidad de personas es finita y el modelo deja de ser válido cuando se agota la población.",
            ],
            "criterios": [
                ["Reconoce la razón", "No identifica la multiplicación.", "Confunde suma y multiplicación.", "Señala la razón 2 y completa la tabla.", "Explica por qué el crecimiento es geométrico."],
                ["Generaliza", "No escribe expresión.", "Escribe una expresión con errores.", "Obtiene a_n = 3 · 2^(n-1).", "Comprueba la expresión con varias rondas."],
                ["Predice y limita", "No predice.", "Calcula mal la ronda 6.", "Obtiene 96 y menciona una limitación.", "Argumenta cuándo el modelo deja de ser válido."],
            ],
        },
    },
    {
        "id": "mat-regularidad-4-03",
        "title": "El vértice de la trayectoria de un balón",
        "grade": "4",
        "tarea": "Analiza la trayectoria cuadrática de un balón, ubica el vértice y explica la altura máxima y los instantes de regreso.",
        "evidencia": "Tabla verificada, vértice calculado con su significado y explicación de los instantes de altura inicial.",
        "apoyo": "Recta de tiempo y plantilla para calcular el vértice a partir de los coeficientes.",
        "student": {
            "reto": [
                "Un balón se lanza en una simulación. Su altura h, en metros, después de t segundos se modela con h(t) = -5t² + 20t + 3. Los datos son simulados.",
            ],
            "table": {
                "headers": ["t (s)", "0", "1", "2", "3", "4"],
                "rows": [["h (m)", "3", "18", "23", "18", "3"]],
            },
            "steps": [
                "Completa y revisa la tabla sustituyendo cada valor de t en la expresión.",
                "Ubica el vértice de la parábola usando la tabla o la fórmula t = -b / (2a).",
                "Explica qué representan el vértice y los instantes en que la altura vuelve a 3 m.",
                "Señala una limitación del modelo, por ejemplo qué ocurre cuando el balón toca el suelo.",
            ],
            "entrega": [
                "Entrega la tabla completa, el vértice con su interpretación, los instantes de altura 3 m y una limitación del modelo.",
            ],
        },
        "teacher": {
            "proposito": "Interpreta el vértice de una función cuadrática como valor máximo en una trayectoria.",
            "evidencia": "Tabla correcta, vértice (2; 23), altura máxima 23 m e instantes t = 0 y t = 4.",
            "secuencia": [
                ("Modelado breve (10 min).", "Sustituye con el grupo t = 1 y t = 2. Muestra la fórmula del vértice con a = -5 y b = 20."),
                ("Práctica en parejas (20 min).", "Una persona calcula alturas y la otra ubica el vértice. Comprueban la simetría de la tabla."),
                ("Cierre (15 min).", "Pide explicar por qué la altura sube y luego baja. Si confunden el vértice, vuelve a la fórmula."),
            ],
            "respuestas": [
                "Tabla: t = 0, 1, 2, 3, 4 produce h = 3, 18, 23, 18, 3.",
                "Vértice: t = -20 / (2 · -5) = 2 s; h(2) = 23 m. Es la altura máxima.",
                "La altura vuelve a 3 m en t = 0 (inicio) y en t = 4 s (por simetría).",
                "Limitación: el modelo no describe el rebote ni el instante exacto en que el balón toca el suelo.",
            ],
            "criterios": [
                ["Completa la tabla", "No sustituye bien.", "Comete errores de cálculo.", "Obtiene 3, 18, 23, 18, 3.", "Verifica y relaciona la simetría con el vértice."],
                ["Ubica el vértice", "No lo identifica.", "Lo confunde con un punto cualquiera.", "Calcula t = 2 y h = 23.", "Explica que es el valor máximo."],
                ["Interpreta y limita", "No interpreta.", "Interpreta sin comprobar.", "Explica los instantes y una limitación.", "Evalúa la validez del modelo en el contexto."],
            ],
        },
    },
    {
        "id": "mat-regularidad-4-04",
        "title": "Pronóstico de una secuencia geométrica con reducción",
        "grade": "4",
        "tarea": "Analiza una secuencia geométrica que se reduce a la mitad, escribe su expresión y predice el paso 7.",
        "evidencia": "Tabla de valores, razón 1/2, expresión del paso n, predicción del paso 7 y suma de los primeros cinco valores.",
        "apoyo": "Tabla de los primeros pasos y una marca para dividir entre 2 antes de generalizar.",
        "student": {
            "reto": [
                "En un experimento simulado, una cantidad inicial de 64 está en el paso 1. En cada paso posterior se reduce a la mitad.",
            ],
            "table": {
                "headers": ["Paso (n)", "1", "2", "3", "4", "5"],
                "rows": [["Valor", "64", "32", "16", "8", "4"]],
            },
            "steps": [
                "Completa la tabla dividiendo entre 2 en cada paso.",
                "Calcula la razón entre pasos consecutivos y explica si es constante.",
                "Escribe una expresión para el valor del paso n y compruébala con dos pasos.",
                "Predice el paso 7 y calcula la suma de los primeros cinco valores.",
            ],
            "entrega": [
                "Entrega la tabla, la razón, la expresión del paso n, la predicción del paso 7 y la suma de los primeros cinco valores.",
            ],
        },
        "teacher": {
            "proposito": "Representa una progresión geométrica decreciente y la usa para predecir y sumar términos.",
            "evidencia": "Razón 1/2, expresión a_n = 64 · (1/2)^(n-1), paso 7 con 1 y suma de los primeros cinco valores igual a 124.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo el paso 3 y escribe la división entre 2. Pregunta cómo obtener el paso 6 sin escribir toda la lista."),
                ("Práctica en parejas (20 min).", "Una persona completa la tabla y la otra escribe la expresión. Verifican el paso 5 y predicen el 7."),
                ("Cierre (15 min).", "Pide la suma de los primeros cinco valores y compárala con la lista. Relaciona la razón con la reducción."),
            ],
            "respuestas": [
                "Cada paso es la mitad del anterior: la razón es 1/2.",
                "Expresión: a_n = 64 · (1/2)^(n-1).",
                "Paso 7: a_7 = 64 · (1/2)^6 = 1.",
                "Suma de los primeros cinco valores: 64 + 32 + 16 + 8 + 4 = 124.",
            ],
            "criterios": [
                ["Reconoce la razón", "No identifica la división.", "Confunde la razón.", "Señala la razón 1/2 y completa la tabla.", "Explica el comportamiento decreciente."],
                ["Generaliza", "No escribe expresión.", "Escribe una expresión incorrecta.", "Obtiene a_n = 64 · (1/2)^(n-1).", "Comprueba la expresión con varios pasos."],
                ["Predice y suma", "No predice ni suma.", "Calcula mal el paso 7 o la suma.", "Obtiene 1 y 124.", "Justifica ambos resultados y generaliza."],
            ],
        },
    },
    {
        "id": "mat-regularidad-4-05",
        "title": "Dos maneras de justificar el cruce de modelos",
        "grade": "4",
        "tarea": "Compara un modelo lineal y uno cuadrático, encuentra su cruce por tabla y por ecuación, y explica por qué coinciden.",
        "evidencia": "Tabla comparativa, ecuación cuadrática resuelta, cruce en x = 4 e interpretación del segundo valor.",
        "apoyo": "Tabla de ambos modelos y una recta para ubicar el cruce antes de resolver la ecuación.",
        "student": {
            "reto": [
                "Dos modelos simulados describen una cantidad: el modelo lineal L(x) = 2x + 8 y el modelo cuadrático Q(x) = x². Se busca en qué valor de x coinciden.",
            ],
            "table": {
                "headers": ["x", "0", "1", "2", "3", "4", "5", "6"],
                "rows": [
                    ["L(x) = 2x + 8", "8", "10", "12", "14", "16", "18", "20"],
                    ["Q(x) = x²", "0", "1", "4", "9", "16", "25", "36"],
                ],
            },
            "steps": [
                "Completa la tabla y localiza la columna en la que los dos modelos coinciden.",
                "Plantea la igualdad entre ambos modelos y resuélvela algebraicamente.",
                "Explica qué representa el segundo valor encontrado y por qué no aplica al contexto si x debe ser positivo.",
                "Compara los dos métodos y explica por qué llegan al mismo cruce.",
            ],
            "entrega": [
                "Entrega la tabla, la igualdad resuelta, el cruce en x = 4 y una explicación del segundo valor y de la equivalencia de métodos.",
            ],
        },
        "teacher": {
            "proposito": "Resuelve una intersección entre un modelo lineal y uno cuadrático y contrasta dos métodos de solución.",
            "evidencia": "Cruce en x = 4 con valor 16; ecuación x² - 2x - 8 = 0; explicación de x = -2 fuera del dominio positivo.",
            "secuencia": [
                ("Modelado breve (10 min).", "Ubica con el grupo el cruce en la tabla y escribe la igualdad. Muestra cómo llevarla a la forma x² - 2x - 8 = 0."),
                ("Práctica en parejas (20 min).", "Una persona resuelve por factorización y la otra por tabla. Comparan resultados y discuten el valor negativo."),
                ("Cierre (15 min).", "Pide explicar por qué ambos métodos coinciden. Si ignoran el valor negativo, pregunta si tiene sentido en el contexto."),
            ],
            "respuestas": [
                "En la tabla, ambos modelos valen 16 cuando x = 4.",
                "Igualando: 2x + 8 = x², entonces x² - 2x - 8 = 0.",
                "Factorizando: (x - 4)(x + 2) = 0, entonces x = 4 o x = -2.",
                "El cruce válido es x = 4; x = -2 no aplica si x representa una cantidad positiva.",
            ],
            "criterios": [
                ["Compara los modelos", "No completa la tabla.", "Confunde los valores.", "Ubica el cruce en x = 4.", "Explica el cruce con la tabla y con la ecuación."],
                ["Resuelve la igualdad", "No plantea la igualdad.", "Resuelve con errores.", "Obtiene x = 4 y x = -2.", "Justifica la factorización y descarta el valor no válido."],
                ["Interpreta", "No interpreta.", "Ignora el valor negativo.", "Explica el dominio y la equivalencia de métodos.", "Generaliza cuándo usar tabla o ecuación."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # mat-regularidad · 5.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "mat-regularidad-5-01",
        "title": "Optimización del costo de un puesto de exposición",
        "grade": "5",
        "tarea": "Modela la ganancia de un puesto de exposición con una función cuadrática, encuentra el máximo y sustenta la decisión.",
        "evidencia": "Expresión de la ganancia, tabla de valores, vértice con su interpretación y recomendación sustentada.",
        "apoyo": "Tabla de unidades y ganancias y una recta para ubicar el máximo antes de usar el vértice.",
        "student": {
            "reto": [
                "Un puesto de exposición simulada vende x unidades. La ganancia, en soles, se modela con P(x) = -2x² + 120x - 800. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Unidades x", "10", "20", "30", "40", "50"],
                "rows": [["Ganancia (S/)", "200", "800", "1000", "800", "200"]],
            },
            "steps": [
                "Completa la tabla evaluando la expresión en cada cantidad de unidades.",
                "Ubica el vértice de la parábola y explica qué representa para la ganancia.",
                "Comprueba el máximo con la fórmula del vértice y con la simetría de la tabla.",
                "Sustenta cuántas unidades conviene vender y qué ocurre si se venden más o menos.",
            ],
            "entrega": [
                "Entrega la tabla, el vértice con su interpretación, la cantidad óptima y una recomendación sustentada para el puesto.",
            ],
        },
        "teacher": {
            "proposito": "Optimiza una función cuadrática de ganancia y sustenta la decisión con el vértice y la simetría.",
            "evidencia": "Vértice en x = 30 con ganancia máxima de S/ 1000 y recomendación coherente.",
            "secuencia": [
                ("Modelado breve (10 min).", "Evalúa con el grupo P(20) y P(30). Muestra la fórmula del vértice con a = -2 y b = 120."),
                ("Práctica en parejas (20 min).", "Una persona completa la tabla y la otra calcula el vértice. Comparan el máximo de la tabla con el de la fórmula."),
                ("Cierre (15 min).", "Pide sustentar la cantidad óptima. Si eligen el mayor valor de la tabla sin analizar, pregunta qué pasa en x = 60."),
            ],
            "respuestas": [
                "Tabla: P(10) = 200; P(20) = 800; P(30) = 1000; P(40) = 800; P(50) = 200.",
                "Vértice: x = -120 / (2 · -2) = 30; P(30) = 1000.",
                "La ganancia máxima es S/ 1000 al vender 30 unidades.",
                "Vender más o menos de 30 reduce la ganancia por la forma de la parábola.",
            ],
            "criterios": [
                ["Modela y tabula", "No evalúa la expresión.", "Comete errores de cálculo.", "Completa la tabla correctamente.", "Relaciona la tabla con la forma cuadrática."],
                ["Optimiza", "No ubica el vértice.", "Usa un valor sin justificar.", "Calcula x = 30 y S/ 1000.", "Comprueba con fórmula y simetría."],
                ["Sustenta", "No recomienda.", "Recomienda sin datos.", "Sustenta la cantidad óptima.", "Evalúa escenarios y límites del modelo."],
            ],
        },
    },
    {
        "id": "mat-regularidad-5-02",
        "title": "Selección del dominio de un modelo de asistencia simulada",
        "grade": "5",
        "tarea": "Determina el dominio válido de un modelo cuadrático de asistencia y explica por qué ciertos valores no tienen sentido.",
        "evidencia": "Tabla de asistentes, raíces del modelo, dominio 0 <= t <= 12 y explicación del máximo y de los valores no válidos.",
        "apoyo": "Tabla de tiempos y asistentes y una recta para ubicar el inicio y el final del modelo.",
        "student": {
            "reto": [
                "La asistencia a una feria simulada después de t horas se modela con A(t) = -t² + 10t + 24. Solo tienen sentido los valores de t que producen asistentes no negativos. Los datos son simulados.",
            ],
            "table": {
                "headers": ["t (horas)", "0", "2", "4", "6", "8", "10", "12"],
                "rows": [["Asistentes", "24", "40", "48", "48", "40", "24", "0"]],
            },
            "steps": [
                "Completa la tabla evaluando el modelo en cada tiempo.",
                "Encuentra los valores de t en los que la asistencia es cero y explica qué representan.",
                "Define el dominio del modelo y justifica por qué no se usan tiempos negativos ni mayores que la segunda raíz.",
                "Ubica el máximo de asistencia y relaciónalo con el vértice.",
            ],
            "entrega": [
                "Entrega la tabla, las raíces, el dominio del modelo, el máximo con su interpretación y una justificación de los valores no válidos.",
            ],
        },
        "teacher": {
            "proposito": "Determina el dominio de validez de un modelo cuadrático y lo interpreta en el contexto.",
            "evidencia": "Raíces t = -2 y t = 12; dominio 0 <= t <= 12; máximo 49 asistentes en t = 5.",
            "secuencia": [
                ("Modelado breve (10 min).", "Evalúa con el grupo A(0) y A(12). Pregunta qué significa que la asistencia sea cero y por qué t no puede ser negativo."),
                ("Práctica en parejas (20 min).", "Una persona resuelve la ecuación A(t) = 0 y la otra completa la tabla. Comparan las raíces con el dominio."),
                ("Cierre (15 min).", "Pide justificar el dominio y el máximo. Si incluyen t > 12, pregunta qué asistentes daría el modelo."),
            ],
            "respuestas": [
                "Tabla: 24, 40, 48, 48, 40, 24 y 0 asistentes para t = 0 a 12.",
                "A(t) = 0 cuando -t² + 10t + 24 = 0, es decir (t - 12)(t + 2) = 0; raíces t = 12 y t = -2.",
                "Dominio válido: 0 <= t <= 12, porque t no puede ser negativo y después de 12 el modelo da asistentes negativos.",
                "El máximo es 49 asistentes en t = 5, el vértice de la parábola.",
            ],
            "criterios": [
                ["Evalúa el modelo", "No completa la tabla.", "Comete errores de cálculo.", "Completa la tabla correctamente.", "Relaciona los valores con la situación."],
                ["Encuentra el dominio", "No identifica raíces.", "Confunde una raíz.", "Obtiene t = 12 y t = -2 y el dominio.", "Justifica por qué el modelo deja de ser válido."],
                ["Interpreta el máximo", "No ubica el máximo.", "Lo confunde con un extremo.", "Identifica 49 asistentes en t = 5.", "Relaciona vértice, dominio y contexto."],
            ],
        },
    },
    {
        "id": "mat-regularidad-5-03",
        "title": "Validación de un modelo de crecimiento a partir de datos reservados",
        "grade": "5",
        "tarea": "Compara un modelo lineal y uno exponencial con datos reservados, calcula sus diferencias y elige el modelo que mejor describe el crecimiento.",
        "evidencia": "Tabla comparativa, cálculo de diferencias, elección del modelo y justificación con los datos.",
        "apoyo": "Tabla con los datos y los dos modelos, y una columna para anotar la diferencia en cada punto.",
        "student": {
            "reto": [
                "Se reservaron datos simulados de una población: 20, 30, 45, 67 y 100 para los pasos 0 a 4. Se comparan el modelo lineal L(n) = 10n + 20 y el exponencial E(n) = 20 · 1.5^n.",
            ],
            "table": {
                "headers": ["n", "0", "1", "2", "3", "4"],
                "rows": [
                    ["Datos", "20", "30", "45", "67", "100"],
                    ["Lineal", "20", "30", "40", "50", "60"],
                    ["Exponencial", "20", "30", "45", "67.5", "101.25"],
                ],
            },
            "steps": [
                "Completa la tabla comparando los datos con cada modelo.",
                "Calcula la diferencia entre los datos y cada modelo en cada paso.",
                "Decide qué modelo describe mejor el crecimiento y justifica con las diferencias.",
                "Explica una precaución al usar el modelo elegido para predecir pasos futuros.",
            ],
            "entrega": [
                "Entrega la tabla, las diferencias, la elección del modelo con su justificación y una precaución para predecir.",
            ],
        },
        "teacher": {
            "proposito": "Contrasta modelos lineal y exponencial con datos y sustenta la elección a partir de las diferencias.",
            "evidencia": "Diferencias del modelo exponencial cercanas a cero y del lineal crecientes; elección del exponencial con una precaución.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo las diferencias en n = 2 para ambos modelos. Muestra cómo una diferencia creciente revela un mal ajuste."),
                ("Práctica en parejas (20 min).", "Una persona completa la columna lineal y la otra la exponencial. Comparan las diferencias y discuten la elección."),
                ("Cierre (15 min).", "Pide una precaución para predecir. Si eligen un modelo sin justificar, vuelve a la tabla de diferencias."),
            ],
            "respuestas": [
                "Diferencias del modelo lineal: 0, 0, 5, 17 y 40; crecen con n.",
                "Diferencias del modelo exponencial: 0, 0, 0, -0.5 y -1.25; son muy pequeñas.",
                "El modelo exponencial describe mejor los datos porque sus diferencias se mantienen cercanas a cero.",
                "Precaución: no conviene predecir pasos muy lejanos sin nuevos datos, porque el crecimiento exponencial puede dejar de cumplirse.",
            ],
            "criterios": [
                ["Compara con datos", "No completa la tabla.", "Confunde los modelos.", "Completa la tabla y calcula diferencias.", "Interpreta el tamaño y la tendencia de las diferencias."],
                ["Elige el modelo", "Elige sin justificar.", "Justifica con un solo dato.", "Elige el exponencial con evidencia.", "Contrasta varios puntos y explica el descarte del lineal."],
                ["Precaución", "No menciona límites.", "Menciona un límite vago.", "Señala una precaución pertinente.", "Argumenta los riesgos de extrapolar."],
            ],
        },
    },
    {
        "id": "mat-regularidad-5-04",
        "title": "Informe sobre el efecto de cambiar un parámetro cuadrático",
        "grade": "5",
        "tarea": "Analiza cómo cambia la gráfica de y = ax² al variar el parámetro a y redacta un informe con conclusiones.",
        "evidencia": "Tabla comparativa para a = 1, 2 y 0.5, descripción del efecto de a y conclusiones del informe.",
        "apoyo": "Tabla de valores para tres valores de a y una cuadrícula para comparar las parábolas.",
        "student": {
            "reto": [
                "Se estudia la familia de funciones y = ax² para a = 1, a = 2 y a = 0.5 en el dominio -2 <= x <= 2. Los datos son simulados.",
            ],
            "table": {
                "headers": ["x", "-2", "-1", "0", "1", "2"],
                "rows": [
                    ["a = 1", "4", "1", "0", "1", "4"],
                    ["a = 2", "8", "2", "0", "2", "8"],
                    ["a = 0.5", "2", "0.5", "0", "0.5", "2"],
                ],
            },
            "steps": [
                "Completa la tabla evaluando cada función en los valores de x indicados.",
                "Compara las tres parábolas y describe qué cambia y qué permanece igual al variar a.",
                "Explica el efecto de un valor mayor o menor de a en la apertura de la parábola.",
                "Redacta una conclusión sobre el efecto del parámetro a y su significado.",
            ],
            "entrega": [
                "Entrega la tabla, una descripción del efecto de a, una conclusión y una comparación entre las tres parábolas.",
            ],
        },
        "teacher": {
            "proposito": "Analiza el efecto del parámetro a en una familia cuadrática y lo comunica en un informe.",
            "evidencia": "Tabla correcta; todas pasan por (0, 0); mayor |a| produce parábola más estrecha; a > 0 abre hacia arriba.",
            "secuencia": [
                ("Modelado breve (10 min).", "Evalúa con el grupo x = 2 en las tres funciones. Pregunta qué permanece igual y qué cambia."),
                ("Práctica en parejas (20 min).", "Una persona completa la tabla y la otra describe las diferencias. Juntos redactan una conclusión."),
                ("Cierre (15 min).", "Pide comparar la apertura de las parábolas. Si confunden a con el vértice, vuelve a la tabla."),
            ],
            "respuestas": [
                "Todas las parábolas pasan por el vértice (0, 0).",
                "Al aumentar a de 1 a 2, los valores de y se duplican y la parábola se hace más estrecha.",
                "Al disminuir a de 1 a 0.5, los valores de y se reducen a la mitad y la parábola se hace más amplia.",
                "Conclusión: a controla la apertura y la escala vertical; si a > 0, la parábola abre hacia arriba.",
            ],
            "criterios": [
                ["Completa la tabla", "No evalúa las funciones.", "Comete errores de cálculo.", "Completa las tres filas correctamente.", "Verifica la simetría y el vértice común."],
                ["Describe el efecto de a", "No describe cambios.", "Confunde a con el desplazamiento.", "Explica la apertura y la escala.", "Relaciona el valor de a con la forma y el signo."],
                ["Comunica conclusiones", "No concluye.", "Conclusión sin evidencia.", "Concluye con base en la tabla.", "Redacta un informe claro y fundamentado."],
            ],
        },
    },
    {
        "id": "mat-regularidad-5-05",
        "title": "Contraejemplo para una afirmación sobre tasas de cambio",
        "grade": "5",
        "tarea": "Evalúa una afirmación sobre tasas de cambio constantes, construye un contraejemplo con y = x² y explica por qué la afirmación es falsa.",
        "evidencia": "Tabla de valores, cálculo de tasas en dos intervalos, contraejemplo y explicación de cuándo la afirmación sería cierta.",
        "apoyo": "Tabla de x e y y una recta para comparar los aumentos entre intervalos iguales.",
        "student": {
            "reto": [
                "Una estudiante afirma: «En toda función cuadrática, la tasa de cambio entre dos intervalos de igual longitud es la misma». Se pide comprobarlo con y = x². Los datos son simulados.",
            ],
            "table": {
                "headers": ["x", "0", "1", "2", "3"],
                "rows": [["y = x²", "0", "1", "4", "9"]],
            },
            "steps": [
                "Completa la tabla de y = x² para los valores de x indicados.",
                "Calcula la tasa de cambio promedio entre x = 0 y x = 1, y entre x = 1 y x = 2.",
                "Compara las dos tasas y construye un contraejemplo para la afirmación.",
                "Explica qué tipo de funciones sí tienen tasa de cambio constante y por qué.",
            ],
            "entrega": [
                "Entrega la tabla, el cálculo de las dos tasas, el contraejemplo y una explicación de qué funciones tienen tasa constante.",
            ],
        },
        "teacher": {
            "proposito": "Evalúa una afirmación matemática con un contraejemplo y distingue el cambio constante del no constante.",
            "evidencia": "Tasas 1 y 3 para y = x²; la afirmación es falsa; solo las funciones lineales tienen tasa de cambio constante.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo la tasa entre x = 0 y x = 1. Muestra cómo se obtiene la tasa promedio."),
                ("Práctica en parejas (20 min).", "Una persona calcula la segunda tasa y la otra compara. Juntos redactan el contraejemplo."),
                ("Cierre (15 min).", "Pide explicar qué funciones sí cumplen la afirmación. Si generalizan desde un solo intervalo, vuelve a la tabla."),
            ],
            "respuestas": [
                "Tabla: y = 0, 1, 4 y 9 para x = 0, 1, 2 y 3.",
                "Tasa entre x = 0 y x = 1: (1 - 0) / (1 - 0) = 1.",
                "Tasa entre x = 1 y x = 2: (4 - 1) / (2 - 1) = 3.",
                "Las tasas son distintas (1 y 3), así que la afirmación es falsa. Solo las funciones lineales tienen tasa de cambio constante.",
            ],
            "criterios": [
                ["Calcula tasas", "No calcula.", "Confunde la tasa con un valor de y.", "Obtiene 1 y 3.", "Interpreta la tasa como cambio por unidad."],
                ["Construye el contraejemplo", "No refuta la afirmación.", "Usa un caso que no la contradice.", "Muestra que 1 y 3 son distintas y refuta.", "Explica por qué el contraejemplo es suficiente."],
                ["Explica el alcance", "No distingue tipos de función.", "Confunde lineal y cuadrática.", "Indica que solo la lineal tiene tasa constante.", "Argumenta con ejemplos y generaliza."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # mat-cantidad · 2.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "mat-cantidad-2-02",
        "grade": "2",
        "tarea": "Usa fracciones equivalentes para repartir una cinta en tramos iguales y explica por qué dos fracciones representan la misma cantidad.",
        "evidencia": "Tabla de tramos, equivalencia 3/4 = 6/8 y explicación del reparto en seis tramos.",
        "apoyo": "Recta numérica dividida en octavos y un ejemplo de equivalencia con otra fracción.",
        "student": {
            "reto": [
                "Se tienen 3/4 de metro de cinta para repartir en tramos de 1/8 de metro. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Tramos", "1", "2", "3", "4", "5", "6"],
                "rows": [["Cinta usada (m)", "1/8", "2/8", "3/8", "4/8", "5/8", "6/8"]],
            },
            "steps": [
                "Completa la tabla sumando 1/8 por cada tramo.",
                "Escribe qué fracción de metro se usa con 6 tramos y compárala con 3/4.",
                "Explica por qué 3/4 y 6/8 representan la misma cantidad.",
                "Indica cuántos tramos de 1/8 se obtienen de 3/4 de metro y verifica con la tabla.",
            ],
            "entrega": [
                "Entrega la tabla completa, la equivalencia 3/4 = 6/8 y la cantidad de tramos obtenidos.",
            ],
        },
        "teacher": {
            "proposito": "Reconoce fracciones equivalentes y las usa para repartir una cantidad en tramos iguales.",
            "evidencia": "Tabla correcta, equivalencia 3/4 = 6/8 y respuesta de 6 tramos.",
            "secuencia": [
                ("Modelado breve (10 min).", "Divide con el grupo una recta en octavos y ubica 3/4. Pregunta cuántos octavos equivalen a 3/4."),
                ("Práctica en parejas (20 min).", "Una persona completa la tabla y la otra comprueba la equivalencia con la recta. Luego comparan sus resultados."),
                ("Cierre (15 min).", "Pide explicar por qué 6/8 y 3/4 son la misma cantidad. Si cuentan tramos sin relacionar, vuelve a la recta."),
            ],
            "respuestas": [
                "La tabla muestra 1/8, 2/8, 3/8, 4/8, 5/8 y 6/8 de metro.",
                "6 tramos usan 6/8 de metro.",
                "3/4 = 6/8 porque multiplicar numerador y denominador por 2 conserva la cantidad.",
                "De 3/4 de metro se obtienen 6 tramos de 1/8.",
            ],
            "criterios": [
                ["Completa la tabla", "No suma fracciones.", "Confunde el numerador y el denominador.", "Completa la tabla con 1/8 por tramo.", "Explica el patrón de la tabla."],
                ["Reconoce equivalencias", "No relaciona las fracciones.", "Afirma sin justificar.", "Muestra que 3/4 = 6/8.", "Justifica la equivalencia con la recta o la multiplicación."],
                ["Resuelve el reparto", "No responde.", "Cuenta mal los tramos.", "Obtiene 6 tramos.", "Verifica el reparto con la tabla y la equivalencia."],
            ],
        },
    },
    {
        "id": "mat-cantidad-2-03",
        "grade": "2",
        "tarea": "Calcula el precio unitario de dos presentaciones de arroz y decide cuál conviene comprar.",
        "evidencia": "Precio por kilogramo de cada presentación y decisión justificada con la comparación.",
        "apoyo": "Tabla con masa y precio y un ejemplo de precio unitario con otros datos.",
        "student": {
            "reto": [
                "En la feria se venden dos presentaciones de arroz: una bolsa de 750 g por S/ 6.00 y una bolsa de 1 kg por S/ 7.50. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Presentación", "Masa (kg)", "Precio (S/)"],
                "rows": [["Bolsa pequeña", "0.75", "6.00"], ["Bolsa grande", "1", "7.50"]],
            },
            "steps": [
                "Convierte la masa de la bolsa pequeña a kilogramos.",
                "Calcula el precio por kilogramo de cada presentación.",
                "Compara los precios unitarios y decide cuál conviene.",
                "Explica cuánto se ahorra por kilogramo al elegir la presentación más conveniente.",
            ],
            "entrega": [
                "Entrega el precio por kilogramo de cada bolsa, la comparación y la decisión con el ahorro por kilogramo.",
            ],
        },
        "teacher": {
            "proposito": "Compara presentaciones usando el precio unitario y sustenta una decisión de compra.",
            "evidencia": "Precio unitario de S/ 8.00 y S/ 7.50 por kilogramo, con decisión por la bolsa grande.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo el precio por kilogramo de una bolsa de 500 g. Muestra por qué conviene dividir el precio entre la masa."),
                ("Práctica en parejas (20 min).", "Una persona calcula la bolsa pequeña y la otra la grande. Comparan y verifican la diferencia."),
                ("Cierre (15 min).", "Pide decidir y explicar el ahorro. Si comparan solo precios totales, pregunta qué pasa con la masa."),
            ],
            "respuestas": [
                "La bolsa pequeña tiene 0.75 kg.",
                "Bolsa pequeña: 6.00 / 0.75 = S/ 8.00 por kg.",
                "Bolsa grande: 7.50 / 1 = S/ 7.50 por kg.",
                "Conviene la bolsa grande; se ahorra S/ 0.50 por kilogramo.",
            ],
            "criterios": [
                ["Convierte unidades", "No convierte la masa.", "Convierte con errores.", "Usa 0.75 kg y 1 kg.", "Explica la equivalencia entre gramos y kilogramos."],
                ["Calcula el precio unitario", "No divide.", "Divide con errores.", "Obtiene S/ 8.00 y S/ 7.50 por kg.", "Verifica los cálculos con la masa total."],
                ["Decide y justifica", "Elige sin comparar.", "Compara solo el precio total.", "Elige la bolsa grande con el ahorro.", "Generaliza el uso del precio unitario."],
            ],
        },
    },
    {
        "id": "mat-cantidad-2-04",
        "grade": "2",
        "tarea": "Distribuye un presupuesto de meriendas usando porcentajes y calcula el monto que queda.",
        "evidencia": "Tabla de porcentajes y montos, cálculo del 35 % restante y explicación del presupuesto.",
        "apoyo": "Tabla de porcentajes y un ejemplo de cálculo del 10 % antes de resolver.",
        "student": {
            "reto": [
                "Para las meriendas de una actividad se dispone de S/ 80. Se usa 25 % en frutas y 40 % en sándwiches. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Uso", "Porcentaje", "Monto (S/)"],
                "rows": [["Frutas", "25 %", "20"], ["Sándwiches", "40 %", "32"], ["Queda", "35 %", "28"]],
            },
            "steps": [
                "Calcula el monto destinado a frutas y a sándwiches.",
                "Suma los porcentajes usados y encuentra el porcentaje que queda.",
                "Calcula el monto que queda del presupuesto.",
                "Verifica que los tres montos sumen S/ 80.",
            ],
            "entrega": [
                "Entrega la tabla con los montos, el porcentaje restante y la comprobación de que el total es S/ 80.",
            ],
        },
        "teacher": {
            "proposito": "Calcula porcentajes de un presupuesto y usa el complemento para hallar lo que queda.",
            "evidencia": "Montos S/ 20 y S/ 32, 35 % restante y S/ 28, con suma total de S/ 80.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo el 10 % de 80 y luego el 25 %. Relaciona el porcentaje con la fracción del total."),
                ("Práctica en parejas (20 min).", "Una persona calcula los montos y la otra el porcentaje restante. Verifican la suma total."),
                ("Cierre (15 min).", "Pide comprobar que todo suma 80. Si olvidan el restante, pregunta qué parte del presupuesto no se ha usado."),
            ],
            "respuestas": [
                "Frutas: 25 % de 80 = S/ 20.",
                "Sándwiches: 40 % de 80 = S/ 32.",
                "Porcentaje usado: 25 % + 40 % = 65 %; queda 35 %.",
                "Queda 35 % de 80 = S/ 28. La suma 20 + 32 + 28 = 80.",
            ],
            "criterios": [
                ["Calcula porcentajes", "No calcula.", "Confunde el porcentaje con el monto.", "Obtiene S/ 20 y S/ 32.", "Explica el procedimiento para cualquier porcentaje."],
                ["Usa el complemento", "No halla el restante.", "Resta mal los porcentajes.", "Obtiene 35 % y S/ 28.", "Justifica por qué los porcentajes deben sumar 100 %."],
                ["Verifica", "No comprueba.", "Comprueba con errores.", "Verifica que la suma es S/ 80.", "Interpreta el presupuesto completo."],
            ],
        },
    },
    {
        "id": "mat-cantidad-2-05",
        "grade": "2",
        "tarea": "Compara mediciones repetidas de una longitud, calcula la media y el rango, y explica la dispersión de los datos.",
        "evidencia": "Suma, media y rango de cinco mediciones, con una interpretación de la variación.",
        "apoyo": "Tabla de mediciones y una recta para ubicar el menor y el mayor valor.",
        "student": {
            "reto": [
                "Cinco estudiantes midieron la misma cinta y obtuvieron: 12.4 cm, 12.5 cm, 12.3 cm, 12.6 cm y 12.4 cm. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Medición", "1", "2", "3", "4", "5"],
                "rows": [["Longitud (cm)", "12.4", "12.5", "12.3", "12.6", "12.4"]],
            },
            "steps": [
                "Suma las cinco mediciones y calcula la media.",
                "Identifica la medición menor y la mayor, y calcula el rango.",
                "Explica qué indica el rango sobre la dispersión de las mediciones.",
                "Decide si las mediciones son cercanas entre sí y justifica.",
            ],
            "entrega": [
                "Entrega la suma, la media, el rango y una explicación de la dispersión de las mediciones.",
            ],
        },
        "teacher": {
            "proposito": "Calcula medidas de tendencia central y de dispersión en datos repetidos y las interpreta.",
            "evidencia": "Suma 62.2, media 12.44 cm, rango 0.3 cm y explicación de la dispersión.",
            "secuencia": [
                ("Modelado breve (10 min).", "Suma con el grupo las dos primeras mediciones y muestra cómo obtener la media. Señala el menor y el mayor."),
                ("Práctica en parejas (20 min).", "Una persona calcula la media y la otra el rango. Comparan y discuten si los datos son cercanos."),
                ("Cierre (15 min).", "Pide interpretar el rango. Si confunden media con rango, vuelve a la recta de valores."),
            ],
            "respuestas": [
                "Suma: 12.4 + 12.5 + 12.3 + 12.6 + 12.4 = 62.2 cm.",
                "Media: 62.2 / 5 = 12.44 cm.",
                "Rango: 12.6 - 12.3 = 0.3 cm.",
                "Las mediciones son cercanas; el rango pequeño indica poca dispersión.",
            ],
            "criterios": [
                ["Calcula la media", "No suma.", "Divide con errores.", "Obtiene 12.44 cm.", "Explica el significado de la media."],
                ["Calcula el rango", "No identifica extremos.", "Resta mal.", "Obtiene 0.3 cm.", "Relaciona el rango con la dispersión."],
                ["Interpreta", "No interpreta.", "Interpreta sin datos.", "Explica la cercanía de las mediciones.", "Compara con otra serie de datos."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # mat-cantidad · 3.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "mat-cantidad-3-02",
        "grade": "3",
        "tarea": "Calcula el interés simple de un fondo de aula para distintos plazos y explica cómo cambia el monto acumulado.",
        "evidencia": "Tabla de interés por meses, cálculo para 9 meses y explicación del monto acumulado.",
        "apoyo": "Tabla de meses e intereses y un ejemplo resuelto con otro capital antes de calcular.",
        "student": {
            "reto": [
                "Un fondo de aula deposita S/ 600 a una tasa de interés simple de 8 % anual. Se quiere conocer el interés en distintos meses. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Meses", "0", "3", "6", "9", "12"],
                "rows": [["Interés (S/)", "0", "12", "24", "36", "48"]],
            },
            "steps": [
                "Identifica el capital, la tasa anual y la relación entre meses y años.",
                "Completa la tabla de interés para 3, 6, 9 y 12 meses.",
                "Calcula el interés y el monto acumulado a los 9 meses.",
                "Explica por qué el interés crece de forma constante con el tiempo.",
            ],
            "entrega": [
                "Entrega la tabla, el interés y el monto a los 9 meses, y una explicación del crecimiento del interés simple.",
            ],
        },
        "teacher": {
            "proposito": "Aplica la fórmula de interés simple y distingue interés de monto acumulado.",
            "evidencia": "Interés de S/ 36 a los 9 meses, monto de S/ 636 y tabla correcta.",
            "secuencia": [
                ("Modelado breve (10 min).", "Escribe con el grupo I = C · r · t y muestra por qué 9 meses es 9/12 de año. Calcula un plazo corto."),
                ("Práctica en parejas (20 min).", "Una persona completa la tabla y la otra calcula el monto acumulado. Comparan y verifican unidades."),
                ("Cierre (15 min).", "Pide explicar por qué el interés crece igual cada trimestre. Si confunden interés con monto, vuelve a la fórmula."),
            ],
            "respuestas": [
                "Capital S/ 600, tasa 8 % anual y t en años.",
                "Interés a 9 meses: 600 · 0.08 · 9/12 = S/ 36.",
                "Monto acumulado: 600 + 36 = S/ 636.",
                "El interés simple crece de forma constante porque se calcula siempre sobre el capital inicial.",
            ],
            "criterios": [
                ["Aplica la fórmula", "No usa la tasa.", "Confunde meses y años.", "Calcula I = C · r · t correctamente.", "Explica cada variable y sus unidades."],
                ["Completa la tabla", "No completa.", "Comete errores de cálculo.", "Obtiene 12, 24, 36 y 48.", "Relaciona el interés con el plazo."],
                ["Distingue interés y monto", "Los confunde.", "Suma mal.", "Obtiene S/ 36 y S/ 636.", "Explica la diferencia y el crecimiento constante."],
            ],
        },
    },
    {
        "id": "mat-cantidad-3-03",
        "grade": "3",
        "tarea": "Ajusta una receta proporcional a la cantidad de personas y determina cuántas raciones se pueden preparar con los ingredientes disponibles.",
        "evidencia": "Tabla escalada, identificación del ingrediente limitante y decisión de 8 personas.",
        "apoyo": "Tabla de proporciones y una pregunta guía sobre qué ingrediente se agota primero.",
        "student": {
            "reto": [
                "Una receta para 4 personas usa 3 tazas de arroz y 2 tazas de frijol. Para una actividad solo hay 6 tazas de arroz. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Personas", "4", "8", "10"],
                "rows": [["Tazas de arroz", "3", "6", "7.5"], ["Tazas de frijol", "2", "4", "5"]],
            },
            "steps": [
                "Completa la tabla escalando los ingredientes para 8 y 10 personas.",
                "Compara las tazas de arroz necesarias con las 6 disponibles.",
                "Identifica qué ingrediente limita la preparación y explica por qué.",
                "Decide cuántas raciones se pueden preparar y justifica con la tabla.",
            ],
            "entrega": [
                "Entrega la tabla, el ingrediente limitante y la decisión de cuántas raciones se pueden preparar.",
            ],
        },
        "teacher": {
            "proposito": "Resuelve un problema de proporcionalidad con una restricción y justifica la solución con el ingrediente limitante.",
            "evidencia": "Tabla correcta, arroz insuficiente para 10 personas y decisión de 8 raciones.",
            "secuencia": [
                ("Modelado breve (10 min).", "Escala con el grupo la receta para 8 personas. Pregunta qué pasa si se intenta para 10 con 6 tazas de arroz."),
                ("Práctica en parejas (20 min).", "Una persona completa la tabla y la otra identifica la restricción. Comparan y verifican las raciones."),
                ("Cierre (15 min).", "Pide justificar por qué son 8 y no 10. Si ignoran la restricción, vuelve a la tabla de ingredientes."),
            ],
            "respuestas": [
                "Para 8 personas se necesitan 6 tazas de arroz y 4 de frijol.",
                "Para 10 personas se necesitarían 7.5 tazas de arroz y 5 de frijol.",
                "El arroz es el ingrediente limitante: solo hay 6 tazas.",
                "Se pueden preparar 8 raciones; para 10 faltaría arroz.",
            ],
            "criterios": [
                ["Escala la receta", "No usa la proporción.", "Escala con errores.", "Completa la tabla para 8 y 10.", "Explica el factor de escala."],
                ["Identifica la restricción", "No compara.", "Confunde el ingrediente limitante.", "Señala el arroz como límite.", "Justifica con los datos disponibles."],
                ["Decide y verifica", "No decide.", "Decide sin justificar.", "Concluye 8 raciones.", "Verifica con ambos ingredientes."],
            ],
        },
    },
    {
        "id": "mat-cantidad-3-04",
        "grade": "3",
        "tarea": "Expresa cantidades muy pequeñas en notación científica y compara sus órdenes de magnitud.",
        "evidencia": "Conversión de tres cantidades, comparación de exponentes y explicación del orden de magnitud.",
        "apoyo": "Tabla de potencias de 10 y un ejemplo de desplazamiento de la coma decimal.",
        "student": {
            "reto": [
                "En un laboratorio simulado se registran cantidades muy pequeñas: 0.00045 g, 0.0000032 g y 0.000000089 g. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Cantidad", "0.00045", "0.0000032", "0.000000089"],
                "rows": [["Notación científica", "4.5 × 10^-4", "3.2 × 10^-6", "8.9 × 10^-8"]],
            },
            "steps": [
                "Cuenta los lugares que se desplaza la coma para escribir cada cantidad entre 1 y 10.",
                "Expresa cada cantidad en notación científica y completa la tabla.",
                "Compara los exponentes y ordena las cantidades de menor a mayor.",
                "Explica qué indica el exponente sobre el orden de magnitud.",
            ],
            "entrega": [
                "Entrega la tabla, el orden de las cantidades y una explicación del significado del exponente.",
            ],
        },
        "teacher": {
            "proposito": "Expresa cantidades pequeñas en notación científica y compara sus órdenes de magnitud.",
            "evidencia": "Conversiones correctas, orden 8.9 × 10^-8 < 3.2 × 10^-6 < 4.5 × 10^-4 y explicación del exponente.",
            "secuencia": [
                ("Modelado breve (10 min).", "Escribe con el grupo 0.00045 moviendo la coma paso a paso. Relaciona el número de lugares con el exponente."),
                ("Práctica en parejas (20 min).", "Una persona convierte las cantidades y la otra las ordena. Comparan y verifican los exponentes."),
                ("Cierre (15 min).", "Pide explicar qué significa un exponente más negativo. Si confunden el signo, vuelve a la tabla de potencias."),
            ],
            "respuestas": [
                "0.00045 = 4.5 × 10^-4.",
                "0.0000032 = 3.2 × 10^-6.",
                "0.000000089 = 8.9 × 10^-8.",
                "El orden de menor a mayor es 8.9 × 10^-8, 3.2 × 10^-6 y 4.5 × 10^-4; un exponente más negativo indica una cantidad menor.",
            ],
            "criterios": [
                ["Convierte", "No desplaza la coma.", "Cuenta mal los lugares.", "Convierte las tres cantidades.", "Explica el procedimiento con potencias de 10."],
                ["Compara y ordena", "No ordena.", "Ordena por la mantisa.", "Ordena correctamente por exponente.", "Justifica el orden con los exponentes."],
                ["Interpreta", "No interpreta.", "Confunde el signo del exponente.", "Explica el orden de magnitud.", "Relaciona la notación con el contexto."],
            ],
        },
    },
    {
        "id": "mat-cantidad-3-05",
        "grade": "3",
        "tarea": "Convierte decimales periódicos en fracciones y justifica la equivalencia con un procedimiento algebraico.",
        "evidencia": "Conversiones de 0.333..., 0.666... y 0.111..., con el procedimiento y la verificación.",
        "apoyo": "Ejemplo resuelto de 0.111... y una plantilla para restar las dos expresiones.",
        "student": {
            "reto": [
                "Se estudian tres decimales periódicos simulados: 0.333..., 0.666... y 0.111... Se busca su fracción equivalente.",
            ],
            "table": {
                "headers": ["Decimal", "0.333...", "0.666...", "0.111..."],
                "rows": [["Fracción", "1/3", "2/3", "1/9"]],
            },
            "steps": [
                "Llama x al decimal 0.333... y multiplica por 10 para desplazar el periodo.",
                "Resta las dos expresiones y despeja x.",
                "Repite el procedimiento para 0.666... y 0.111...",
                "Verifica cada fracción dividiendo el numerador entre el denominador.",
            ],
            "entrega": [
                "Entrega las tres conversiones con el procedimiento y la verificación de cada fracción.",
            ],
        },
        "teacher": {
            "proposito": "Convierte decimales periódicos en fracciones y justifica la equivalencia con un procedimiento algebraico.",
            "evidencia": "1/3, 2/3 y 1/9 obtenidas y verificadas por división.",
            "secuencia": [
                ("Modelado breve (10 min).", "Resuelve con el grupo 0.333... paso a paso. Muestra por qué 10x - x elimina el periodo."),
                ("Práctica en parejas (20 min).", "Una persona convierte 0.666... y la otra 0.111.... Comparan y verifican con la división."),
                ("Cierre (15 min).", "Pide explicar el procedimiento. Si solo memorizan resultados, vuelve a la resta de expresiones."),
            ],
            "respuestas": [
                "x = 0.333...; 10x = 3.333...; 9x = 3; x = 1/3.",
                "x = 0.666...; 10x = 6.666...; 9x = 6; x = 2/3.",
                "x = 0.111...; 10x = 1.111...; 9x = 1; x = 1/9.",
                "Verificación: 1 ÷ 3 = 0.333...; 2 ÷ 3 = 0.666...; 1 ÷ 9 = 0.111...",
            ],
            "criterios": [
                ["Aplica el procedimiento", "No plantea la ecuación.", "Resta mal las expresiones.", "Obtiene 1/3, 2/3 y 1/9.", "Justifica cada paso del procedimiento."],
                ["Convierte", "No convierte.", "Convierte solo un caso.", "Convierte los tres decimales.", "Generaliza para otros periódicos."],
                ["Verifica", "No verifica.", "Verifica con errores.", "Comprueba por división.", "Explica por qué la verificación confirma la equivalencia."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # mat-cantidad · 4.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "mat-cantidad-4-02",
        "grade": "4",
        "tarea": "Analiza el error de redondeo al cortar varias piezas de madera y decide si la aproximación elegida es aceptable.",
        "evidencia": "Comparación entre medida exacta y redondeada, error total y decisión justificada.",
        "apoyo": "Tabla de medidas exactas y redondeadas y un ejemplo de error por pieza.",
        "student": {
            "reto": [
                "Se necesitan 7 piezas de 1.35 m de madera. Al redondear cada medida a 1.4 m se acumula un error. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Corte", "Medida exacta (m)", "Medida redondeada (m)"],
                "rows": [["7 piezas", "9.45", "9.8"]],
            },
            "steps": [
                "Calcula la longitud total con la medida exacta y con la redondeada.",
                "Encuentra la diferencia entre ambos totales.",
                "Explica cuánto aporta cada pieza al error acumulado.",
                "Decide si el redondeo es aceptable para el corte y justifica.",
            ],
            "entrega": [
                "Entrega los dos totales, la diferencia, el error por pieza y una decisión justificada sobre el redondeo.",
            ],
        },
        "teacher": {
            "proposito": "Evalúa el error de redondeo acumulado y decide si una aproximación es aceptable.",
            "evidencia": "Totales 9.45 m y 9.8 m, diferencia 0.35 m y error de 0.05 m por pieza.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo el error de una pieza al redondear 1.35 a 1.4. Pregunta qué ocurre al repetir 7 veces."),
                ("Práctica en parejas (20 min).", "Una persona calcula los totales y la otra el error acumulado. Comparan y discuten la aceptabilidad."),
                ("Cierre (15 min).", "Pide decidir si el redondeo es aceptable. Si lo ignoran, pregunta cuánto material sobra o falta."),
            ],
            "respuestas": [
                "Total exacto: 7 · 1.35 = 9.45 m.",
                "Total redondeado: 7 · 1.4 = 9.8 m.",
                "Diferencia: 9.8 - 9.45 = 0.35 m.",
                "El error es 0.05 m por pieza; conviene usar la medida exacta si el corte requiere precisión.",
            ],
            "criterios": [
                ["Calcula totales", "No multiplica.", "Comete errores.", "Obtiene 9.45 m y 9.8 m.", "Interpreta ambos totales."],
                ["Calcula el error", "No resta.", "Resta mal.", "Obtiene 0.35 m y 0.05 m por pieza.", "Distingue error total y error unitario."],
                ["Decide", "No decide.", "Decide sin justificar.", "Justifica con el error.", "Evalúa la tolerancia del corte."],
            ],
        },
    },
    {
        "id": "mat-cantidad-4-03",
        "grade": "4",
        "tarea": "Calcula velocidades medias en dos tramos y explica por qué no se puede promediar directamente las velocidades.",
        "evidencia": "Velocidades por tramo, velocidad media total y explicación de la ponderación por tiempo.",
        "apoyo": "Tabla de distancia, tiempo y velocidad y un ejemplo de promedio ponderado.",
        "student": {
            "reto": [
                "Un vehículo recorre el tramo A de 100 km en 1 h y el tramo B de 100 km en 4 h. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Tramo", "Distancia (km)", "Tiempo (h)", "Velocidad (km/h)"],
                "rows": [["A", "100", "1", "100"], ["B", "100", "4", "25"], ["Total", "200", "5", "40"]],
            },
            "steps": [
                "Calcula la velocidad de cada tramo dividiendo la distancia entre el tiempo.",
                "Suma distancias y tiempos para obtener la velocidad media total.",
                "Calcula el promedio simple de 100 y 25 y compáralo con la velocidad media.",
                "Explica por qué el promedio simple no representa la velocidad media del recorrido.",
            ],
            "entrega": [
                "Entrega las velocidades por tramo, la velocidad media total y la explicación de por qué difiere del promedio simple.",
            ],
        },
        "teacher": {
            "proposito": "Calcula la velocidad media de un recorrido y distingue el promedio ponderado del promedio simple.",
            "evidencia": "Velocidades 100 y 25 km/h, velocidad media total 40 km/h y explicación de la ponderación.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo la velocidad del tramo A y del tramo B. Pregunta si la media total es 62.5 km/h."),
                ("Práctica en parejas (20 min).", "Una persona calcula la velocidad media total y la otra el promedio simple. Comparan y discuten la diferencia."),
                ("Cierre (15 min).", "Pide explicar por qué se pondera por tiempo. Si suman velocidades, vuelve a la tabla de distancias y tiempos."),
            ],
            "respuestas": [
                "Tramo A: 100 / 1 = 100 km/h.",
                "Tramo B: 100 / 4 = 25 km/h.",
                "Velocidad media total: 200 / 5 = 40 km/h.",
                "El promedio simple (62.5 km/h) no sirve porque el vehículo tardó mucho más en el tramo lento; la media se pondera por el tiempo.",
            ],
            "criterios": [
                ["Calcula velocidades", "No divide.", "Confunde distancia y tiempo.", "Obtiene 100 y 25 km/h.", "Interpreta las unidades."],
                ["Calcula la media total", "No suma.", "Promedia las velocidades.", "Obtiene 40 km/h.", "Explica la ponderación por tiempo."],
                ["Compara y justifica", "No compara.", "Compara sin explicar.", "Distingue 40 de 62.5 km/h.", "Generaliza cuándo usar cada promedio."],
            ],
        },
    },
    {
        "id": "mat-cantidad-4-04",
        "grade": "4",
        "tarea": "Calcula montos acumulados con interés compuesto mensual y compara con el interés simple.",
        "evidencia": "Tabla de montos mensuales, monto a los 3 meses y comparación con el interés simple.",
        "apoyo": "Tabla de meses y un ejemplo de multiplicación por el factor mensual.",
        "student": {
            "reto": [
                "Un ahorro de S/ 1000 recibe un interés compuesto de 2 % mensual. Se quiere conocer el monto al cabo de 3 meses. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Mes", "0", "1", "2", "3"],
                "rows": [["Monto (S/)", "1000", "1020", "1040.40", "1061.21"]],
            },
            "steps": [
                "Calcula el monto del primer mes multiplicando por 1.02.",
                "Usa el monto anterior para calcular el segundo y el tercer mes.",
                "Completa la tabla y redondea a dos decimales.",
                "Compara el resultado con el que se obtendría con interés simple y explica la diferencia.",
            ],
            "entrega": [
                "Entrega la tabla completa, el monto a los 3 meses y la comparación con el interés simple.",
            ],
        },
        "teacher": {
            "proposito": "Aplica interés compuesto mes a mes y lo compara con el interés simple.",
            "evidencia": "Montos 1020, 1040.40 y 1061.21; comparación con el interés simple.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo el primer mes y explica por qué el interés se suma al capital."),
                ("Práctica en parejas (20 min).", "Una persona completa los meses 2 y 3 y la otra compara con interés simple. Verifican el redondeo."),
                ("Cierre (15 min).", "Pide explicar por qué el monto compuesto es mayor. Si calculan todo sobre 1000, vuelve a la tabla."),
            ],
            "respuestas": [
                "Mes 1: 1000 · 1.02 = S/ 1020.",
                "Mes 2: 1020 · 1.02 = S/ 1040.40.",
                "Mes 3: 1040.40 · 1.02 = S/ 1061.21.",
                "Con interés simple el interés sería S/ 60 y el monto S/ 1060; el compuesto gana S/ 1.21 porque el interés se capitaliza.",
            ],
            "criterios": [
                ["Calcula el compuesto", "No aplica el factor.", "Calcula sobre el capital inicial.", "Completa la tabla correctamente.", "Explica la capitalización."],
                ["Redondea", "No redondea.", "Redondea mal.", "Usa dos decimales.", "Controla el efecto del redondeo."],
                ["Compara", "No compara.", "Compara sin datos.", "Distingue compuesto y simple.", "Cuantifica la diferencia."],
            ],
        },
    },
    {
        "id": "mat-cantidad-4-05",
        "grade": "4",
        "tarea": "Aproxima una raíz inexacta y determina un rango de tolerancia para el corte de un cuadrado.",
        "evidencia": "Raíz aproximada, rango aceptable y decisión sobre la tolerancia de corte.",
        "apoyo": "Tabla de cuadrados cercanos y una recta para ubicar la raíz entre dos valores.",
        "student": {
            "reto": [
                "Se quiere cortar un cuadrado de 2 m² de área. Su lado mide la raíz cuadrada de 2, que no es exacta. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Medida", "Valor"],
                "rows": [["Área (m²)", "2"], ["Lado exacto (m)", "raíz de 2 aprox. 1.414"], ["Rango aceptable (m)", "1.404 a 1.424"]],
            },
            "steps": [
                "Ubica la raíz de 2 entre dos números enteros y explica por qué no es exacta.",
                "Aproxima la raíz a tres decimales usando cuadrados cercanos.",
                "Calcula el rango aceptable si se permite un error de ±0.01 m.",
                "Decide si un corte de 1.41 m es aceptable y justifica.",
            ],
            "entrega": [
                "Entrega la aproximación, el rango aceptable y la decisión sobre el corte de 1.41 m.",
            ],
        },
        "teacher": {
            "proposito": "Aproxima raíces inexactas y usa un rango de tolerancia para validar una medida.",
            "evidencia": "raíz de 2 aprox. 1.414, rango 1.404 a 1.424 y aceptación del corte de 1.41 m.",
            "secuencia": [
                ("Modelado breve (10 min).", "Ubica con el grupo raíz de 2 entre 1 y 2 usando 1.4² y 1.5². Muestra cómo acercarse a 1.414."),
                ("Práctica en parejas (20 min).", "Una persona aproxima la raíz y la otra calcula el rango. Verifican si 1.41 m está dentro."),
                ("Cierre (15 min).", "Pide justificar la aceptación del corte. Si usan solo 1.4, pregunta cuánto se aleja del área pedida."),
            ],
            "respuestas": [
                "raíz de 2 está entre 1 y 2 porque 1² = 1 y 2² = 4, y 2 está entre ambos.",
                "raíz de 2 aprox. 1.414 porque 1.414² aprox. 1.9994.",
                "Con ±0.01 m, el rango aceptable es 1.404 a 1.424 m.",
                "1.41 m es aceptable porque está dentro del rango; el área sería aprox. 1.988 m².",
            ],
            "criterios": [
                ["Aproxima la raíz", "No ubica la raíz.", "Aproxima con mucho error.", "Obtiene aprox. 1.414.", "Justifica con cuadrados cercanos."],
                ["Calcula el rango", "No aplica la tolerancia.", "Suma mal.", "Obtiene 1.404 a 1.424.", "Interpreta el margen de error."],
                ["Decide", "No decide.", "Decide sin comprobar.", "Acepta 1.41 m con justificación.", "Evalúa el área resultante."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # mat-cantidad · 5.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "mat-cantidad-5-02",
        "grade": "5",
        "tarea": "Determina el número mínimo de participantes para que el costo por persona de una visita no supere un límite.",
        "evidencia": "Tabla de costos por persona, inecuación resuelta y decisión del mínimo de participantes.",
        "apoyo": "Tabla de participantes y costos y una inecuación guiada con otro límite.",
        "student": {
            "reto": [
                "Una visita tiene un costo fijo de bus de S/ 900 y una entrada de S/ 12 por persona. El costo por participante no debe superar S/ 45. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Participantes", "20", "25", "30", "35", "40"],
                "rows": [["Costo por persona (S/)", "57", "48", "42", "37.71", "34.50"]],
            },
            "steps": [
                "Escribe la expresión del costo por persona en función del número de participantes.",
                "Plantea la inecuación que representa el límite de S/ 45 por persona.",
                "Resuelve la inecuación y completa la tabla para verificar.",
                "Decide el número mínimo de participantes y justifica la decisión.",
            ],
            "entrega": [
                "Entrega la expresión, la inecuación resuelta, la tabla verificada y el número mínimo de participantes.",
            ],
        },
        "teacher": {
            "proposito": "Modela un costo por persona con una inecuación y determina el mínimo de participantes.",
            "evidencia": "Costo por persona 900/n + 12 <= 45, solución n >= 27.27 y decisión de 28 participantes.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo el costo por persona para 20 y 30 participantes. Pregunta cuándo llega a S/ 45."),
                ("Práctica en parejas (20 min).", "Una persona plantea la inecuación y la otra completa la tabla. Comparan y verifican el mínimo."),
                ("Cierre (15 min).", "Pide decidir si 27 o 28 participantes. Si redondean hacia abajo, vuelve a la inecuación."),
            ],
            "respuestas": [
                "Costo por persona: C(n) = 900/n + 12.",
                "Inecuación: 900/n + 12 <= 45, entonces 900/n <= 33.",
                "Resolviendo: n >= 900/33 aprox. 27.27.",
                "Se necesitan al menos 28 participantes para que el costo por persona no supere S/ 45.",
            ],
            "criterios": [
                ["Modela el costo", "No incluye el costo fijo.", "Confunde costo total y por persona.", "Escribe 900/n + 12.", "Explica cada término del modelo."],
                ["Resuelve la inecuación", "No plantea la desigualdad.", "Resuelve con errores.", "Obtiene n >= 27.27.", "Justifica el redondeo hacia arriba."],
                ["Decide", "No decide.", "Decide sin verificar.", "Concluye 28 participantes.", "Verifica el costo con la tabla."],
            ],
        },
    },
    {
        "id": "mat-cantidad-5-03",
        "grade": "5",
        "tarea": "Compara dos distancias en notación científica y calcula cuántas veces es mayor una que otra.",
        "evidencia": "Cociente de las distancias, orden de magnitud y explicación del resultado.",
        "apoyo": "Tabla de distancias y un ejemplo de división de potencias de 10.",
        "student": {
            "reto": [
                "La distancia media Tierra-Sol es 1.5 × 10^11 m y la distancia Tierra-Luna es 3.84 × 10^8 m. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Distancia", "Valor (m)"],
                "rows": [["Tierra-Sol", "1.5 × 10^11"], ["Tierra-Luna", "3.84 × 10^8"], ["Cociente", "aprox. 3.9 × 10^2"]],
            },
            "steps": [
                "Escribe el cociente entre la distancia Tierra-Sol y Tierra-Luna.",
                "Divide las mantisas y resta los exponentes.",
                "Expresa el resultado en notación científica y redondea.",
                "Explica cuántas veces es mayor la distancia Tierra-Sol y qué significa el orden de magnitud.",
            ],
            "entrega": [
                "Entrega el cociente, el resultado en notación científica y la interpretación del orden de magnitud.",
            ],
        },
        "teacher": {
            "proposito": "Divide cantidades en notación científica y compara sus órdenes de magnitud.",
            "evidencia": "Cociente aprox. 390.6 aprox. 3.9 × 10^2; la distancia Tierra-Sol es unas 390 veces mayor.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra con el grupo cómo dividir 10^11 entre 10^8 restando exponentes. Calcula el cociente de mantisas."),
                ("Práctica en parejas (20 min).", "Una persona divide y la otra expresa el resultado en notación científica. Comparan y redondean."),
                ("Cierre (15 min).", "Pide interpretar el orden de magnitud. Si suman exponentes, vuelve a la regla de la división."),
            ],
            "respuestas": [
                "Cociente: (1.5 × 10^11) / (3.84 × 10^8).",
                "Mantisas: 1.5 / 3.84 aprox. 0.390625; exponentes: 10^(11-8) = 10^3.",
                "Resultado: aprox. 0.390625 × 10^3 = 3.90625 × 10^2.",
                "La distancia Tierra-Sol es aproximadamente 390 veces la distancia Tierra-Luna.",
            ],
            "criterios": [
                ["Plantea el cociente", "No plantea la división.", "Invierte las distancias.", "Escribe el cociente correcto.", "Explica qué compara el cociente."],
                ["Divide potencias", "Suma exponentes.", "Resta mal.", "Resta exponentes y divide mantisas.", "Justifica la regla de los exponentes."],
                ["Interpreta", "No interpreta.", "Da un resultado sin contexto.", "Concluye aprox. 390 veces.", "Relaciona el resultado con el orden de magnitud."],
            ],
        },
    },
    {
        "id": "mat-cantidad-5-04",
        "grade": "5",
        "tarea": "Evalúa la confiabilidad de un presupuesto con aproximaciones y un margen de contingencia.",
        "evidencia": "Subtotal, cálculo de la contingencia y comparación entre el presupuesto exacto y el redondeado.",
        "apoyo": "Tabla de rubros y un ejemplo de contingencia del 10 % antes de calcular.",
        "student": {
            "reto": [
                "Un presupuesto simulado tiene tres rubros: materiales S/ 1250, transporte S/ 875 y servicios S/ 640. Se agrega 5 % de contingencia. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Rubro", "Monto (S/)"],
                "rows": [["Materiales", "1250"], ["Transporte", "875"], ["Servicios", "640"], ["Subtotal", "2765"], ["Con 5 % de contingencia", "2903.25"]],
            },
            "steps": [
                "Suma los tres rubros para obtener el subtotal.",
                "Calcula el 5 % de contingencia y el total del presupuesto.",
                "Redondea cada rubro a la decena más cercana y calcula el nuevo total.",
                "Compara ambos totales y explica si el redondeo afecta la confiabilidad del presupuesto.",
            ],
            "entrega": [
                "Entrega el subtotal, el total con contingencia, el total redondeado y una conclusión sobre la confiabilidad.",
            ],
        },
        "teacher": {
            "proposito": "Calcula un presupuesto con contingencia y evalúa el efecto de las aproximaciones.",
            "evidencia": "Subtotal S/ 2765, total con contingencia S/ 2903.25 y comparación con el total redondeado.",
            "secuencia": [
                ("Modelado breve (10 min).", "Suma con el grupo los dos primeros rubros y calcula el 5 %. Muestra cómo afecta redondear cada rubro."),
                ("Práctica en parejas (20 min).", "Una persona calcula el total exacto y la otra el redondeado. Comparan y discuten la diferencia."),
                ("Cierre (15 min).", "Pide concluir sobre la confiabilidad. Si ignoran la contingencia, pregunta qué imprevistos cubre."),
            ],
            "respuestas": [
                "Subtotal: 1250 + 875 + 640 = S/ 2765.",
                "Contingencia: 5 % de 2765 = S/ 138.25; total S/ 2903.25.",
                "Redondeo a decenas: 1250 + 880 + 640 = S/ 2770; con 5 % aprox. S/ 2908.50.",
                "La diferencia es pequeña (aprox. S/ 5.25), pero conviene mantener la contingencia para cubrir imprevistos.",
            ],
            "criterios": [
                ["Calcula el subtotal", "No suma.", "Suma con errores.", "Obtiene S/ 2765.", "Verifica los rubros."],
                ["Aplica la contingencia", "No la calcula.", "Confunde el porcentaje.", "Obtiene S/ 138.25 y S/ 2903.25.", "Explica para qué sirve la contingencia."],
                ["Evalúa la confiabilidad", "No compara.", "Compara sin datos.", "Compara exacto y redondeado.", "Concluye sobre el margen de error."],
            ],
        },
    },
    {
        "id": "mat-cantidad-5-05",
        "grade": "5",
        "tarea": "Calcula la variación del poder de compra a partir de un índice de precios y redacta una conclusión.",
        "evidencia": "Índice de inflación, poder de compra y conclusión sobre la pérdida de capacidad adquisitiva.",
        "apoyo": "Tabla de costos de la canasta y un ejemplo de índice con otros valores.",
        "student": {
            "reto": [
                "Una canasta de productos costaba S/ 400 el año anterior y ahora cuesta S/ 460. Se quiere analizar la variación del poder de compra. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Indicador", "Año anterior", "Año actual"],
                "rows": [["Costo de la canasta (S/)", "400", "460"], ["Índice", "100", "115"]],
            },
            "steps": [
                "Calcula el aumento del costo de la canasta y exprésalo como porcentaje.",
                "Calcula el índice de precios tomando el año anterior como 100.",
                "Calcula cuánto poder de compra se conserva con el mismo dinero.",
                "Redacta una conclusión sobre la variación del poder de compra.",
            ],
            "entrega": [
                "Entrega el porcentaje de aumento, el índice, el poder de compra y una conclusión redactada.",
            ],
        },
        "teacher": {
            "proposito": "Interpreta un índice de precios y calcula la variación del poder de compra.",
            "evidencia": "Inflación 15 %, índice 115, poder de compra 0.8696 y pérdida de 13.04 %.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo el aumento de 400 a 460 y exprésalo en porcentaje. Relaciona el índice con el año base."),
                ("Práctica en parejas (20 min).", "Una persona calcula el índice y la otra el poder de compra. Comparan y redactan una conclusión."),
                ("Cierre (15 min).", "Pide explicar la pérdida de poder de compra. Si confunden inflación con poder de compra, vuelve a la tabla."),
            ],
            "respuestas": [
                "Aumento: 460 - 400 = S/ 60, que es 15 % de 400.",
                "Índice de precios: (460 / 400) · 100 = 115.",
                "Poder de compra: 400 / 460 aprox. 0.8696, es decir, se conserva el 86.96 %.",
                "Se pierde cerca del 13.04 % del poder de compra: con el mismo dinero se compra menos.",
            ],
            "criterios": [
                ["Calcula la inflación", "No calcula el porcentaje.", "Divide mal.", "Obtiene 15 % e índice 115.", "Explica el año base del índice."],
                ["Calcula el poder de compra", "No calcula.", "Invierte el cociente.", "Obtiene aprox. 0.8696.", "Interpreta el porcentaje conservado."],
                ["Concluye", "No concluye.", "Conclusión sin datos.", "Concluye la pérdida de poder de compra.", "Redacta una conclusión clara y fundamentada."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # mat-forma · 2.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "mat-forma-2-01",
        "grade": "2",
        "tarea": "Calcula el área total de un plano rectangular, descuenta el área de un armario y determina el área útil de la biblioteca.",
        "evidencia": "Área total, área del armario y área útil con unidades correctas.",
        "apoyo": "Cuadrícula del plano y un ejemplo de área de un rectángulo con otros datos.",
        "student": {
            "reto": [
                "El plano de la biblioteca simulada es un rectángulo de 8 m por 5 m. Dentro hay un armario de 1.5 m por 1 m que no se puede usar. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Espacio", "Base (m)", "Altura (m)", "Área (m²)"],
                "rows": [
                    ["Biblioteca", "8", "5", "40"],
                    ["Armario", "1.5", "1", "1.5"],
                    ["Área útil", "-", "-", "38.5"],
                ],
            },
            "steps": [
                "Calcula el área total del rectángulo multiplicando base por altura.",
                "Calcula el área del armario con sus propias medidas.",
                "Resta el área del armario al área total para obtener el área útil.",
                "Verifica que las unidades sean metros cuadrados y explica el resultado.",
            ],
            "entrega": [
                "Entrega el área total, el área del armario y el área útil, con una frase que interprete el espacio disponible.",
            ],
        },
        "teacher": {
            "proposito": "Calcula áreas de rectángulos y compone áreas para resolver una situación de espacio.",
            "evidencia": "Área total 40 m², armario 1.5 m² y área útil 38.5 m².",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo el área de un rectángulo de 30 m² y muestra cómo restar una zona ocupada."),
                ("Práctica en parejas (20 min).", "Una persona calcula el área total y la otra el área del armario. Restan y verifican las unidades."),
                ("Cierre (15 min).", "Pide interpretar el área útil. Si suman en lugar de restar, vuelve a la cuadrícula."),
            ],
            "respuestas": [
                "Área total: 8 · 5 = 40 m².",
                "Área del armario: 1.5 · 1 = 1.5 m².",
                "Área útil: 40 - 1.5 = 38.5 m².",
                "La biblioteca dispone de 38.5 m² utilizables.",
            ],
            "criterios": [
                ["Calcula áreas", "No multiplica.", "Confunde base y altura.", "Obtiene 40 m² y 1.5 m².", "Explica la fórmula del rectángulo."],
                ["Compone áreas", "Suma en lugar de restar.", "Resta con errores.", "Obtiene 38.5 m².", "Justifica la resta por la zona ocupada."],
                ["Interpreta", "No interpreta.", "Omite unidades.", "Explica el área útil.", "Relaciona el resultado con el uso del espacio."],
            ],
        },
    },
    {
        "id": "mat-forma-2-02",
        "grade": "2",
        "tarea": "Convierte medidas de un plano a escala y compara dos rutas alternativas para elegir la más corta.",
        "evidencia": "Conversión de centímetros a metros, longitudes de ambas rutas y elección justificada.",
        "apoyo": "Tabla de equivalencias de la escala y un ejemplo de conversión con otra medida.",
        "student": {
            "reto": [
                "Un plano está a escala 1:200. La ruta A mide 6 cm en el plano; la ruta B mide 4 cm y luego 3 cm. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Ruta", "Medida en el plano (cm)", "Medida real (m)"],
                "rows": [
                    ["A", "6", "12"],
                    ["B (tramo 1)", "4", "8"],
                    ["B (tramo 2)", "3", "6"],
                    ["B total", "7", "14"],
                ],
            },
            "steps": [
                "Explica qué significa la escala 1:200 en centímetros y en metros.",
                "Convierte las medidas de la ruta A y de cada tramo de la ruta B.",
                "Suma los tramos de la ruta B y compara con la ruta A.",
                "Elige la ruta más corta y justifica con las longitudes reales.",
            ],
            "entrega": [
                "Entrega las conversiones, la longitud de cada ruta y la elección de la ruta más corta.",
            ],
        },
        "teacher": {
            "proposito": "Interpreta una escala y la usa para comparar longitudes reales en un plano.",
            "evidencia": "1 cm = 2 m; ruta A de 12 m y ruta B de 14 m; se elige A.",
            "secuencia": [
                ("Modelado breve (10 min).", "Convierte con el grupo 1 cm y 5 cm a la escala 1:200. Relaciona la escala con la medida real."),
                ("Práctica en parejas (20 min).", "Una persona convierte la ruta A y la otra la ruta B. Comparan y eligen la más corta."),
                ("Cierre (15 min).", "Pide justificar la elección. Si comparan centímetros sin convertir, vuelve a la escala."),
            ],
            "respuestas": [
                "La escala 1:200 significa que 1 cm del plano equivale a 200 cm, es decir, 2 m.",
                "Ruta A: 6 cm = 12 m.",
                "Ruta B: 4 cm = 8 m y 3 cm = 6 m; total 14 m.",
                "Conviene la ruta A porque 12 m es menor que 14 m.",
            ],
            "criterios": [
                ["Interpreta la escala", "No relaciona cm y m.", "Confunde la escala.", "Explica que 1 cm = 2 m.", "Aplica la escala a cualquier medida."],
                ["Convierte y suma", "No convierte.", "Suma mal los tramos.", "Obtiene 12 m y 14 m.", "Verifica las conversiones."],
                ["Elige y justifica", "Elige sin comparar.", "Compara mal.", "Elige la ruta A con datos.", "Explica la diferencia de longitud."],
            ],
        },
    },
    {
        "id": "mat-forma-2-03",
        "grade": "2",
        "tarea": "Calcula el volumen y la superficie de un prisma rectangular que representa el quiosco de una maqueta.",
        "evidencia": "Volumen de 24 cm³, superficie de 52 cm² y explicación de cada medida.",
        "apoyo": "Tabla de dimensiones y un ejemplo de volumen con otro prisma.",
        "student": {
            "reto": [
                "La maqueta de un quiosco tiene forma de prisma rectangular de 4 cm por 3 cm por 2 cm. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Medida", "Valor"],
                "rows": [["Largo (cm)", "4"], ["Ancho (cm)", "3"], ["Alto (cm)", "2"]],
            },
            "steps": [
                "Calcula el volumen multiplicando largo, ancho y alto.",
                "Calcula el área de cada par de caras del prisma.",
                "Suma las seis caras para obtener la superficie total.",
                "Explica qué representa el volumen y qué representa la superficie en la maqueta.",
            ],
            "entrega": [
                "Entrega el volumen, la superficie total y una explicación de ambas medidas.",
            ],
        },
        "teacher": {
            "proposito": "Calcula volumen y superficie de un prisma rectangular y distingue ambas magnitudes.",
            "evidencia": "Volumen 24 cm³ y superficie 52 cm², con caras identificadas.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo el volumen de un prisma de 2 × 3 × 5 y muestra las tres caras distintas."),
                ("Práctica en parejas (20 min).", "Una persona calcula el volumen y la otra la superficie. Comparan y verifican las unidades."),
                ("Cierre (15 min).", "Pide distinguir volumen y superficie. Si suman aristas, vuelve a las caras."),
            ],
            "respuestas": [
                "Volumen: 4 · 3 · 2 = 24 cm³.",
                "Caras: 2(4·3) + 2(4·2) + 2(3·2) = 24 + 16 + 12 = 52 cm².",
                "El volumen indica el espacio ocupado y la superficie el material para cubrir la maqueta.",
            ],
            "criterios": [
                ["Calcula el volumen", "No multiplica las tres medidas.", "Confunde unidades.", "Obtiene 24 cm³.", "Interpreta el volumen."],
                ["Calcula la superficie", "Olvida caras.", "Suma mal.", "Obtiene 52 cm².", "Identifica los tres pares de caras."],
                ["Distingue magnitudes", "Las confunde.", "No usa unidades.", "Explica volumen y superficie.", "Relaciona cada medida con la maqueta."],
            ],
        },
    },
    {
        "id": "mat-forma-2-04",
        "grade": "2",
        "tarea": "Aplica una traslación a un triángulo en una cuadrícula y comprueba que su área no cambia.",
        "evidencia": "Coordenadas trasladadas, área antes y después y explicación de la conservación del área.",
        "apoyo": "Cuadrícula con los vértices y una flecha para indicar el desplazamiento.",
        "student": {
            "reto": [
                "Un triángulo tiene vértices en (1,1), (4,1) y (1,3). Se traslada 3 unidades a la derecha y 2 hacia arriba. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Vértice", "Original", "Trasladado"],
                "rows": [["A", "(1,1)", "(4,3)"], ["B", "(4,1)", "(7,3)"], ["C", "(1,3)", "(4,5)"]],
            },
            "steps": [
                "Suma 3 a la coordenada x y 2 a la coordenada y de cada vértice.",
                "Ubica los nuevos vértices en la cuadrícula y dibuja el triángulo trasladado.",
                "Calcula el área del triángulo original y del trasladado.",
                "Explica por qué el área no cambia con una traslación.",
            ],
            "entrega": [
                "Entrega las coordenadas trasladadas, el área antes y después y la explicación de la conservación del área.",
            ],
        },
        "teacher": {
            "proposito": "Aplica una traslación en el plano y reconoce que el área se conserva.",
            "evidencia": "Vértices (4,3), (7,3) y (4,5); área 3 en ambos triángulos.",
            "secuencia": [
                ("Modelado breve (10 min).", "Traslada con el grupo un punto y muestra cómo cambian sus coordenadas. Dibuja la figura."),
                ("Práctica en parejas (20 min).", "Una persona traslada los vértices y la otra calcula las áreas. Comparan y verifican."),
                ("Cierre (15 min).", "Pide explicar por qué el área se conserva. Si mueven solo un vértice, vuelve a la traslación completa."),
            ],
            "respuestas": [
                "Vértices trasladados: (4,3), (7,3) y (4,5).",
                "Área original: base 3 y altura 2, entonces 3 · 2 / 2 = 3.",
                "Área trasladada: la base y la altura miden lo mismo, entonces también es 3.",
                "Una traslación mueve la figura sin deformarla, por eso el área no cambia.",
            ],
            "criterios": [
                ["Traslada los vértices", "No suma coordenadas.", "Suma mal.", "Obtiene (4,3), (7,3) y (4,5).", "Explica el efecto en cada coordenada."],
                ["Calcula el área", "No usa base y altura.", "Calcula con errores.", "Obtiene 3 en ambos casos.", "Verifica con la cuadrícula."],
                ["Justifica", "No justifica.", "Afirma sin explicar.", "Explica la conservación del área.", "Generaliza a otras traslaciones."],
            ],
        },
    },
    {
        "id": "mat-forma-2-05",
        "grade": "2",
        "tarea": "Usa triángulos semejantes formados por sombras para calcular la altura de un poste.",
        "evidencia": "Proporción planteada, altura calculada y explicación de la semejanza.",
        "apoyo": "Esquema de los dos triángulos y una tabla de proporciones.",
        "student": {
            "reto": [
                "Un poste proyecta una sombra de 6 m. Una persona de 1.5 m proyecta una sombra de 2 m a la misma hora. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Objeto", "Altura (m)", "Sombra (m)"],
                "rows": [["Persona", "1.5", "2"], ["Poste", "?", "6"]],
            },
            "steps": [
                "Explica por qué los dos triángulos formados por la altura y la sombra son semejantes.",
                "Escribe la proporción entre alturas y sombras.",
                "Calcula la altura del poste y conserva las unidades.",
                "Verifica la proporción con los valores encontrados.",
            ],
            "entrega": [
                "Entrega la proporción, la altura del poste y la verificación.",
            ],
        },
        "teacher": {
            "proposito": "Resuelve una medición indirecta usando semejanza de triángulos.",
            "evidencia": "Proporción 1.5/2 = h/6 y altura de 4.5 m.",
            "secuencia": [
                ("Modelado breve (10 min).", "Dibuja con el grupo los dos triángulos y señala los ángulos iguales. Escribe la proporción."),
                ("Práctica en parejas (20 min).", "Una persona plantea la proporción y la otra resuelve. Verifican sustituyendo la altura."),
                ("Cierre (15 min).", "Pide explicar la semejanza. Si suman alturas y sombras, vuelve a la proporción."),
            ],
            "respuestas": [
                "Los triángulos son semejantes porque comparten los ángulos formados por los rayos del sol.",
                "Proporción: 1.5 / 2 = h / 6.",
                "h = 6 · 1.5 / 2 = 4.5 m.",
                "Verificación: 1.5 / 2 = 0.75 y 4.5 / 6 = 0.75.",
            ],
            "criterios": [
                ["Reconoce la semejanza", "No la identifica.", "Confunde altura y sombra.", "Explica por qué son semejantes.", "Justifica con los ángulos."],
                ["Plantea la proporción", "No plantea la igualdad.", "Invierte la proporción.", "Escribe 1.5/2 = h/6.", "Explica cada término."],
                ["Calcula y verifica", "No calcula.", "Calcula con errores.", "Obtiene 4.5 m y verifica.", "Generaliza la medición indirecta."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # mat-forma · 3.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "mat-forma-3-01",
        "grade": "3",
        "tarea": "Estima la altura de un poste mediante sombras y justifica la proporción usada.",
        "evidencia": "Proporción, altura de 6 m y explicación de la semejanza.",
        "apoyo": "Esquema de sombras y una tabla de proporciones con otro ejemplo.",
        "student": {
            "reto": [
                "Un poste proyecta 9 m de sombra; una varilla de 2 m proyecta 3 m de sombra a la misma hora. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Objeto", "Altura (m)", "Sombra (m)"],
                "rows": [["Varilla", "2", "3"], ["Poste", "?", "9"]],
            },
            "steps": [
                "Explica por qué la altura y la sombra forman triángulos semejantes.",
                "Escribe la proporción entre alturas y sombras.",
                "Calcula la altura del poste y verifica con la proporción.",
                "Señala una condición necesaria para que la medición sea válida.",
            ],
            "entrega": [
                "Entrega la proporción, la altura del poste, la verificación y una condición de validez.",
            ],
        },
        "teacher": {
            "proposito": "Aplica semejanza de triángulos para estimar una altura y valida el procedimiento.",
            "evidencia": "Proporción 2/3 = h/9, altura 6 m y condición de que las sombras se midan a la misma hora.",
            "secuencia": [
                ("Modelado breve (10 min).", "Dibuja los triángulos y escribe con el grupo la proporción. Señala la condición de la misma hora."),
                ("Práctica en parejas (20 min).", "Una persona resuelve la proporción y la otra verifica. Comparan y discuten la condición de validez."),
                ("Cierre (15 min).", "Pide explicar la condición. Si miden a horas distintas, pregunta si la proporción se mantiene."),
            ],
            "respuestas": [
                "Los triángulos son semejantes por los rayos paralelos del sol.",
                "Proporción: 2 / 3 = h / 9.",
                "h = 9 · 2 / 3 = 6 m.",
                "Las sombras deben medirse a la misma hora y con el mismo ángulo de incidencia.",
            ],
            "criterios": [
                ["Plantea la proporción", "No la plantea.", "Invierte los términos.", "Escribe 2/3 = h/9.", "Justifica la semejanza."],
                ["Calcula", "No calcula.", "Calcula con errores.", "Obtiene 6 m.", "Verifica la proporción."],
                ["Valida", "No menciona condiciones.", "Condición vaga.", "Exige medir a la misma hora.", "Explica por qué la condición es necesaria."],
            ],
        },
    },
    {
        "id": "mat-forma-3-02",
        "grade": "3",
        "tarea": "Calcula baldosas necesarias para una planta rectangular e incorpora un porcentaje de desperdicio.",
        "evidencia": "Área del piso, número de baldosas, desperdicio y total redondeado.",
        "apoyo": "Cuadrícula del piso y una tabla de área y desperdicio.",
        "student": {
            "reto": [
                "Un piso rectangular mide 6 m por 4 m. Se cubre con baldosas de 0.5 m por 0.5 m y se compra 10 % adicional. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Dato", "Valor"],
                "rows": [
                    ["Área del piso", "24 m²"],
                    ["Área de una baldosa", "0.25 m²"],
                    ["Baldosas necesarias", "96"],
                    ["Con 10 % adicional", "105.6, se compran 106"],
                ],
            },
            "steps": [
                "Calcula el área del piso y el área de una baldosa.",
                "Divide el área del piso entre el área de una baldosa.",
                "Calcula el 10 % adicional y redondea hacia arriba.",
                "Explica por qué conviene comprar baldosas adicionales.",
            ],
            "entrega": [
                "Entrega el área del piso, las baldosas necesarias, el adicional y el total a comprar.",
            ],
        },
        "teacher": {
            "proposito": "Resuelve un problema de cobertura con áreas y aplica un porcentaje de desperdicio.",
            "evidencia": "Área 24 m², 96 baldosas, 9.6 adicionales y compra de 106.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo cuántas baldosas de 0.25 m² caben en 1 m² y luego en 24 m²."),
                ("Práctica en parejas (20 min).", "Una persona calcula las baldosas y la otra el desperdicio. Redondean y comparan."),
                ("Cierre (15 min).", "Pide explicar el redondeo hacia arriba. Si compran 105, pregunta qué pasa con la baldosa restante."),
            ],
            "respuestas": [
                "Área del piso: 6 · 4 = 24 m²; área de baldosa: 0.5 · 0.5 = 0.25 m².",
                "Baldosas necesarias: 24 / 0.25 = 96.",
                "10 % de 96 = 9.6; total 105.6, se redondea a 106.",
                "Conviene comprar adicionales para cortes y roturas.",
            ],
            "criterios": [
                ["Calcula áreas", "No divide.", "Confunde el área de la baldosa.", "Obtiene 24 y 0.25 m².", "Explica la cobertura."],
                ["Calcula el total", "No aplica el desperdicio.", "Redondea hacia abajo.", "Obtiene 96 y 106.", "Justifica el redondeo."],
                ["Interpreta", "No interpreta.", "Omite el desperdicio.", "Explica el adicional.", "Relaciona con cortes y roturas."],
            ],
        },
    },
    {
        "id": "mat-forma-3-03",
        "grade": "3",
        "tarea": "Calcula la diagonal de la base y la diagonal del espacio de una caja de embalaje.",
        "evidencia": "Diagonal de la base, diagonal del espacio y explicación del procedimiento.",
        "apoyo": "Dibujo de la caja con las diagonales y una tabla de cuadrados.",
        "student": {
            "reto": [
                "Una caja mide 12 cm por 8 cm por 6 cm. Se quieren conocer la diagonal de la base y la diagonal del espacio. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Medida", "Cálculo", "Valor"],
                "rows": [
                    ["Diagonal de la base", "raíz de (12² + 8²)", "aprox. 14.42 cm"],
                    ["Diagonal del espacio", "raíz de (14.42² + 6²)", "aprox. 15.62 cm"],
                ],
            },
            "steps": [
                "Aplica el teorema de Pitágoras a la base para hallar su diagonal.",
                "Usa esa diagonal y la altura para hallar la diagonal del espacio.",
                "Redondea los resultados a dos decimales.",
                "Explica por qué se aplica Pitágoras dos veces.",
            ],
            "entrega": [
                "Entrega ambas diagonales con el procedimiento y una explicación del doble uso de Pitágoras.",
            ],
        },
        "teacher": {
            "proposito": "Aplica el teorema de Pitágoras en dos planos para hallar la diagonal de un prisma.",
            "evidencia": "Diagonal de la base aprox. 14.42 cm y del espacio aprox. 15.62 cm.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo la diagonal de la base. Muestra cómo la altura forma un nuevo triángulo rectángulo."),
                ("Práctica en parejas (20 min).", "Una persona calcula cada diagonal y la otra verifica los cuadrados. Comparan los redondeos."),
                ("Cierre (15 min).", "Pide explicar el doble uso de Pitágoras. Si suman aristas, vuelve al dibujo."),
            ],
            "respuestas": [
                "Diagonal de la base: raíz de (144 + 64) = raíz de 208, aprox. 14.42 cm.",
                "Diagonal del espacio: raíz de (208 + 36) = raíz de 244, aprox. 15.62 cm.",
                "Se aplica Pitágoras dos veces porque la diagonal del espacio forma un triángulo rectángulo con la diagonal de la base y la altura.",
            ],
            "criterios": [
                ["Calcula la base", "No usa Pitágoras.", "Suma mal los cuadrados.", "Obtiene aprox. 14.42 cm.", "Explica el triángulo de la base."],
                ["Calcula el espacio", "No reutiliza la diagonal.", "Confunde altura y arista.", "Obtiene aprox. 15.62 cm.", "Justifica el segundo triángulo."],
                ["Interpreta", "No interpreta.", "Omite el redondeo.", "Explica el doble uso de Pitágoras.", "Generaliza a otros prismas."],
            ],
        },
    },
    {
        "id": "mat-forma-3-04",
        "grade": "3",
        "tarea": "Escala un terreno rectangular de un mapa de Ayabaca y expresa su área en metros cuadrados y hectáreas.",
        "evidencia": "Dimensiones reales, área en m² y equivalencia en hectáreas.",
        "apoyo": "Tabla de escala y un ejemplo de conversión de cm² a m².",
        "student": {
            "reto": [
                "Un mapa está a escala 1:5000. Un terreno rectangular mide 4 cm por 3 cm en el mapa. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Medida", "En el mapa", "En la realidad"],
                "rows": [
                    ["Largo", "4 cm", "200 m"],
                    ["Ancho", "3 cm", "150 m"],
                    ["Área", "12 cm²", "30 000 m²"],
                ],
            },
            "steps": [
                "Explica qué significa la escala 1:5000 en centímetros y en metros.",
                "Convierte el largo y el ancho del terreno a metros.",
                "Calcula el área real en metros cuadrados.",
                "Expresa el área en hectáreas y verifica la conversión.",
            ],
            "entrega": [
                "Entrega las dimensiones reales, el área en m², el área en hectáreas y la verificación.",
            ],
        },
        "teacher": {
            "proposito": "Escala longitudes y áreas de un mapa y convierte unidades de superficie.",
            "evidencia": "200 m por 150 m, área 30 000 m² y 3 ha.",
            "secuencia": [
                ("Modelado breve (10 min).", "Convierte con el grupo 1 cm y 4 cm a la escala 1:5000. Muestra la equivalencia entre m² y hectáreas."),
                ("Práctica en parejas (20 min).", "Una persona convierte las dimensiones y la otra calcula el área. Verifican la conversión a hectáreas."),
                ("Cierre (15 min).", "Pide explicar la diferencia entre escalar longitudes y áreas. Si multiplican el área por 5000, vuelve al ejemplo."),
            ],
            "respuestas": [
                "1 cm del mapa equivale a 5000 cm, es decir, 50 m.",
                "Largo: 4 cm = 200 m; ancho: 3 cm = 150 m.",
                "Área: 200 · 150 = 30 000 m².",
                "30 000 m² equivalen a 3 hectáreas.",
            ],
            "criterios": [
                ["Interpreta la escala", "No convierte.", "Confunde cm y m.", "Obtiene 200 m y 150 m.", "Explica la equivalencia."],
                ["Calcula el área", "No multiplica.", "Multiplica sin convertir.", "Obtiene 30 000 m².", "Verifica las unidades."],
                ["Convierte a hectáreas", "No convierte.", "Confunde hectáreas y m².", "Obtiene 3 ha.", "Justifica la equivalencia."],
            ],
        },
    },
    {
        "id": "mat-forma-3-05",
        "grade": "3",
        "tarea": "Ubica un símbolo trasladado en el plano y calcula la distancia entre su posición inicial y final.",
        "evidencia": "Coordenadas finales, distancia recorrida y explicación del desplazamiento.",
        "apoyo": "Cuadrícula y una tabla de coordenadas antes y después.",
        "student": {
            "reto": [
                "Un símbolo está en (2,3). Se desplaza 5 unidades a la derecha y 4 hacia arriba. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Punto", "Coordenadas"],
                "rows": [["Inicial", "(2,3)"], ["Final", "(7,7)"], ["Desplazamiento", "(5,4)"]],
            },
            "steps": [
                "Suma el desplazamiento horizontal y vertical a las coordenadas iniciales.",
                "Ubica el punto final en la cuadrícula.",
                "Calcula la distancia entre el punto inicial y el final con Pitágoras.",
                "Explica qué representa esa distancia en el recorrido.",
            ],
            "entrega": [
                "Entrega las coordenadas finales, la distancia y una explicación del desplazamiento.",
            ],
        },
        "teacher": {
            "proposito": "Traslada un punto en el plano y calcula la longitud del desplazamiento.",
            "evidencia": "Punto final (7,7) y distancia aprox. 6.4 unidades.",
            "secuencia": [
                ("Modelado breve (10 min).", "Traslada con el grupo un punto y dibuja el vector. Muestra cómo formar el triángulo rectángulo."),
                ("Práctica en parejas (20 min).", "Una persona ubica el punto final y la otra calcula la distancia. Comparan y verifican."),
                ("Cierre (15 min).", "Pide interpretar la distancia. Si suman 5 + 4, vuelve a Pitágoras."),
            ],
            "respuestas": [
                "Punto final: (2 + 5, 3 + 4) = (7,7).",
                "Desplazamiento: 5 unidades horizontales y 4 verticales.",
                "Distancia: raíz de (5² + 4²) = raíz de 41, aprox. 6.4 unidades.",
                "La distancia es la longitud del segmento entre la posición inicial y la final.",
            ],
            "criterios": [
                ["Ubica el punto", "No suma coordenadas.", "Suma mal.", "Obtiene (7,7).", "Explica el vector de desplazamiento."],
                ["Calcula la distancia", "Suma longitudes.", "No usa Pitágoras.", "Obtiene aprox. 6.4.", "Justifica el triángulo rectángulo."],
                ["Interpreta", "No interpreta.", "Confunde distancia y desplazamiento.", "Explica la distancia recorrida.", "Generaliza a otros desplazamientos."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # mat-forma · 4.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "mat-forma-4-01",
        "grade": "4",
        "tarea": "Calcula la altura de un punto inaccesible usando dos ángulos de elevación y la distancia entre observadores.",
        "evidencia": "Modelo trigonométrico, altura aproximada y explicación del procedimiento.",
        "apoyo": "Esquema de los dos triángulos y una tabla de razones trigonométricas.",
        "student": {
            "reto": [
                "Desde A se observa una torre con ángulo de elevación de 30°. Desde B, 20 m más cerca, el ángulo es de 45°. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Observación", "Ángulo", "Distancia horizontal (m)"],
                "rows": [["A", "30°", "x + 20"], ["B", "45°", "x"]],
            },
            "steps": [
                "Escribe la tangente de 45° para relacionar la altura con la distancia desde B.",
                "Escribe la tangente de 30° para relacionar la altura con la distancia desde A.",
                "Resuelve el sistema para encontrar la altura.",
                "Verifica el resultado con ambas observaciones.",
            ],
            "entrega": [
                "Entrega las dos ecuaciones, la altura aproximada y la verificación.",
            ],
        },
        "teacher": {
            "proposito": "Modela una situación de medición indirecta con razones trigonométricas y resuelve la altura.",
            "evidencia": "Altura aprox. 27.3 m, con tan 45° y tan 30° verificadas.",
            "secuencia": [
                ("Modelado breve (10 min).", "Dibuja con el grupo los dos triángulos y escribe tan 45° = h/x. Relaciona x con h."),
                ("Práctica en parejas (20 min).", "Una persona plantea la segunda ecuación y la otra resuelve. Verifican la altura en ambas."),
                ("Cierre (15 min).", "Pide explicar por qué se usa tangente. Si confunden seno y tangente, vuelve al triángulo."),
            ],
            "respuestas": [
                "Desde B: tan 45° = h / x, entonces x = h.",
                "Desde A: tan 30° = h / (h + 20).",
                "0.577 · (h + 20) = h, entonces 11.54 = 0.423h y h aprox. 27.3 m.",
                "Verificación: tan 45° = 27.3/27.3 = 1 y tan 30° = 27.3/47.3 aprox. 0.577.",
            ],
            "criterios": [
                ["Modela con tangente", "No usa razones.", "Confunde seno y tangente.", "Escribe ambas tangentes.", "Justifica la elección de la tangente."],
                ["Resuelve", "No plantea el sistema.", "Resuelve con errores.", "Obtiene aprox. 27.3 m.", "Verifica en ambos triángulos."],
                ["Interpreta", "No interpreta.", "Omite unidades.", "Explica la altura hallada.", "Evalúa la precisión de la medición."],
            ],
        },
    },
    {
        "id": "mat-forma-4-02",
        "grade": "4",
        "tarea": "Calcula la pendiente de una ruta y su ángulo de inclinación a partir del desnivel y la distancia horizontal.",
        "evidencia": "Pendiente porcentual, ángulo aproximado y explicación de la relación trigonométrica.",
        "apoyo": "Esquema del triángulo de la ruta y una tabla de tangentes.",
        "student": {
            "reto": [
                "Una ruta sube 12 m en una distancia horizontal de 100 m. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Dato", "Valor"],
                "rows": [["Desnivel (m)", "12"], ["Distancia horizontal (m)", "100"], ["Pendiente (%)", "12"], ["Ángulo", "aprox. 6.84°"]],
            },
            "steps": [
                "Calcula la pendiente como el cociente entre el desnivel y la distancia horizontal.",
                "Expresa la pendiente en porcentaje.",
                "Usa la tangente inversa para hallar el ángulo de inclinación.",
                "Explica qué significan la pendiente y el ángulo en la ruta.",
            ],
            "entrega": [
                "Entrega la pendiente, el ángulo y una explicación de ambas medidas.",
            ],
        },
        "teacher": {
            "proposito": "Relaciona pendiente, porcentaje y ángulo de inclinación en una situación geométrica.",
            "evidencia": "Pendiente 12 %, ángulo aprox. 6.84°.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo la pendiente de 10 m de desnivel en 50 m y exprésala en porcentaje."),
                ("Práctica en parejas (20 min).", "Una persona calcula la pendiente y la otra el ángulo. Comparan y verifican con la tangente."),
                ("Cierre (15 min).", "Pide distinguir pendiente y ángulo. Si usan seno, vuelve al triángulo."),
            ],
            "respuestas": [
                "Pendiente: 12 / 100 = 0.12.",
                "En porcentaje: 0.12 · 100 = 12 %.",
                "Ángulo: arctan(0.12) aprox. 6.84°.",
                "La pendiente indica el cambio vertical por unidad horizontal y el ángulo la inclinación.",
            ],
            "criterios": [
                ["Calcula la pendiente", "No divide.", "Invierte el cociente.", "Obtiene 0.12 y 12 %.", "Explica el significado."],
                ["Calcula el ángulo", "No usa tangente.", "Confunde grados y radianes.", "Obtiene aprox. 6.84°.", "Justifica con la tangente inversa."],
                ["Interpreta", "No interpreta.", "Confunde pendiente y ángulo.", "Explica ambas medidas.", "Relaciona con la ruta."],
            ],
        },
    },
    {
        "id": "mat-forma-4-03",
        "grade": "4",
        "tarea": "Calcula el volumen de un recipiente cónico y explica la relación entre radio, altura y capacidad.",
        "evidencia": "Volumen aproximado, sustitución correcta y explicación de la fórmula.",
        "apoyo": "Dibujo del cono y una tabla de la fórmula del volumen.",
        "student": {
            "reto": [
                "Un cono tiene radio 6 cm y altura 10 cm. Se quiere conocer su volumen. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Dato", "Valor"],
                "rows": [["Radio (cm)", "6"], ["Altura (cm)", "10"], ["Volumen (cm³)", "aprox. 376.8"]],
            },
            "steps": [
                "Escribe la fórmula del volumen del cono.",
                "Sustituye el radio y la altura usando 3.14 para el valor aproximado de pi.",
                "Calcula el volumen y redondea a un decimal.",
                "Explica por qué el volumen del cono es un tercio del cilindro con la misma base y altura.",
            ],
            "entrega": [
                "Entrega la fórmula, la sustitución, el volumen y la explicación del tercio.",
            ],
        },
        "teacher": {
            "proposito": "Calcula el volumen de un cono y comprende la relación con el cilindro.",
            "evidencia": "Volumen aprox. 376.8 cm³ y explicación de la fórmula.",
            "secuencia": [
                ("Modelado breve (10 min).", "Escribe con el grupo V = (1/3)·pi·r²·h y calcula el área de la base."),
                ("Práctica en parejas (20 min).", "Una persona sustituye y la otra verifica el cálculo. Comparan el volumen con el del cilindro."),
                ("Cierre (15 min).", "Pide explicar el tercio. Si olvidan elevar el radio al cuadrado, vuelve a la fórmula."),
            ],
            "respuestas": [
                "Fórmula: V = (1/3) · pi · r² · h.",
                "Sustitución: V = (1/3) · 3.14 · 6² · 10.",
                "V = (1/3) · 3.14 · 36 · 10 = 376.8 cm³.",
                "El cono ocupa un tercio del cilindro con la misma base y altura.",
            ],
            "criterios": [
                ["Aplica la fórmula", "No eleva el radio.", "Olvida el tercio.", "Sustituye correctamente.", "Explica cada término."],
                ["Calcula", "No calcula.", "Comete errores.", "Obtiene aprox. 376.8 cm³.", "Verifica con el cilindro."],
                ["Interpreta", "No interpreta.", "Omite unidades.", "Explica la relación con el cilindro.", "Generaliza a otros conos."],
            ],
        },
    },
    {
        "id": "mat-forma-4-04",
        "grade": "4",
        "tarea": "Compara el ángulo de visión de dos carteles iguales colocados a distancias distintas.",
        "evidencia": "Ángulos aproximados, comparación y explicación de la relación con la distancia.",
        "apoyo": "Esquema de la visión y una tabla de tangentes.",
        "student": {
            "reto": [
                "Dos carteles de 2 m de alto están a 5 m y a 10 m de distancia. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Cartel", "Altura (m)", "Distancia (m)", "Ángulo de visión"],
                "rows": [["Cercano", "2", "5", "aprox. 22.6°"], ["Lejano", "2", "10", "aprox. 11.4°"]],
            },
            "steps": [
                "Divide la altura del cartel entre 2 para obtener el cateto opuesto al ángulo mitad.",
                "Calcula el ángulo mitad con la tangente inversa usando la distancia.",
                "Duplica el ángulo mitad para obtener el ángulo de visión completo.",
                "Compara ambos ángulos y explica el efecto de la distancia.",
            ],
            "entrega": [
                "Entrega los dos ángulos, la comparación y una explicación del efecto de la distancia.",
            ],
        },
        "teacher": {
            "proposito": "Calcula ángulos de visión con trigonometría y compara el efecto de la distancia.",
            "evidencia": "Ángulos aprox. 22.6° y 11.4°, con explicación de la disminución al alejarse.",
            "secuencia": [
                ("Modelado breve (10 min).", "Dibuja con el grupo el triángulo rectángulo y muestra por qué se usa la mitad de la altura."),
                ("Práctica en parejas (20 min).", "Una persona calcula el cartel cercano y la otra el lejano. Comparan y verifican."),
                ("Cierre (15 min).", "Pide explicar por qué el ángulo disminuye. Si usan la altura completa, vuelve al triángulo."),
            ],
            "respuestas": [
                "Cartel cercano: ángulo mitad = arctan(1/5) aprox. 11.31°; ángulo completo aprox. 22.6°.",
                "Cartel lejano: ángulo mitad = arctan(1/10) aprox. 5.71°; ángulo completo aprox. 11.4°.",
                "El cartel cercano ocupa un ángulo mayor.",
                "Al aumentar la distancia, el ángulo de visión disminuye.",
            ],
            "criterios": [
                ["Modela el ángulo", "Usa la altura completa sin dividir.", "Confunde catetos.", "Plantea la tangente del ángulo mitad.", "Justifica el triángulo rectángulo."],
                ["Calcula", "No calcula.", "Comete errores.", "Obtiene aprox. 22.6° y 11.4°.", "Verifica con la tangente."],
                ["Compara", "No compara.", "Compara sin datos.", "Explica la diferencia.", "Generaliza el efecto de la distancia."],
            ],
        },
    },
    {
        "id": "mat-forma-4-05",
        "grade": "4",
        "tarea": "Valida una maqueta construida con dos escalas distintas comparando sus dimensiones y áreas.",
        "evidencia": "Medidas en cada escala, áreas y conclusión sobre la equivalencia de la maqueta.",
        "apoyo": "Tabla de escalas y un ejemplo de conversión de longitudes y áreas.",
        "student": {
            "reto": [
                "Una sala de 5 m por 4 m se modela a escala 1:50 y a escala 1:100. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Escala", "Largo (cm)", "Ancho (cm)", "Área (cm²)"],
                "rows": [["1:50", "10", "8", "80"], ["1:100", "5", "4", "20"]],
            },
            "steps": [
                "Convierte el largo y el ancho de la sala a centímetros.",
                "Divide entre 50 y entre 100 para obtener las medidas de cada maqueta.",
                "Calcula el área de cada maqueta en centímetros cuadrados.",
                "Compara las áreas y explica cómo cambia al duplicar la escala.",
            ],
            "entrega": [
                "Entrega las medidas y áreas de ambas maquetas, y una conclusión sobre la escala.",
            ],
        },
        "teacher": {
            "proposito": "Compara maquetas a escalas distintas y reconoce que el área cambia con el cuadrado de la escala.",
            "evidencia": "Medidas 10×8 cm y 5×4 cm; áreas 80 cm² y 20 cm²; relación 4.",
            "secuencia": [
                ("Modelado breve (10 min).", "Convierte con el grupo 5 m a cm y divide entre 50. Muestra la diferencia con 1:100."),
                ("Práctica en parejas (20 min).", "Una persona calcula la maqueta 1:50 y la otra la 1:100. Comparan las áreas."),
                ("Cierre (15 min).", "Pide explicar por qué el área no se reduce a la mitad. Si comparan solo longitudes, vuelve a las áreas."),
            ],
            "respuestas": [
                "5 m = 500 cm y 4 m = 400 cm.",
                "Escala 1:50: 500/50 = 10 cm y 400/50 = 8 cm.",
                "Escala 1:100: 500/100 = 5 cm y 400/100 = 4 cm.",
                "Áreas: 80 cm² y 20 cm²; al duplicar la escala, el área se multiplica por 4.",
            ],
            "criterios": [
                ["Convierte longitudes", "No convierte a cm.", "Divide mal.", "Obtiene 10×8 y 5×4 cm.", "Explica la escala."],
                ["Calcula áreas", "No multiplica.", "Suma lados.", "Obtiene 80 y 20 cm².", "Relaciona las áreas."],
                ["Concluye", "No concluye.", "Conclusión sin datos.", "Explica la relación 4.", "Generaliza el efecto de la escala en áreas."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # mat-forma · 5.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "mat-forma-5-01",
        "grade": "5",
        "tarea": "Rediseña una sala a escala dejando una franja de circulación accesible y calcula el área útil.",
        "evidencia": "Área total, área de circulación, área útil y decisión justificada.",
        "apoyo": "Plano a escala y una tabla de áreas por zona.",
        "student": {
            "reto": [
                "Una sala mide 6 m por 5 m. Se debe dejar una franja de circulación de 1.5 m a lo largo de un lado. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Zona", "Medida", "Área (m²)"],
                "rows": [["Sala total", "6 × 5", "30"], ["Circulación", "6 × 1.5", "9"], ["Zona útil", "6 × 3.5", "21"]],
            },
            "steps": [
                "Calcula el área total de la sala.",
                "Calcula el área ocupada por la franja de circulación.",
                "Resta el área de circulación para obtener la zona útil.",
                "Explica si el diseño cumple con la circulación accesible y justifica.",
            ],
            "entrega": [
                "Entrega las tres áreas y una conclusión sobre la accesibilidad del diseño.",
            ],
        },
        "teacher": {
            "proposito": "Evalúa un diseño de espacio con una restricción de circulación y calcula áreas.",
            "evidencia": "Área total 30 m², circulación 9 m² y zona útil 21 m².",
            "secuencia": [
                ("Modelado breve (10 min).", "Dibuja con el grupo la franja de 1.5 m y calcula su área. Relaciona la restricción con el diseño."),
                ("Práctica en parejas (20 min).", "Una persona calcula la circulación y la otra la zona útil. Comparan y verifican."),
                ("Cierre (15 min).", "Pide concluir sobre la accesibilidad. Si ignoran la franja, vuelve al plano."),
            ],
            "respuestas": [
                "Área total: 6 · 5 = 30 m².",
                "Circulación: 6 · 1.5 = 9 m².",
                "Zona útil: 30 - 9 = 21 m², equivalente a 6 · 3.5.",
                "El diseño deja 1.5 m de circulación y conserva 21 m² útiles.",
            ],
            "criterios": [
                ["Calcula áreas", "No multiplica.", "Confunde zonas.", "Obtiene 30, 9 y 21 m².", "Explica cada zona."],
                ["Aplica la restricción", "No deja la franja.", "Usa otra medida.", "Resta la circulación.", "Justifica la accesibilidad."],
                ["Concluye", "No concluye.", "Conclusión sin datos.", "Evalúa el diseño.", "Propone una mejora."],
            ],
        },
    },
    {
        "id": "mat-forma-5-02",
        "grade": "5",
        "tarea": "Calcula una distancia inaccesible mediante triangulación con dos puntos de observación.",
        "evidencia": "Ángulos identificados, ley de senos aplicada y distancia aproximada.",
        "apoyo": "Esquema del triángulo y una tabla de senos.",
        "student": {
            "reto": [
                "Desde dos puntos separados 50 m se observa un mismo objeto. Los ángulos medidos son 60° y 50°. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Dato", "Valor"],
                "rows": [["Base (m)", "50"], ["Ángulo A", "60°"], ["Ángulo B", "50°"], ["Tercer ángulo", "70°"]],
            },
            "steps": [
                "Calcula el tercer ángulo del triángulo.",
                "Identifica el lado opuesto a cada ángulo.",
                "Aplica la ley de senos para hallar la distancia buscada.",
                "Verifica que el resultado sea coherente con el esquema.",
            ],
            "entrega": [
                "Entrega el tercer ángulo, la ley de senos aplicada y la distancia aproximada.",
            ],
        },
        "teacher": {
            "proposito": "Aplica la ley de senos para resolver una distancia inaccesible por triangulación.",
            "evidencia": "Tercer ángulo 70° y distancia aprox. 40.75 m.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo el tercer ángulo y escribe la ley de senos. Identifica los lados."),
                ("Práctica en parejas (20 min).", "Una persona sustituye los valores y la otra verifica. Comparan la coherencia del resultado."),
                ("Cierre (15 min).", "Pide explicar por qué se usa ley de senos. Si confunden lados y ángulos, vuelve al esquema."),
            ],
            "respuestas": [
                "Tercer ángulo: 180° - 60° - 50° = 70°.",
                "Ley de senos: d / sen 50° = 50 / sen 70°.",
                "d = 50 · sen 50° / sen 70° aprox. 50 · 0.766 / 0.940 aprox. 40.75 m.",
                "La distancia es coherente con el esquema y la base de 50 m.",
            ],
            "criterios": [
                ["Calcula el tercer ángulo", "No resta.", "Resta mal.", "Obtiene 70°.", "Explica la suma de ángulos."],
                ["Aplica la ley de senos", "No la usa.", "Confunde lados y ángulos.", "Plantea la proporción correcta.", "Justifica la elección."],
                ["Calcula y verifica", "No calcula.", "Comete errores.", "Obtiene aprox. 40.75 m.", "Evalúa la coherencia del resultado."],
            ],
        },
    },
    {
        "id": "mat-forma-5-03",
        "grade": "5",
        "tarea": "Selecciona un envase comparando capacidad y superficie entre un cilindro y un cubo.",
        "evidencia": "Volúmenes, superficies y decisión justificada según capacidad y material.",
        "apoyo": "Tabla de fórmulas y un ejemplo de volumen y superficie del cilindro.",
        "student": {
            "reto": [
                "Se comparan un cilindro de radio 4 cm y altura 10 cm con un cubo de 8 cm de arista. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Envase", "Volumen (cm³)", "Superficie (cm²)"],
                "rows": [["Cilindro", "aprox. 502.4", "aprox. 351.7"], ["Cubo", "512", "384"]],
            },
            "steps": [
                "Calcula el volumen del cilindro y del cubo.",
                "Calcula la superficie total de cada envase.",
                "Compara capacidad y superficie para cada uno.",
                "Elige el envase más conveniente y justifica según el criterio usado.",
            ],
            "entrega": [
                "Entrega volúmenes, superficies, comparación y decisión justificada.",
            ],
        },
        "teacher": {
            "proposito": "Compara envases por volumen y superficie y sustenta una elección con criterios.",
            "evidencia": "Cilindro aprox. 502.4 cm³ y 351.7 cm²; cubo 512 cm³ y 384 cm².",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo el volumen del cilindro y el del cubo. Muestra las fórmulas."),
                ("Práctica en parejas (20 min).", "Una persona calcula superficies y la otra compara. Discuten qué criterio conviene."),
                ("Cierre (15 min).", "Pide justificar la elección. Si comparan solo volumen, pregunta por el material del envase."),
            ],
            "respuestas": [
                "Cilindro: V = 3.14 · 4² · 10 = 502.4 cm³.",
                "Superficie del cilindro: 2 · 3.14 · 4² + 2 · 3.14 · 4 · 10 aprox. 351.7 cm².",
                "Cubo: V = 8³ = 512 cm³; superficie = 6 · 8² = 384 cm².",
                "El cubo tiene más capacidad y más superficie; el cilindro usa menos material para casi la misma capacidad.",
            ],
            "criterios": [
                ["Calcula volúmenes", "No aplica fórmulas.", "Confunde radio y diámetro.", "Obtiene aprox. 502.4 y 512 cm³.", "Explica las fórmulas."],
                ["Calcula superficies", "Olvida caras.", "Comete errores.", "Obtiene aprox. 351.7 y 384 cm².", "Justifica cada término."],
                ["Decide", "No decide.", "Decide sin datos.", "Compara con criterios.", "Sustenta la elección según el uso."],
            ],
        },
    },
    {
        "id": "mat-forma-5-04",
        "grade": "5",
        "tarea": "Evalúa el error de escala de un mapa y redacta un informe con la diferencia encontrada.",
        "evidencia": "Distancia según escala, distancia real, error absoluto y relativo.",
        "apoyo": "Tabla de escala y un ejemplo de error relativo con otros datos.",
        "student": {
            "reto": [
                "Un mapa está a escala 1:10000. Una distancia medida en el mapa es 8 cm, pero la distancia real es 850 m. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Dato", "Valor"],
                "rows": [
                    ["Escala", "1:10000"],
                    ["Medida en el mapa", "8 cm"],
                    ["Distancia según escala", "800 m"],
                    ["Distancia real", "850 m"],
                    ["Error", "50 m, aprox. 5.9 %"],
                ],
            },
            "steps": [
                "Convierte la medida del mapa a distancia real usando la escala.",
                "Compara la distancia según escala con la distancia real.",
                "Calcula el error absoluto y el error relativo.",
                "Redacta una conclusión sobre la confiabilidad de la medida.",
            ],
            "entrega": [
                "Entrega la distancia según escala, el error absoluto y relativo, y una conclusión redactada.",
            ],
        },
        "teacher": {
            "proposito": "Evalúa errores de escala y comunica la confiabilidad de una medición.",
            "evidencia": "Distancia 800 m, error de 50 m y error relativo aprox. 5.9 %.",
            "secuencia": [
                ("Modelado breve (10 min).", "Convierte con el grupo 8 cm a la escala 1:10000 y compara con 850 m."),
                ("Práctica en parejas (20 min).", "Una persona calcula el error absoluto y la otra el relativo. Redactan una conclusión."),
                ("Cierre (15 min).", "Pide evaluar la confiabilidad. Si solo restan, pregunta qué significa el porcentaje."),
            ],
            "respuestas": [
                "Distancia según escala: 8 cm · 10000 = 80000 cm = 800 m.",
                "Error absoluto: 850 - 800 = 50 m.",
                "Error relativo: 50 / 850 aprox. 0.059, es decir, 5.9 %.",
                "La medida tiene un error cercano al 6 %, aceptable según el uso del mapa.",
            ],
            "criterios": [
                ["Convierte la escala", "No convierte.", "Confunde unidades.", "Obtiene 800 m.", "Explica la escala."],
                ["Calcula errores", "No calcula.", "Confunde absoluto y relativo.", "Obtiene 50 m y 5.9 %.", "Distingue ambos errores."],
                ["Concluye", "No concluye.", "Conclusión sin datos.", "Evalúa la confiabilidad.", "Propone cómo reducir el error."],
            ],
        },
    },
    {
        "id": "mat-forma-5-05",
        "grade": "5",
        "tarea": "Verifica una ruta con coordenadas y ángulos, calcula longitudes y comprueba el ángulo entre tramos.",
        "evidencia": "Longitudes de los tramos, distancia total y verificación del ángulo recto.",
        "apoyo": "Plano con coordenadas y una tabla de distancias.",
        "student": {
            "reto": [
                "Una ruta pasa por A(0,0), B(6,0) y C(6,8). Los datos son simulados.",
            ],
            "table": {
                "headers": ["Tramo", "Cálculo", "Longitud"],
                "rows": [["AB", "6 - 0", "6"], ["BC", "8 - 0", "8"], ["AC", "raíz de (6² + 8²)", "10"]],
            },
            "steps": [
                "Calcula las longitudes de AB y BC a partir de las coordenadas.",
                "Calcula la distancia AC usando el teorema de Pitágoras.",
                "Determina el ángulo entre AB y BC y explica por qué es recto.",
                "Verifica que las longitudes cumplan el teorema de Pitágoras.",
            ],
            "entrega": [
                "Entrega las longitudes, el ángulo entre tramos y la verificación con Pitágoras.",
            ],
        },
        "teacher": {
            "proposito": "Verifica una ruta en el plano con distancias y ángulos, aplicando Pitágoras.",
            "evidencia": "AB = 6, BC = 8, AC = 10 y ángulo recto en B.",
            "secuencia": [
                ("Modelado breve (10 min).", "Ubica con el grupo los puntos y muestra que AB es horizontal y BC vertical."),
                ("Práctica en parejas (20 min).", "Una persona calcula longitudes y la otra verifica Pitágoras. Comparan el ángulo."),
                ("Cierre (15 min).", "Pide explicar por qué el ángulo es recto. Si suman coordenadas, vuelve al plano."),
            ],
            "respuestas": [
                "AB = 6 y BC = 8.",
                "AC = raíz de (6² + 8²) = raíz de 100 = 10.",
                "AB es horizontal y BC es vertical, por eso el ángulo en B es de 90°.",
                "Verificación: 6² + 8² = 36 + 64 = 100 = 10².",
            ],
            "criterios": [
                ["Calcula longitudes", "No usa coordenadas.", "Confunde tramos.", "Obtiene 6, 8 y 10.", "Explica cada cálculo."],
                ["Determina el ángulo", "No lo identifica.", "Confunde horizontal y vertical.", "Indica 90° en B.", "Justifica con las direcciones."],
                ["Verifica", "No verifica.", "Verifica con errores.", "Comprueba con Pitágoras.", "Generaliza a otras rutas."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # com-escritura · 1.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "com-escritura-1-01",
        "grade": "1",
        "tarea": "Escribe instrucciones ordenadas para cuidar un préstamo de aula y las revisa con una lista de control.",
        "evidencia": "Instrucciones numeradas, verbos en imperativo y lista de control con al menos tres criterios.",
        "apoyo": "Lista de pasos y una columna para marcar si cada instrucción es clara y está en orden.",
        "student": {
            "reto": [
                "En el aula se prestan libros y juegos. Antes de devolverlos, el equipo debe explicar cómo cuidarlos. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Material", "Cuidado principal"],
                "rows": [["Libro", "Forrar y no doblar las hojas"], ["Juego de mesa", "Guardar las piezas en su bolsa"]],
            },
            "steps": [
                "Elige tres materiales del préstamo y anota el cuidado principal de cada uno.",
                "Ordena las acciones desde lo primero hasta lo último que debe hacer una persona.",
                "Escribe cada instrucción con un verbo en imperativo y una idea por paso.",
                "Revisa con tu lista de control que todas las instrucciones sean claras y estén en orden.",
            ],
            "entrega": [
                "Entrega las instrucciones numeradas y la lista de control usada para revisarlas.",
            ],
        },
        "teacher": {
            "proposito": "Escribe un texto instructivo breve, ordena las acciones y usa verbos en imperativo para guiar a un lector.",
            "evidencia": "Tres a cinco instrucciones ordenadas, con verbos en imperativo y revisión con lista de control.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra con el grupo la diferencia entre 'el libro se forra' y 'forra el libro'. Señala por qué el imperativo guía mejor al lector."),
                ("Práctica en parejas (20 min).", "Cada pareja elige materiales, escribe sus instrucciones y las intercambia para comprobar el orden y la claridad."),
                ("Cierre (15 min).", "Pide leer una instrucción al grupo y preguntar qué paso falta. Mejoran la versión final con la lista de control."),
            ],
            "respuestas": [
                "Ejemplo: 1. Forra el libro antes de usarlo. 2. Pasa las hojas con cuidado. 3. Devuélvelo en la fecha acordada.",
                "Las instrucciones deben tener una acción por paso y comenzar con un verbo en imperativo.",
                "La lista de control puede incluir: está numerado, usa imperativos, una idea por paso y se entiende sin ayuda.",
            ],
            "criterios": [
                ["Ordena las acciones", "No sigue una secuencia.", "Mezcla pasos o repite acciones.", "Ordena los pasos de forma lógica.", "Explica por qué ese orden evita errores."],
                ["Usa verbos adecuados", "Escribe oraciones sin verbo claro.", "Usa pocos imperativos.", "Emplea imperativos en la mayoría de pasos.", "Mantiene el imperativo y ajusta el tono al lector."],
                ["Revisa el texto", "No revisa.", "Corrige solo la ortografía.", "Usa la lista de control y mejora el texto.", "Justifica los cambios con criterios de claridad."],
            ],
        },
    },
    {
        "id": "com-escritura-1-02",
        "grade": "1",
        "tarea": "Escribe una postal sobre Socchabamba con saludo, descripción de dos lugares y despedida.",
        "evidencia": "Postal con saludo, dos lugares descritos con detalles sensoriales y despedida coherente.",
        "apoyo": "Esquema de postal con tres partes y una lista de adjetivos y conectores de lugar.",
        "student": {
            "reto": [
                "La biblioteca escolar invita a escribir una postal a una persona de otra región para contarle cómo es Socchabamba. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Parte de la postal", "Qué incluir"],
                "rows": [["Saludo", "Nombre de la persona"], ["Cuerpo", "Dos lugares y detalles"], ["Despedida", "Firma y cierre"]],
            },
            "steps": [
                "Elige dos lugares de Socchabamba y anota qué se ve, se escucha o se siente en cada uno.",
                "Escribe un saludo breve y presenta el propósito de la postal.",
                "Describe los dos lugares en párrafos separados, usando adjetivos y conectores de lugar.",
                "Cierra con una despedida y revisa tildes, mayúsculas y coherencia.",
            ],
            "entrega": [
                "Entrega la postal completa y una lista de los detalles sensoriales que incluiste.",
            ],
        },
        "teacher": {
            "proposito": "Escribe una postal descriptiva, organiza la información en partes y usa detalles sensoriales para crear una imagen mental.",
            "evidencia": "Postal con saludo, dos lugares descritos y despedida; al menos tres detalles sensoriales.",
            "secuencia": [
                ("Modelado breve (10 min).", "Lee una postal modelo y marca con el grupo saludo, cuerpo y despedida. Señala los adjetivos que ayudan a imaginar el lugar."),
                ("Práctica en parejas (20 min).", "Una persona describe un lugar y la otra aporta un detalle sensorial. Luego escriben sus postales y se revisan."),
                ("Cierre (15 min).", "Pide intercambiar postales y dibujar lo que imaginaron. Comentan qué detalle ayudó más a imaginar el lugar."),
            ],
            "respuestas": [
                "Ejemplo de saludo: 'Hola, Lucía: te escribo desde Socchabamba para contarte cómo es mi pueblo.'",
                "Ejemplo de descripción: 'En la plaza hay una banca de madera bajo un árbol; por las tardes se escucha el viento y el murmullo de la feria.'",
                "La despedida debe cerrar con una frase afectuosa y la firma de quien escribe.",
            ],
            "criterios": [
                ["Organiza la postal", "No distingue las partes.", "Falta saludo o despedida.", "Incluye saludo, cuerpo y despedida.", "Las partes se conectan con un propósito claro."],
                ["Describe los lugares", "Nombra sin describir.", "Usa detalles generales.", "Describe dos lugares con detalles.", "Selecciona detalles sensoriales que crean una imagen."],
                ["Cuida la escritura", "Errores que impiden leer.", "Varios errores de tildes y mayúsculas.", "Texto comprensible con pocos errores.", "Revisa y corrige con autonomía."],
            ],
        },
    },
    {
        "id": "com-escritura-1-03",
        "grade": "1",
        "tarea": "Escribe un relato breve sobre una tarde de feria imaginada, con personajes, un problema y un cierre.",
        "evidencia": "Relato con inicio, problema y desenlace; personajes identificables y detalles del ambiente.",
        "apoyo": "Esquema de inicio, problema y desenlace, y una lista de conectores temporales.",
        "student": {
            "reto": [
                "Escribe un relato sobre una tarde de feria imaginada en Socchabamba. Los hechos son simulados y puedes inventar los personajes.",
            ],
            "table": None,
            "steps": [
                "Decide quiénes participan, dónde están y qué buscan en la feria.",
                "Escribe el inicio presentando a los personajes y el lugar.",
                "Presenta un problema sencillo, por ejemplo, la pérdida de un objeto o un encuentro inesperado.",
                "Resuelve el problema en el desenlace y revisa que los hechos sigan un orden temporal.",
            ],
            "entrega": [
                "Entrega el relato y marca con colores el inicio, el problema y el desenlace.",
            ],
        },
        "teacher": {
            "proposito": "Escribe un relato breve con estructura narrativa y usa detalles del ambiente para situar las acciones.",
            "evidencia": "Relato con inicio, problema y desenlace; personajes y ambiente reconocibles.",
            "secuencia": [
                ("Modelado breve (10 min).", "Cuenta una anécdota breve y pide al grupo identificar inicio, problema y desenlace. Escribe en la pizarra conectores como 'primero', 'de pronto' y 'al final'."),
                ("Práctica en parejas (20 min).", "Cada pareja planifica personajes y problema en una hoja. Luego escribe el relato y señala las tres partes."),
                ("Cierre (15 min).", "Pide leer un relato y preguntar si el problema se resuelve. Sugieren un detalle para mejorar el ambiente."),
            ],
            "respuestas": [
                "Un inicio posible: 'Aquella tarde, Rosa y su hermano llegaron a la feria con una sola moneda para compartir.'",
                "El problema puede ser la pérdida de la moneda o la confusión entre los puestos.",
                "El desenlace debe mostrar cómo se resuelve y qué aprenden los personajes.",
            ],
            "criterios": [
                ["Estructura el relato", "No hay inicio, problema ni final.", "Falta una de las partes.", "Presenta las tres partes.", "Las partes se encadenan con causa y efecto."],
                ["Construye personajes", "No se distinguen.", "Los personajes no tienen propósito.", "Los personajes actúan y buscan algo.", "Los personajes cambian o aprenden algo."],
                ["Sitúa el ambiente", "No describe el lugar.", "Menciona el lugar sin detalles.", "Incluye detalles de la feria.", "Los detalles del ambiente aportan a la historia."],
            ],
        },
    },
    {
        "id": "com-escritura-1-04",
        "grade": "1",
        "tarea": "Escribe un anuncio para invitar a las familias a una jornada de lectura, con datos esenciales y un lema.",
        "evidencia": "Anuncio con qué, cuándo y dónde; lema breve y una invitación clara.",
        "apoyo": "Tabla de datos esenciales y una lista de verbos para invitar.",
        "student": {
            "reto": [
                "El aula organiza una jornada de lectura y necesita un anuncio escrito para invitar a las familias. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Dato", "Información"],
                "rows": [["Qué", "Jornada de lectura en voz alta"], ["Cuándo", "Viernes 4 de octubre, 3 p. m."], ["Dónde", "Patio del aula"]],
            },
            "steps": [
                "Identifica a quién va dirigido el anuncio y qué acción quieres lograr.",
                "Incluye los datos esenciales: qué, cuándo y dónde.",
                "Crea un lema breve que despierte interés y una invitación final.",
                "Revisa que el anuncio se entienda en una lectura rápida.",
            ],
            "entrega": [
                "Entrega el anuncio con los datos esenciales destacados y el lema subrayado.",
            ],
        },
        "teacher": {
            "proposito": "Escribe un anuncio breve con información esencial, un lema y una invitación clara al público.",
            "evidencia": "Anuncio con qué, cuándo y dónde; lema y llamada a la acción.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra dos anuncios y pregunta cuál se entiende mejor. Señala que los datos esenciales deben verse de un vistazo."),
                ("Práctica en parejas (20 min).", "Cada pareja escribe su anuncio y lo prueba con otra pareja: ¿quedó claro qué, cuándo y dónde?"),
                ("Cierre (15 min).", "Elige dos anuncios y pide al grupo señalar el lema y la invitación. Mejoran la claridad de los datos."),
            ],
            "respuestas": [
                "Ejemplo de lema: 'Leer nos acerca: ven a escuchar historias.'",
                "El anuncio debe incluir: jornada de lectura en voz alta, viernes 4 de octubre a las 3 p. m. y patio del aula.",
                "La invitación final puede ser: 'Te esperamos con tu familia.'",
            ],
            "criterios": [
                ["Incluye datos esenciales", "Faltan dos o más datos.", "Falta un dato esencial.", "Incluye qué, cuándo y dónde.", "Jerarquiza los datos para una lectura rápida."],
                ["Escribe el lema", "No hay lema.", "El lema no se relaciona con el tema.", "El lema es breve y pertinente.", "El lema y la invitación se refuerzan."],
                ["Ajusta al lector", "No se entiende a quién invita.", "El tono es confuso.", "Invita con claridad a las familias.", "Usa un tono cálido y preciso."],
            ],
        },
    },
    {
        "id": "com-escritura-1-05",
        "grade": "1",
        "tarea": "Describe un espacio escolar con orden espacial y detalles precisos para que otra persona lo imagine.",
        "evidencia": "Descripción organizada de lo general a lo particular, con conectores espaciales y adjetivos precisos.",
        "apoyo": "Plano sencillo del espacio y una lista de conectores de lugar.",
        "student": {
            "reto": [
                "Describe un espacio de la escuela para que una persona que no lo conoce pueda imaginarlo. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Espacio", "Tres detalles observados"],
                "rows": [["Patio", "Banca de madera, mural de colores, árbol que da sombra"]],
            },
            "steps": [
                "Elige un espacio y obsérvalo con calma: qué hay, cómo es y qué se escucha.",
                "Escribe una idea general del espacio y luego los detalles.",
                "Ordena el recorrido con conectores como 'al fondo', 'a la derecha' y 'junto a'.",
                "Revisa que cada detalle use un adjetivo preciso y que no se repitan palabras.",
            ],
            "entrega": [
                "Entrega la descripción y un pequeño plano con las referencias que usaste.",
            ],
        },
        "teacher": {
            "proposito": "Escribe una descripción organizada con conectores espaciales y adjetivos que permitan imaginar el lugar.",
            "evidencia": "Descripción de lo general a lo particular, con al menos tres conectores y adjetivos precisos.",
            "secuencia": [
                ("Modelado breve (10 min).", "Describe oralmente el aula y pide al grupo dibujar lo que escucha. Pregunta qué palabras ayudaron a ubicar los objetos."),
                ("Práctica en parejas (20 min).", "Cada pareja observa un espacio, anota detalles y escribe la descripción. Luego la lee para que la otra pareja dibuje."),
                ("Cierre (15 min).", "Comparan el dibujo con el espacio real y mejoran los conectores o adjetivos que causaron confusión."),
            ],
            "respuestas": [
                "Ejemplo: 'El patio es amplio. Al fondo hay un mural de colores; a la derecha, una banca de madera junto a un árbol frondoso.'",
                "Los conectores de lugar permiten seguir un recorrido: 'al fondo', 'a la derecha', 'junto a', 'detrás de'.",
                "Los adjetivos deben ser precisos: 'frondoso' en lugar de 'bonito'.",
            ],
            "criterios": [
                ["Organiza el espacio", "Los detalles están desordenados.", "Cambia de lugar sin aviso.", "Sigue un orden espacial claro.", "El recorrido guía la lectura sin esfuerzo."],
                ["Usa conectores", "No usa conectores.", "Usa uno o dos de forma repetida.", "Emplea varios conectores de lugar.", "Los conectores crean un plano mental preciso."],
                ["Elige adjetivos", "Usa adjetivos vagos.", "Repite los mismos adjetivos.", "Usa adjetivos precisos y variados.", "Los adjetivos distinguen el espacio de otros."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # com-escritura · 2.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "com-escritura-2-01",
        "grade": "2",
        "tarea": "Escribe una crónica sobre una feria de ciencias simulada, ordenando los hechos y citando una voz.",
        "evidencia": "Crónica con entrada, hechos en orden cronológico, una cita y un cierre.",
        "apoyo": "Línea de tiempo con horas y una columna para anotar testigos.",
        "student": {
            "reto": [
                "El periódico escolar publicará una crónica sobre una feria de ciencias simulada. Los datos son inventados para la actividad.",
            ],
            "table": {
                "headers": ["Hora", "Hecho"],
                "rows": [["9:00", "Apertura de la feria"], ["10:30", "Presentación de proyectos"], ["12:00", "Entrega de reconocimientos"]],
            },
            "steps": [
                "Ordena los hechos en una línea de tiempo y elige el más importante para comenzar.",
                "Escribe una entrada que responda qué pasó, dónde y cuándo.",
                "Relata los hechos en orden cronológico e incluye una cita de una persona que participó.",
                "Cierra con una frase que muestre el ambiente o el resultado de la jornada.",
            ],
            "entrega": [
                "Entrega la crónica con la línea de tiempo y la cita marcada.",
            ],
        },
        "teacher": {
            "proposito": "Escribe una crónica breve que ordena hechos y combina la información con la voz de un testigo.",
            "evidencia": "Crónica con entrada, tres hechos ordenados, una cita y cierre.",
            "secuencia": [
                ("Modelado breve (10 min).", "Lee una crónica breve y pide al grupo señalar la entrada y el orden de los hechos. Distingue crónica de noticia."),
                ("Práctica en parejas (20 min).", "Cada pareja ordena la línea de tiempo, redacta la entrada y elige una cita. Revisan que la cita aporte información."),
                ("Cierre (15 min).", "Pide leer la entrada y preguntar si invita a seguir leyendo. Mejoran el cierre para mostrar el ambiente."),
            ],
            "respuestas": [
                "Entrada posible: 'La feria de ciencias abrió a las 9 a. m. con doce proyectos y una gran expectativa.'",
                "Los hechos deben seguir el orden de la tabla: apertura, presentación de proyectos y reconocimientos.",
                "Cita posible: 'Nos preparamos una semana para explicar el proyecto', contó una estudiante.",
            ],
            "criterios": [
                ["Ordena los hechos", "No hay orden reconocible.", "Salta de un momento a otro.", "Sigue el orden cronológico.", "El orden ayuda a comprender el ambiente."],
                ["Incluye una voz", "No incluye testigos.", "La cita no aporta información.", "Incluye una cita pertinente.", "La cita contrasta o enriquece los hechos."],
                ["Escribe la entrada", "No se entiende qué pasó.", "Falta información esencial.", "Responde qué, dónde y cuándo.", "La entrada atrae y resume la jornada."],
            ],
        },
    },
    {
        "id": "com-escritura-2-02",
        "grade": "2",
        "tarea": "Escribe una carta de solicitud a la dirección para conseguir un espacio fijo de lectura en el aula.",
        "evidencia": "Carta con saludo formal, pedido claro, dos razones y despedida.",
        "apoyo": "Esquema de carta formal y una lista de expresiones de cortesía.",
        "student": {
            "reto": [
                "El aula necesita un espacio fijo para leer. Escribe una carta de solicitud a la dirección. Los datos son simulados.",
            ],
            "table": None,
            "steps": [
                "Escribe el saludo y presenta brevemente a quién representas.",
                "Explica el pedido con claridad: qué espacio necesitan y para qué.",
                "Incluye dos razones que justifiquen la solicitud.",
                "Cierra con una despedida formal y revisa el uso de 'usted'.",
            ],
            "entrega": [
                "Entrega la carta completa y subraya el pedido y las dos razones.",
            ],
        },
        "teacher": {
            "proposito": "Escribe una carta formal de solicitud con un pedido claro, razones y un registro respetuoso.",
            "evidencia": "Carta con estructura formal, pedido explícito y dos razones pertinentes.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra la diferencia entre 'quiero un espacio' y 'solicito respetuosamente un espacio'. Señala las partes de la carta."),
                ("Práctica en parejas (20 min).", "Cada pareja redacta el pedido y las razones. Intercambian cartas y comprueban si el pedido se entiende."),
                ("Cierre (15 min).", "Revisan el registro formal: 'usted', saludo y despedida. Mejoran una frase que suene impositiva."),
            ],
            "respuestas": [
                "Saludo posible: 'Estimada directora: Reciba un cordial saludo.'",
                "Pedido posible: 'Solicito respetuosamente que se asigne un espacio fijo del aula para la lectura.'",
                "Razones posibles: facilita el acceso a los libros y permite usar los tiempos muertos para leer.",
            ],
            "criterios": [
                ["Presenta el pedido", "No se entiende qué solicita.", "El pedido es ambiguo.", "El pedido es claro y directo.", "El pedido se relaciona con una necesidad del aula."],
                ["Justifica con razones", "No da razones.", "Da una razón poco clara.", "Incluye dos razones pertinentes.", "Las razones se apoyan en beneficios concretos."],
                ["Usa registro formal", "Tutea o usa un tono impositivo.", "Mezcla registros.", "Usa 'usted' y fórmulas de cortesía.", "Mantiene un tono respetuoso y preciso."],
            ],
        },
    },
    {
        "id": "com-escritura-2-03",
        "grade": "2",
        "tarea": "Escribe una noticia para el mural escolar sobre una exposición ficticia de trabajos.",
        "evidencia": "Noticia con titular, entrada que responde las preguntas básicas y cuerpo con detalles.",
        "apoyo": "Tabla de las preguntas básicas y un ejemplo de titular.",
        "student": {
            "reto": [
                "El mural escolar necesita una noticia sobre una exposición ficticia de trabajos de estudiantes. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Pregunta", "Respuesta"],
                "rows": [["Qué", "Exposición de maquetas"], ["Quién", "Estudiantes de 2.º"], ["Cuándo", "Jueves 10"], ["Dónde", "Patio central"]],
            },
            "steps": [
                "Escribe un titular breve que resuma el hecho principal.",
                "Redacta una entrada que responda qué, quién, cuándo y dónde.",
                "Agrega un cuerpo con detalles: qué se expuso y cómo participó el público.",
                "Incluye una fuente o testimonio y revisa que no haya opiniones personales.",
            ],
            "entrega": [
                "Entrega la noticia con el titular y la entrada marcados.",
            ],
        },
        "teacher": {
            "proposito": "Escribe una noticia breve con titular, entrada informativa y cuerpo con detalles verificables.",
            "evidencia": "Noticia con titular, entrada que responde las preguntas básicas y una fuente.",
            "secuencia": [
                ("Modelado breve (10 min).", "Analiza con el grupo un titular y su entrada. Pregunta qué información no puede faltar."),
                ("Práctica en parejas (20 min).", "Cada pareja escribe titular y entrada, y luego agrega el cuerpo. Comprueban que no haya opiniones."),
                ("Cierre (15 min).", "Pide leer solo el titular y la entrada: ¿se entiende la noticia? Ajustan lo que falte."),
            ],
            "respuestas": [
                "Titular posible: 'Maquetas de 2.º llenan el patio central en una exposición.'",
                "Entrada posible: 'Estudiantes de 2.º expusieron maquetas el jueves 10 en el patio central.'",
                "El cuerpo puede explicar qué representaban las maquetas y cómo respondió el público.",
            ],
            "criterios": [
                ["Escribe el titular", "No hay titular.", "El titular no resume el hecho.", "El titular es breve y pertinente.", "El titular despierta interés sin exagerar."],
                ["Redacta la entrada", "Faltan datos esenciales.", "Responde solo una o dos preguntas.", "Responde qué, quién, cuándo y dónde.", "La entrada jerarquiza la información."],
                ["Incluye detalles", "No hay cuerpo.", "El cuerpo repite la entrada.", "Agrega detalles y una fuente.", "Los detalles amplían sin opinar."],
            ],
        },
    },
    {
        "id": "com-escritura-2-04",
        "grade": "2",
        "tarea": "Escribe un guion de 30 segundos para un anuncio radial sobre el cuidado del agua.",
        "evidencia": "Guion con entrada, mensaje, dos recomendaciones, cierre y tiempos aproximados.",
        "apoyo": "Tabla de momentos del anuncio y un cronómetro para medir la lectura.",
        "student": {
            "reto": [
                "La radio escolar emitirá un anuncio de 30 segundos sobre el cuidado del agua. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Momento", "Contenido", "Tiempo"],
                "rows": [["Entrada", "Saludo y tema", "5 s"], ["Mensaje", "Dos recomendaciones", "15 s"], ["Cierre", "Lema y despedida", "10 s"]],
            },
            "steps": [
                "Define a quién escuchará el anuncio y qué acción quieres promover.",
                "Escribe una entrada breve que presente el tema.",
                "Incluye dos recomendaciones concretas y fáciles de recordar.",
                "Cierra con un lema y mide la lectura en voz alta para ajustar el tiempo.",
            ],
            "entrega": [
                "Entrega el guion con los tiempos y el lema destacado.",
            ],
        },
        "teacher": {
            "proposito": "Escribe un guion radial breve, organiza el mensaje en momentos y ajusta el texto al tiempo disponible.",
            "evidencia": "Guion de 30 segundos con entrada, dos recomendaciones, cierre y lema.",
            "secuencia": [
                ("Modelado breve (10 min).", "Escucha o lee un anuncio modelo y marca entrada, mensaje y cierre. Cronometra una lectura."),
                ("Práctica en parejas (20 min).", "Cada pareja escribe su guion y lo lee en voz alta. Ajustan palabras para cumplir los 30 segundos."),
                ("Cierre (15 min).", "Pide escuchar dos guiones y comentar qué recomendación se recuerda mejor."),
            ],
            "respuestas": [
                "Entrada posible: 'Hola, comunidad escolar. Hoy hablamos del cuidado del agua.'",
                "Recomendaciones posibles: cerrar el caño mientras te enjabonas y revisar las fugas del aula.",
                "Lema posible: 'Cada gota cuenta. Ciérrala bien.'",
            ],
            "criterios": [
                ["Organiza el guion", "No se distinguen los momentos.", "Falta entrada o cierre.", "Sigue los tres momentos.", "Los momentos se encadenan con fluidez."],
                ["Da recomendaciones", "No da recomendaciones.", "Las recomendaciones son vagas.", "Incluye dos recomendaciones concretas.", "Las recomendaciones son fáciles de recordar y aplicar."],
                ["Ajusta el tiempo", "El texto es demasiado largo o corto.", "No mide la lectura.", "Lee el guion en el tiempo previsto.", "Ajusta palabras sin perder el mensaje."],
            ],
        },
    },
    {
        "id": "com-escritura-2-05",
        "grade": "2",
        "tarea": "Escribe una reseña de un cuento peruano leído en clase y recomienda su lectura.",
        "evidencia": "Reseña con presentación del cuento, valoración de dos aspectos y recomendación.",
        "apoyo": "Tabla de aspectos para valorar y una lista de conectores de opinión.",
        "student": {
            "reto": [
                "Escribe una reseña de un cuento peruano leído en clase para recomendar o no su lectura. Los datos del cuento son simulados.",
            ],
            "table": {
                "headers": ["Aspecto", "Pregunta para valorar"],
                "rows": [["Personajes", "¿Son creíbles y tienen un propósito?"], ["Ambiente", "¿Se describe bien el lugar?"], ["Final", "¿Sorprende o se entiende?"]],
            },
            "steps": [
                "Presenta el título y el autor simulado del cuento.",
                "Resume la historia sin contar el final.",
                "Valora dos aspectos con ejemplos del texto.",
                "Cierra con una recomendación para un tipo de lector.",
            ],
            "entrega": [
                "Entrega la reseña y subraya la valoración y la recomendación.",
            ],
        },
        "teacher": {
            "proposito": "Escribe una reseña que resume, valora con ejemplos y recomienda un cuento a un lector determinado.",
            "evidencia": "Reseña con presentación, resumen sin spoiler, dos valoraciones y recomendación.",
            "secuencia": [
                ("Modelado breve (10 min).", "Lee una reseña modelo y pide identificar el resumen y la valoración. Distingue opinión de ejemplo."),
                ("Práctica en parejas (20 min).", "Cada pareja elige dos aspectos, busca ejemplos y redacta la valoración. Luego escriben la recomendación."),
                ("Cierre (15 min).", "Pide leer una recomendación y preguntar a qué lector le serviría. Ajustan el destinatario."),
            ],
            "respuestas": [
                "Presentación posible: 'El cuento El viaje de la luna, de un autor simulado, narra la travesía de una niña.'",
                "Resumen sin final: se presenta el conflicto, pero no se revela cómo se resuelve.",
                "Valoración con ejemplo: 'Los personajes son creíbles porque sus decisiones muestran miedo y valentía.'",
            ],
            "criterios": [
                ["Presenta y resume", "No presenta el cuento.", "El resumen cuenta el final.", "Presenta y resume sin spoiler.", "El resumen despierta interés."],
                ["Valora con ejemplos", "Solo da una opinión.", "La valoración no tiene ejemplos.", "Valora dos aspectos con ejemplos.", "Relaciona los ejemplos con el efecto en el lector."],
                ["Recomienda", "No recomienda.", "La recomendación es general.", "Recomienda a un tipo de lector.", "Justifica la recomendación con la valoración."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # com-escritura · 3.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "com-escritura-3-01",
        "grade": "3",
        "tarea": "Escribe un artículo de opinión sobre el uso del recreo, con tesis, argumentos y una objeción atendida.",
        "evidencia": "Artículo con tesis clara, dos argumentos con datos, una objeción y una conclusión.",
        "apoyo": "Tabla de preferencias del recreo y un esquema de tesis, argumentos y objeción.",
        "student": {
            "reto": [
                "La revista escolar abre un espacio de opinión sobre el uso del recreo. Los datos de la encuesta son simulados.",
            ],
            "table": {
                "headers": ["Uso del recreo", "Estudiantes que lo prefieren"],
                "rows": [["Deporte", "18"], ["Lectura", "9"], ["Conversación", "13"]],
            },
            "steps": [
                "Escribe una tesis que responda cómo debería organizarse el recreo.",
                "Presenta dos argumentos y apóyalos con los datos de la tabla.",
                "Reconoce una objeción razonable y responde con una idea propia.",
                "Cierra con una conclusión que retome la tesis y proponga una acción.",
            ],
            "entrega": [
                "Entrega el artículo y marca la tesis, los argumentos y la objeción.",
            ],
        },
        "teacher": {
            "proposito": "Escribe un artículo de opinión con tesis, argumentos sustentados en datos y una objeción atendida.",
            "evidencia": "Artículo con tesis, dos argumentos con datos, objeción y conclusión coherente.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra cómo una tesis se sostiene con un dato. Pregunta qué diferencia hay entre opinar y justificar."),
                ("Práctica en parejas (20 min).", "Cada pareja formula la tesis y busca dos datos. Luego escribe la objeción y una respuesta."),
                ("Cierre (15 min).", "Pide leer tesis y conclusión: ¿se corresponden? Mejoran la conclusión para incluir una acción."),
            ],
            "respuestas": [
                "Tesis posible: 'El recreo debe combinar espacios de movimiento y de lectura, porque no todos descansan de la misma manera.'",
                "Argumento con dato: 18 de 40 estudiantes prefieren deporte, pero 9 prefieren leer y 13 conversar.",
                "Objeción posible: 'No hay espacio para todos'; respuesta: organizar turnos por día o por zona.",
            ],
            "criterios": [
                ["Formula la tesis", "No hay postura.", "La tesis es confusa.", "La tesis es clara y discutible.", "La tesis anticipa la organización del texto."],
                ["Argumenta con datos", "No usa datos.", "Usa datos sin interpretarlos.", "Relaciona dos argumentos con datos.", "Los datos sostienen una interpretación propia."],
                ["Atiende la objeción", "Ignora otras posturas.", "Menciona una objeción sin responder.", "Responde a una objeción razonable.", "Integra la objeción para fortalecer la tesis."],
            ],
        },
    },
    {
        "id": "com-escritura-3-02",
        "grade": "3",
        "tarea": "Redacta un informe sobre una encuesta anónima simulada acerca de hábitos de lectura.",
        "evidencia": "Informe con total de encuestados, porcentajes, descripción de resultados y conclusión.",
        "apoyo": "Tabla de respuestas y una fórmula para calcular porcentajes.",
        "student": {
            "reto": [
                "El aula aplicó una encuesta anónima simulada sobre hábitos de lectura. Debes informar los resultados. Los datos son inventados.",
            ],
            "table": {
                "headers": ["Hábito", "Sí", "No"],
                "rows": [["Lee fuera del aula", "16", "14"], ["Visita la biblioteca", "11", "19"], ["Prefiere libro impreso", "22", "8"]],
            },
            "steps": [
                "Calcula el total de encuestados y verifica que coincida en cada fila.",
                "Convierte las respuestas en porcentajes y anótalos.",
                "Describe el resultado principal y un resultado secundario.",
                "Cierra con una conclusión y una recomendación para el aula.",
            ],
            "entrega": [
                "Entrega el informe con la tabla, los porcentajes y la conclusión.",
            ],
        },
        "teacher": {
            "proposito": "Interpreta datos de una encuesta, los expresa en porcentajes y redacta un informe breve con conclusiones.",
            "evidencia": "Informe con total 30, porcentajes correctos, resultados descritos y conclusión.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo el porcentaje de una fila y muestra cómo redactar el resultado sin repetir la tabla."),
                ("Práctica en parejas (20 min).", "Una persona calcula porcentajes y la otra redacta la descripción. Juntos escriben la conclusión."),
                ("Cierre (15 min).", "Pide comparar dos informes y elegir el más claro. Señalan si los porcentajes coinciden con la tabla."),
            ],
            "respuestas": [
                "Total: 30 encuestados en cada fila.",
                "Lee fuera del aula: 16 de 30, es decir, 53.3 %. Visita la biblioteca: 11 de 30, 36.7 %. Prefiere libro impreso: 22 de 30, 73.3 %.",
                "Conclusión posible: la mayoría lee fuera del aula y prefiere el libro impreso, pero la biblioteca se visita poco.",
            ],
            "criterios": [
                ["Calcula porcentajes", "No calcula.", "Comete errores de cálculo.", "Obtiene porcentajes correctos.", "Explica cómo se obtiene cada porcentaje."],
                ["Describe resultados", "Copia la tabla sin explicar.", "Describe solo una fila.", "Describe el resultado principal y uno secundario.", "Jerarquiza los resultados según el objetivo."],
                ["Concluye y recomienda", "No hay conclusión.", "La conclusión repite datos.", "Concluye y recomienda una acción.", "La recomendación se deriva de los datos."],
            ],
        },
    },
    {
        "id": "com-escritura-3-03",
        "grade": "3",
        "tarea": "Escribe el perfil narrativo de un artesano ficticio de Ayabaca para difundirlo en una feria.",
        "evidencia": "Perfil con presentación, datos del oficio, una anécdota y una cita.",
        "apoyo": "Ficha de datos del artesano y un esquema de perfil con anécdota y cita.",
        "student": {
            "reto": [
                "La feria de Ayabaca difundirá el perfil de un artesano ficticio. Escribe su perfil narrativo. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Dato", "Información"],
                "rows": [["Oficio", "Tejedor de sombreros"], ["Años de oficio", "22"], ["Material", "Paja de palma"]],
            },
            "steps": [
                "Presenta al artesano con su nombre, oficio y lugar.",
                "Incluye los datos del oficio de forma integrada, no como una lista suelta.",
                "Narra una anécdota que muestre cómo aprendió o cómo trabaja.",
                "Cierra con una cita del artesano y una frase sobre su aporte.",
            ],
            "entrega": [
                "Entrega el perfil y subraya la anécdota y la cita.",
            ],
        },
        "teacher": {
            "proposito": "Escribe un perfil narrativo que combina datos, anécdota y voz del personaje.",
            "evidencia": "Perfil con presentación, datos integrados, anécdota y cita.",
            "secuencia": [
                ("Modelado breve (10 min).", "Lee un perfil breve y pide distinguir datos, anécdota y cita. Pregunta qué hace que el personaje se sienta real."),
                ("Práctica en parejas (20 min).", "Cada pareja completa la ficha, elige una anécdota y redacta la cita. Luego integran todo en el perfil."),
                ("Cierre (15 min).", "Pide leer el perfil y comentar qué dato o anécdota se recuerda más. Ajustan el cierre para destacar el aporte."),
            ],
            "respuestas": [
                "Presentación posible: 'Don Eloy teje sombreros de paja de palma en Ayabaca desde hace 22 años.'",
                "Anécdota posible: aprendió mirando a su abuelo y su primer sombrero quedó torcido.",
                "Cita posible: 'Cada sombrero lleva el tiempo que le dedico y el nombre de quien lo usará.'",
            ],
            "criterios": [
                ["Integra los datos", "No incluye datos.", "Los datos aparecen como lista.", "Integra los datos en la narración.", "Los datos ayudan a caracterizar al personaje."],
                ["Narra una anécdota", "No hay anécdota.", "La anécdota no se relaciona con el oficio.", "Incluye una anécdota pertinente.", "La anécdota muestra un rasgo del personaje."],
                ["Incluye la voz", "No hay cita.", "La cita suena artificial.", "Incluye una cita coherente.", "La cita refuerza el sentido del perfil."],
            ],
        },
    },
    {
        "id": "com-escritura-3-04",
        "grade": "3",
        "tarea": "Redacta una propuesta para organizar un intercambio de libros en el aula.",
        "evidencia": "Propuesta con problema, objetivos, actividades, recursos y forma de evaluar.",
        "apoyo": "Esquema de propuesta y una tabla para distribuir tareas.",
        "student": {
            "reto": [
                "El aula quiere organizar un intercambio de libros. Escribe una propuesta para la dirección. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Sección", "Contenido"],
                "rows": [["Problema", "Pocos libros circulan"], ["Actividad", "Feria de intercambio"], ["Fecha", "Último viernes del mes"]],
            },
            "steps": [
                "Describe el problema con una frase precisa.",
                "Formula dos objetivos que se puedan comprobar.",
                "Detalla las actividades y quiénes se encargan.",
                "Indica los recursos necesarios y cómo se evaluará el resultado.",
            ],
            "entrega": [
                "Entrega la propuesta con las cinco secciones y un cronograma breve.",
            ],
        },
        "teacher": {
            "proposito": "Escribe una propuesta ordenada que responde a un problema con objetivos, actividades, recursos y evaluación.",
            "evidencia": "Propuesta con las cinco secciones, objetivos verificables y cronograma.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra la diferencia entre un objetivo vago y uno verificable. Escribe un ejemplo en la pizarra."),
                ("Práctica en parejas (20 min).", "Cada pareja redacta problema y objetivos; luego distribuye actividades y recursos."),
                ("Cierre (15 min).", "Pide comprobar si cada objetivo puede evaluarse. Ajustan el indicador de evaluación."),
            ],
            "respuestas": [
                "Problema posible: 'Los libros del aula circulan poco porque no hay un espacio para intercambiarlos.'",
                "Objetivo verificable: 'Al menos 20 estudiantes intercambiarán un libro en la feria del último viernes.'",
                "Evaluación posible: registrar cuántos libros se intercambiaron y cuántos estudiantes participaron.",
            ],
            "criterios": [
                ["Describe el problema", "No hay problema.", "El problema es general.", "El problema es preciso.", "El problema se conecta con la actividad."],
                ["Formula objetivos", "No hay objetivos.", "Los objetivos no se pueden comprobar.", "Formula objetivos verificables.", "Los objetivos orientan las actividades."],
                ["Organiza recursos y evaluación", "No menciona recursos.", "Menciona recursos sin evaluación.", "Detalla recursos y evaluación.", "La evaluación permite mejorar la propuesta."],
            ],
        },
    },
    {
        "id": "com-escritura-3-05",
        "grade": "3",
        "tarea": "Adapta una nota informativa sobre la feria del libro a un afiche breve para el mural.",
        "evidencia": "Afiche con datos esenciales, texto reducido, jerarquía visual y llamada a la acción.",
        "apoyo": "Nota original y una plantilla de afiche con espacios para titulares y datos.",
        "student": {
            "reto": [
                "Una nota informativa sobre la feria del libro debe convertirse en un afiche para el mural. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Dato de la nota", "Versión para el afiche"],
                "rows": [["La feria se realizará el viernes 12 de setiembre en el patio central desde las 9 a. m.", "Feria del libro: viernes 12, 9 a. m., patio central"]],
            },
            "steps": [
                "Identifica qué, cuándo y dónde en la nota original.",
                "Reduce las oraciones a frases breves sin perder los datos esenciales.",
                "Ordena la información según su importancia y decide qué va primero.",
                "Agrega un lema o llamada a la acción y revisa que se lea de un vistazo.",
            ],
            "entrega": [
                "Entrega el afiche y una lista de los datos que decidiste conservar y eliminar.",
            ],
        },
        "teacher": {
            "proposito": "Adapta un texto informativo a un afiche, selecciona datos esenciales y organiza la información para una lectura rápida.",
            "evidencia": "Afiche con qué, cuándo y dónde; texto reducido y llamada a la acción.",
            "secuencia": [
                ("Modelado breve (10 min).", "Compara la nota y un afiche modelo. Pregunta qué información se conservó y por qué."),
                ("Práctica en parejas (20 min).", "Cada pareja selecciona los datos, reduce el texto y ordena el afiche. Luego lo prueba con otra pareja."),
                ("Cierre (15 min).", "Pide leer el afiche en cinco segundos y decir qué entendieron. Ajustan tamaño o palabras."),
            ],
            "respuestas": [
                "Datos esenciales: feria del libro, viernes 12 de setiembre, 9 a. m., patio central.",
                "Versión breve posible: 'Feria del libro. Viernes 12, 9 a. m. Patio central. Trae tu libro favorito.'",
                "Se pueden eliminar detalles secundarios como la historia de la feria o los nombres de los organizadores.",
            ],
            "criterios": [
                ["Selecciona datos", "Conserva todo el texto.", "Omite un dato esencial.", "Conserva qué, cuándo y dónde.", "Jerarquiza los datos según el lector."],
                ["Reduce el texto", "Copia párrafos completos.", "Recorta sin claridad.", "Usa frases breves y claras.", "Cada palabra aporta información."],
                ["Organiza el afiche", "No hay jerarquía visual.", "Todo tiene el mismo tamaño.", "Distingue título, datos y cierre.", "La jerarquía guía la lectura en segundos."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # com-escritura · 4.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "com-escritura-4-01",
        "grade": "4",
        "tarea": "Escribe el editorial de una revista escolar ficticia sobre la participación estudiantil.",
        "evidencia": "Editorial con tema, tesis, dos argumentos y una llamada a la acción.",
        "apoyo": "Esquema de editorial y una lista de verbos para invitar a participar.",
        "student": {
            "reto": [
                "La revista escolar ficticia dedicará su editorial a la participación estudiantil. Los datos son simulados.",
            ],
            "table": None,
            "steps": [
                "Presenta el tema con una situación concreta de la escuela.",
                "Formula una tesis sobre por qué la participación estudiantil importa.",
                "Desarrolla dos argumentos y relaciónalos con la vida escolar.",
                "Cierra con una llamada a la acción dirigida a los lectores.",
            ],
            "entrega": [
                "Entrega el editorial y marca la tesis y la llamada a la acción.",
            ],
        },
        "teacher": {
            "proposito": "Escribe un editorial que presenta un tema, sostiene una tesis y convoca a la acción.",
            "evidencia": "Editorial con tema, tesis, dos argumentos y llamada a la acción.",
            "secuencia": [
                ("Modelado breve (10 min).", "Lee un editorial breve y pide identificar la tesis. Pregunta a quién se dirige y qué busca lograr."),
                ("Práctica en parejas (20 min).", "Cada pareja formula la tesis y dos argumentos; luego escribe la llamada a la acción."),
                ("Cierre (15 min).", "Pide comprobar si la llamada se desprende de los argumentos. Ajustan el cierre."),
            ],
            "respuestas": [
                "Tema posible: la escasa participación de los estudiantes en las decisiones del aula.",
                "Tesis posible: 'Participar no es solo opinar; es asumir responsabilidades sobre lo que decidimos.'",
                "Llamada posible: 'Propón una idea concreta en la próxima asamblea y ayuda a llevarla a cabo.'",
            ],
            "criterios": [
                ["Presenta el tema", "No se identifica el tema.", "El tema aparece sin contexto.", "Presenta el tema con una situación.", "El contexto conecta con la experiencia del lector."],
                ["Sostiene la tesis", "No hay tesis.", "La tesis no se desarrolla.", "Desarrolla dos argumentos.", "Los argumentos responden a posibles dudas."],
                ["Convoca a la acción", "No hay llamada.", "La llamada es vaga.", "Propone una acción concreta.", "La acción es viable y se conecta con la tesis."],
            ],
        },
    },
    {
        "id": "com-escritura-4-02",
        "grade": "4",
        "tarea": "Escribe una crónica de una jornada de limpieza simulada con dos puntos de vista.",
        "evidencia": "Crónica con hechos ordenados, dos testimonios y un cierre que contrasta las voces.",
        "apoyo": "Línea de tiempo y una tabla para registrar dos voces.",
        "student": {
            "reto": [
                "Cubre una jornada de limpieza simulada desde dos voces: una estudiante y una docente. Los datos son inventados.",
            ],
            "table": {
                "headers": ["Voz", "Preocupación"],
                "rows": [["Estudiante", "Falta de guantes"], ["Docente", "Poca separación de residuos"]],
            },
            "steps": [
                "Ordena los hechos principales de la jornada en una línea de tiempo.",
                "Escribe una entrada que sitúe el lugar, el propósito y el ambiente.",
                "Incluye dos testimonios que muestren preocupaciones distintas.",
                "Cierra contrastando las voces y mostrando qué aprendizaje deja la jornada.",
            ],
            "entrega": [
                "Entrega la crónica con los dos testimonios marcados.",
            ],
        },
        "teacher": {
            "proposito": "Escribe una crónica que combina el relato cronológico con dos perspectivas sobre un mismo hecho.",
            "evidencia": "Crónica con línea de tiempo, dos testimonios y cierre que contrasta voces.",
            "secuencia": [
                ("Modelado breve (10 min).", "Lee dos testimonios sobre un mismo hecho y pregunta en qué coinciden y en qué difieren."),
                ("Práctica en parejas (20 min).", "Cada pareja ordena los hechos y redacta los dos testimonios. Luego escriben una entrada común."),
                ("Cierre (15 min).", "Pide leer el cierre y comprobar si integra las dos voces. Ajustan para evitar tomar partido."),
            ],
            "respuestas": [
                "Entrada posible: 'La jornada de limpieza reunió a dos aulas en el patio, entre bolsas y guantes prestados.'",
                "Testimonio de estudiante: 'Faltaban guantes y tuvimos que turnarnos.'",
                "Testimonio de docente: 'La mayoría separó el papel, pero el plástico quedó mezclado.'",
            ],
            "criterios": [
                ["Ordena la crónica", "No hay secuencia.", "Los hechos se mezclan.", "Sigue un orden cronológico.", "El orden muestra la evolución de la jornada."],
                ["Incluye dos voces", "Solo hay una voz.", "Las voces repiten lo mismo.", "Incluye dos testimonios distintos.", "Las voces se complementan y contrastan."],
                ["Cierra con sentido", "No hay cierre.", "El cierre ignora las voces.", "El cierre retoma las dos voces.", "El cierre propone una reflexión sin imponerla."],
            ],
        },
    },
    {
        "id": "com-escritura-4-03",
        "grade": "4",
        "tarea": "Escribe una columna argumentativa sobre el uso del celular en el aula, con una objeción y su respuesta.",
        "evidencia": "Columna con tesis, dos argumentos, objeción atendida y conclusión.",
        "apoyo": "Tabla de posturas y un esquema de concesión y respuesta.",
        "student": {
            "reto": [
                "Escribe una columna sobre el uso de celulares en el aula, con una objeción y su respuesta. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Postura", "Argumento"],
                "rows": [["Uso pedagógico", "Acceso rápido a información"], ["Objeción", "Puede distraer"]],
            },
            "steps": [
                "Formula una tesis que distinga entre uso pedagógico y uso recreativo.",
                "Presenta dos argumentos que sostengan la tesis.",
                "Reconoce la objeción más fuerte y respóndela sin evadirla.",
                "Cierra con una condición o propuesta para regular el uso.",
            ],
            "entrega": [
                "Entrega la columna y subraya la objeción y la respuesta.",
            ],
        },
        "teacher": {
            "proposito": "Escribe una columna argumentativa que reconoce una objeción y la responde para fortalecer la tesis.",
            "evidencia": "Columna con tesis, dos argumentos, objeción y respuesta, y cierre con propuesta.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra cómo una concesión ('es cierto que...') puede fortalecer un argumento. Escribe un ejemplo."),
                ("Práctica en parejas (20 min).", "Cada pareja formula la objeción más fuerte y ensaya una respuesta. Luego redactan la columna."),
                ("Cierre (15 min).", "Pide comprobar si la respuesta atiende la objeción o la cambia de tema. Mejoran la conclusión."),
            ],
            "respuestas": [
                "Tesis posible: 'El celular puede ser una herramienta pedagógica si se usa con reglas claras y un propósito.'",
                "Objeción posible: 'El celular distrae'; respuesta: 'La distracción aumenta cuando no hay tarea definida ni límites.'",
                "Cierre posible: 'Permitir el celular solo para actividades guiadas y con tiempos acordados.'",
            ],
            "criterios": [
                ["Formula la tesis", "No hay postura.", "La tesis es ambigua.", "La tesis distingue usos y condiciones.", "La tesis anticipa el desarrollo."],
                ["Argumenta", "No hay argumentos.", "Los argumentos no se relacionan con la tesis.", "Presenta dos argumentos coherentes.", "Los argumentos anticipan objeciones."],
                ["Responde la objeción", "No reconoce objeciones.", "Menciona la objeción sin responder.", "Atiende la objeción con una respuesta.", "La respuesta convierte la objeción en una condición."],
            ],
        },
    },
    {
        "id": "com-escritura-4-04",
        "grade": "4",
        "tarea": "Redacta un informe técnico breve con una propuesta para mejorar la iluminación del aula.",
        "evidencia": "Informe con problema, datos, propuesta, presupuesto y viabilidad.",
        "apoyo": "Tabla de datos de luminarias y un esquema de informe técnico.",
        "student": {
            "reto": [
                "El aula necesita mejorar la iluminación. Escribe un informe técnico breve con una propuesta. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Aspecto", "Dato"],
                "rows": [["Luminarias actuales", "4"], ["Luminarias recomendadas", "6"], ["Costo estimado", "S/ 240"]],
            },
            "steps": [
                "Describe el problema con una observación concreta.",
                "Presenta los datos de la tabla e interpreta qué significan.",
                "Formula una propuesta con la cantidad de luminarias y su ubicación.",
                "Explica el presupuesto y evalúa si la propuesta es viable.",
            ],
            "entrega": [
                "Entrega el informe con las cinco secciones y el presupuesto total.",
            ],
        },
        "teacher": {
            "proposito": "Escribe un informe técnico que describe un problema, interpreta datos y propone una solución viable.",
            "evidencia": "Informe con problema, datos, propuesta, presupuesto y viabilidad.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra cómo pasar de un dato a una decisión: si hay 4 luminarias y se recomiendan 6, faltan 2."),
                ("Práctica en parejas (20 min).", "Cada pareja redacta el problema y la propuesta; luego calcula el presupuesto y la viabilidad."),
                ("Cierre (15 min).", "Pide comprobar si la propuesta responde al problema y si el presupuesto es coherente."),
            ],
            "respuestas": [
                "Problema posible: 'El aula tiene cuatro luminarias y algunas zonas quedan en sombra.'",
                "Propuesta posible: instalar dos luminarias adicionales sobre las carpetas del fondo.",
                "Presupuesto: S/ 240; viabilidad: se puede financiar con una actividad escolar o solicitar apoyo.",
            ],
            "criterios": [
                ["Describe el problema", "No hay problema.", "El problema es general.", "El problema se apoya en una observación.", "El problema se cuantifica con datos."],
                ["Interpreta los datos", "Copia la tabla.", "No relaciona los datos.", "Interpreta la diferencia entre luminarias.", "Usa los datos para justificar la propuesta."],
                ["Propone y evalúa", "No hay propuesta.", "La propuesta no tiene presupuesto.", "Propone, presupuesta y evalúa viabilidad.", "Anticipa dificultades y alternativas."],
            ],
        },
    },
    {
        "id": "com-escritura-4-05",
        "grade": "4",
        "tarea": "Diseña una campaña escrita sobre el ahorro de agua para dos audiencias con registros distintos.",
        "evidencia": "Dos versiones del mensaje con registro adecuado y un mismo propósito.",
        "apoyo": "Tabla de audiencias y una lista de rasgos del registro formal y cercano.",
        "student": {
            "reto": [
                "Diseña una campaña escrita sobre el ahorro de agua para dos audiencias: familias y estudiantes. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Audiencia", "Registro", "Mensaje"],
                "rows": [["Familias", "Formal y respetuoso", "Revisar fugas"], ["Estudiantes", "Cercano y directo", "Cerrar el caño"]],
            },
            "steps": [
                "Define el mensaje central que ambas versiones deben compartir.",
                "Escribe la versión para familias con un registro formal y razones claras.",
                "Escribe la versión para estudiantes con un registro cercano y ejemplos cotidianos.",
                "Compara ambas versiones y revisa que el propósito sea el mismo.",
            ],
            "entrega": [
                "Entrega las dos versiones y una frase que explique qué cambió y qué se mantuvo.",
            ],
        },
        "teacher": {
            "proposito": "Adapta un mismo mensaje a dos audiencias, ajustando registro y ejemplos sin perder el propósito.",
            "evidencia": "Dos versiones con registro adecuado y mensaje común.",
            "secuencia": [
                ("Modelado breve (10 min).", "Compara dos formas de pedir lo mismo y pregunta cuál usarían con una familia y cuál con un compañero."),
                ("Práctica en parejas (20 min).", "Cada pareja escribe las dos versiones y las intercambia para comprobar el registro."),
                ("Cierre (15 min).", "Pide identificar qué se mantuvo y qué cambió. Ajustan ejemplos para que sean cercanos a cada audiencia."),
            ],
            "respuestas": [
                "Mensaje común: reducir el consumo de agua con acciones concretas.",
                "Versión para familias: 'Estimadas familias: revisar las fugas en casa ayuda a cuidar el agua de todos.'",
                "Versión para estudiantes: 'Cierra el caño mientras te enjabonas. Un gesto pequeño, un cambio grande.'",
            ],
            "criterios": [
                ["Mantiene el mensaje", "Las versiones hablan de temas distintos.", "El mensaje se pierde en una versión.", "Ambas versiones comparten el propósito.", "El mensaje se refuerza con ejemplos pertinentes."],
                ["Ajusta el registro", "Usa el mismo registro para ambas.", "Mezcla registros sin control.", "Distingue formal y cercano.", "El registro se sostiene en todo el texto."],
                ["Compara y explica", "No explica los cambios.", "Explica solo un cambio.", "Explica qué cambió y qué se mantuvo.", "Justifica los cambios por la audiencia."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # com-escritura · 5.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "com-escritura-5-01",
        "grade": "5",
        "tarea": "Escribe un ensayo breve sobre el valor de la memoria oral en la comunidad.",
        "evidencia": "Ensayo con tesis, dos argumentos apoyados en fuentes, un contrapunto y conclusión.",
        "apoyo": "Tabla de fuentes y un esquema de ensayo con contrapunto.",
        "student": {
            "reto": [
                "Escribe un ensayo breve sobre el valor de la memoria oral en tu comunidad. Las fuentes son simuladas.",
            ],
            "table": {
                "headers": ["Fuente", "Idea que aporta"],
                "rows": [["Relato de un abuelo (simulado)", "Conserva historias de la comunidad"], ["Testimonio de una docente", "Conecta generaciones"]],
            },
            "steps": [
                "Formula una tesis que explique qué aporta la memoria oral a la comunidad.",
                "Desarrolla dos argumentos y apóyalos en las fuentes de la tabla.",
                "Presenta un contrapunto: qué se pierde o qué limita la memoria oral.",
                "Cierra con una conclusión que integre la tesis y el contrapunto.",
            ],
            "entrega": [
                "Entrega el ensayo y subraya la tesis y el contrapunto.",
            ],
        },
        "teacher": {
            "proposito": "Escribe un ensayo que sostiene una tesis con fuentes y reconoce un contrapunto.",
            "evidencia": "Ensayo con tesis, dos argumentos con fuentes, contrapunto y conclusión.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra cómo una cita o testimonio puede apoyar una tesis. Señala la diferencia entre citar y copiar."),
                ("Práctica en parejas (20 min).", "Cada pareja formula la tesis y busca dos ideas en las fuentes. Luego escribe el contrapunto."),
                ("Cierre (15 min).", "Pide comprobar si la conclusión integra el contrapunto. Ajustan para evitar una conclusión contradictoria."),
            ],
            "respuestas": [
                "Tesis posible: 'La memoria oral mantiene viva la historia de la comunidad y fortalece la identidad de las nuevas generaciones.'",
                "Argumento con fuente: el relato del abuelo conserva historias que no aparecen en los libros.",
                "Contrapunto posible: la memoria oral puede cambiar con cada relato y perder precisión.",
            ],
            "criterios": [
                ["Formula la tesis", "No hay tesis.", "La tesis es descriptiva.", "La tesis es discutible y se sostiene.", "La tesis orienta todo el ensayo."],
                ["Usa fuentes", "No usa fuentes.", "Menciona fuentes sin relacionarlas.", "Apoya dos argumentos en fuentes.", "Interpreta las fuentes sin copiarlas."],
                ["Integra el contrapunto", "No hay contrapunto.", "El contrapunto contradice la tesis.", "Reconoce un límite y lo integra.", "El contrapunto enriquece la postura final."],
            ],
        },
    },
    {
        "id": "com-escritura-5-02",
        "grade": "5",
        "tarea": "Elabora un informe de propuesta para crear una huerta escolar, con anexo de evidencias.",
        "evidencia": "Informe con resumen, problema, propuesta, anexo de evidencias y viabilidad.",
        "apoyo": "Tabla de evidencias y un esquema de informe con anexo.",
        "student": {
            "reto": [
                "Presenta una propuesta para crear una huerta escolar, con anexo de evidencias simuladas. Los datos son inventados.",
            ],
            "table": {
                "headers": ["Evidencia", "Dato"],
                "rows": [["Espacio disponible", "20 m²"], ["Estudiantes interesados", "24"], ["Costo inicial", "S/ 180"]],
            },
            "steps": [
                "Escribe un resumen de una frase que presente la propuesta.",
                "Describe el problema o la oportunidad que justifica la huerta.",
                "Explica la propuesta y relaciónala con los datos de la tabla.",
                "Agrega un anexo con las evidencias y evalúa la viabilidad.",
            ],
            "entrega": [
                "Entrega el informe con el anexo y una lista de las evidencias usadas.",
            ],
        },
        "teacher": {
            "proposito": "Escribe un informe de propuesta que integra datos y evidencias para sustentar una iniciativa.",
            "evidencia": "Informe con resumen, problema, propuesta, anexo y evaluación de viabilidad.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra cómo un anexo respalda una propuesta sin interrumpir la lectura principal."),
                ("Práctica en parejas (20 min).", "Cada pareja redacta el problema y la propuesta; luego organiza el anexo con los datos."),
                ("Cierre (15 min).", "Pide comprobar si cada dato del anexo se usa en el informe. Eliminan evidencias que no aportan."),
            ],
            "respuestas": [
                "Resumen posible: 'Propuesta para crear una huerta escolar de 20 m² con participación de 24 estudiantes.'",
                "Problema u oportunidad: el espacio está sin uso y puede convertirse en un aula viva.",
                "Viabilidad: el costo inicial es S/ 180 y puede cubrirse con una actividad escolar.",
            ],
            "criterios": [
                ["Resume la propuesta", "No hay resumen.", "El resumen es confuso.", "El resumen presenta la propuesta.", "El resumen anticipa problema y viabilidad."],
                ["Integra evidencias", "No hay anexo.", "El anexo no se relaciona con el texto.", "El anexo respalda la propuesta.", "Las evidencias se interpretan en el informe."],
                ["Evalúa viabilidad", "No evalúa.", "La evaluación es una opinión.", "Evalúa costo y participación.", "Anticipa riesgos y alternativas."],
            ],
        },
    },
    {
        "id": "com-escritura-5-03",
        "grade": "5",
        "tarea": "Redacta el protocolo de una consulta estudiantil sobre el uso del patio.",
        "evidencia": "Protocolo con objetivo, participantes, etapas, reglas y registro de resultados.",
        "apoyo": "Tabla de etapas y un modelo de acta de resultados.",
        "student": {
            "reto": [
                "El aula realizará una consulta estudiantil sobre el uso del patio. Escribe el protocolo. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Etapa", "Acción"],
                "rows": [["Convocatoria", "Publicar fecha y tema"], ["Consulta", "Votación secreta"], ["Resultados", "Conteo público"]],
            },
            "steps": [
                "Define el objetivo de la consulta en una frase clara.",
                "Indica quiénes participan y cómo se convoca.",
                "Ordena las etapas y establece reglas para que la votación sea justa.",
                "Explica cómo se registrarán y comunicarán los resultados.",
            ],
            "entrega": [
                "Entrega el protocolo y un modelo de acta para registrar los resultados.",
            ],
        },
        "teacher": {
            "proposito": "Escribe un protocolo claro que organiza una consulta estudiantil con reglas y registro de resultados.",
            "evidencia": "Protocolo con objetivo, participantes, etapas, reglas y acta.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra la diferencia entre una consulta y una votación sin reglas. Pregunta qué hace que un resultado sea confiable."),
                ("Práctica en parejas (20 min).", "Cada pareja redacta las etapas y las reglas; luego diseña el acta de resultados."),
                ("Cierre (15 min).", "Pide revisar si el protocolo evitaría reclamos. Ajustan las reglas de conteo."),
            ],
            "respuestas": [
                "Objetivo posible: 'Conocer la preferencia de los estudiantes sobre el uso del patio en el recreo.'",
                "Reglas posibles: voto secreto, una papeleta por estudiante y conteo público.",
                "Acta posible: fecha, número de votantes, resultados por opción y responsables del conteo.",
            ],
            "criterios": [
                ["Define el objetivo", "No hay objetivo.", "El objetivo es vago.", "El objetivo es claro y acotado.", "El objetivo orienta las etapas."],
                ["Organiza las etapas", "No hay orden.", "Faltan etapas.", "Ordena convocatoria, consulta y resultados.", "Las etapas prevén tiempos y responsables."],
                ["Establece reglas y registro", "No hay reglas.", "Las reglas son ambiguas.", "Define reglas y un acta.", "Las reglas garantizan transparencia y trazabilidad."],
            ],
        },
    },
    {
        "id": "com-escritura-5-04",
        "grade": "5",
        "tarea": "Escribe un artículo que responde a la afirmación sesgada de que los jóvenes no leen.",
        "evidencia": "Artículo que identifica el sesgo, aporta evidencias, refuta y propone una conclusión matizada.",
        "apoyo": "Tabla de afirmaciones y evidencias, y un esquema de refutación.",
        "student": {
            "reto": [
                "Un artículo ficticio afirma que 'los jóvenes no leen'. Escribe un artículo que responda con evidencias. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Afirmación", "Evidencia"],
                "rows": [["Los jóvenes no leen", "16 de 30 leen fuera del aula"], ["Solo usan redes", "11 de 30 visitan la biblioteca"]],
            },
            "steps": [
                "Identifica la afirmación y explica por qué es sesgada.",
                "Presenta las evidencias de la tabla y interpreta qué muestran.",
                "Refuta la generalización con argumentos y ejemplos.",
                "Cierra con una conclusión matizada que reconozca lo que falta mejorar.",
            ],
            "entrega": [
                "Entrega el artículo y subraya la afirmación que refutas y la evidencia principal.",
            ],
        },
        "teacher": {
            "proposito": "Escribe un artículo que detecta una generalización sesgada y la responde con evidencias.",
            "evidencia": "Artículo con identificación del sesgo, evidencias, refutación y conclusión matizada.",
            "secuencia": [
                ("Modelado breve (10 min).", "Analiza una generalización y pregunta qué casos deja fuera. Distingue refutar de negar."),
                ("Práctica en parejas (20 min).", "Cada pareja interpreta los datos y escribe una refutación. Luego redactan una conclusión matizada."),
                ("Cierre (15 min).", "Pide comprobar si la conclusión reconoce límites. Ajustan para no caer en otra generalización."),
            ],
            "respuestas": [
                "Sesgo: la afirmación generaliza a partir de una idea previa y no considera los hábitos reales.",
                "Evidencia: 16 de 30 estudiantes leen fuera del aula y 11 visitan la biblioteca.",
                "Conclusión matizada: 'No todos los jóvenes leen de la misma forma ni en los mismos soportes; hay prácticas que conviene fortalecer.'",
            ],
            "criterios": [
                ["Identifica el sesgo", "No identifica la afirmación.", "La identifica sin explicar.", "Explica por qué es sesgada.", "Distingue el dato de la generalización."],
                ["Usa evidencias", "No usa datos.", "Usa datos sin interpretar.", "Interpreta las evidencias de la tabla.", "Contrasta evidencias para refutar."],
                ["Concluye con matices", "Concluye con otra generalización.", "La conclusión es débil.", "Reconoce límites y mejoras.", "Integra refutación y propuesta."],
            ],
        },
    },
    {
        "id": "com-escritura-5-05",
        "grade": "5",
        "tarea": "Prepara un dossier de textos para solicitar la mejora del patio escolar.",
        "evidencia": "Dossier con carta de presentación, informe del problema, evidencias, propuesta y anexos.",
        "apoyo": "Índice de documentos y una lista de evidencias posibles.",
        "student": {
            "reto": [
                "Prepara un dossier de textos para solicitar la mejora del patio escolar. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Documento", "Función"],
                "rows": [["Carta de presentación", "Explicar el pedido"], ["Informe breve", "Describir el problema"], ["Anexo", "Fotos y datos simulados"]],
            },
            "steps": [
                "Escribe una carta de presentación que explique el propósito del dossier.",
                "Redacta un informe breve con el problema y los datos disponibles.",
                "Selecciona las evidencias y ordénalas en un anexo.",
                "Formula una propuesta concreta y revisa la coherencia entre documentos.",
            ],
            "entrega": [
                "Entrega el dossier con un índice y la propuesta destacada.",
            ],
        },
        "teacher": {
            "proposito": "Organiza un dossier coherente que reúne carta, informe, evidencias y propuesta para sustentar una solicitud.",
            "evidencia": "Dossier con índice, carta, informe, anexo de evidencias y propuesta.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra un dossier y pide identificar la función de cada documento. Pregunta qué pasaría si faltara uno."),
                ("Práctica en parejas (20 min).", "Cada pareja redacta la carta y el informe; luego selecciona evidencias y formula la propuesta."),
                ("Cierre (15 min).", "Pide revisar la coherencia: ¿el anexo respalda el informe? Ajustan el índice y las referencias."),
            ],
            "respuestas": [
                "Carta posible: presenta el propósito de solicitar la mejora del patio y menciona los documentos adjuntos.",
                "Informe posible: describe el estado del patio, los riesgos y los datos recogidos.",
                "Propuesta posible: priorizar la reparación de una zona y organizar el uso por turnos.",
            ],
            "criterios": [
                ["Organiza el dossier", "No hay índice ni orden.", "Faltan documentos.", "Incluye los documentos y un índice.", "Cada documento cumple una función clara."],
                ["Relaciona evidencias", "No hay anexo.", "El anexo no respalda el informe.", "Las evidencias respaldan el problema.", "Las evidencias se citan en el informe."],
                ["Formula la propuesta", "No hay propuesta.", "La propuesta es general.", "Propone una mejora concreta.", "La propuesta es viable y coherente con el dossier."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # com-lectura · 1.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "com-lectura-1-02",
        "grade": "1",
        "tarea": "Infiere dos rasgos de un personaje a partir de sus acciones en un cuento original.",
        "evidencia": "Dos rasgos del personaje y la acción del texto que sustenta cada uno.",
        "apoyo": "Tabla de acciones y una lista de rasgos posibles para elegir.",
        "student": {
            "reto": [
                "Lee este fragmento de un cuento original: 'Cada tarde, Marina revisaba las grietas del muro del patio. Un día encontró una llave pequeña y, sin decírselo a nadie, probó abrir todas las puertas de la escuela. Ninguna funcionó, pero siguió buscando.'",
                "El cuento y los datos son simulados.",
            ],
            "table": {
                "headers": ["Acción de Marina", "Qué sugiere"],
                "rows": [["Revisa las grietas del muro", "Busca algo con atención"], ["Prueba abrir todas las puertas", "Insiste aunque no logra el objetivo"]],
            },
            "steps": [
                "Lee el fragmento y subraya las acciones de Marina.",
                "Elige dos rasgos del personaje que se puedan defender con esas acciones.",
                "Señala la acción que mejor demuestra cada rasgo.",
                "Escribe una frase que explique por qué la acción sustenta el rasgo.",
            ],
            "entrega": [
                "Entrega los dos rasgos con la acción que los sustenta y una breve explicación.",
            ],
        },
        "teacher": {
            "proposito": "Infiere rasgos de un personaje a partir de sus acciones y sustenta la inferencia con evidencia textual.",
            "evidencia": "Dos rasgos pertinentes y la cita de la acción que los demuestra.",
            "secuencia": [
                ("Modelado breve (10 min).", "Lee la primera acción y piensa en voz alta qué rasgo sugiere. Muestra la diferencia entre opinar y citar una acción."),
                ("Práctica en parejas (20 min).", "Cada pareja elige dos rasgos, busca la acción correspondiente y redacta la explicación."),
                ("Cierre (15 min).", "Pide comparar inferencias y preguntar qué acción las sostiene. Ajustan las que no tienen evidencia."),
            ],
            "respuestas": [
                "Marina es curiosa: revisa las grietas del muro y busca una llave.",
                "Marina es perseverante: prueba todas las puertas y sigue buscando aunque ninguna funciona.",
                "No basta con decir 'es buena' o 'es valiente'; hay que citar una acción del texto.",
            ],
            "criterios": [
                ["Infiere rasgos", "No propone rasgos.", "Los rasgos no se relacionan con el texto.", "Propone dos rasgos coherentes.", "Los rasgos se distinguen por matices."],
                ["Sustenta con acciones", "No cita acciones.", "Cita acciones que no corresponden.", "Relaciona cada rasgo con una acción.", "Explica cómo la acción demuestra el rasgo."],
                ["Redacta la explicación", "No explica.", "Repite el rasgo sin justificar.", "Explica con una frase clara.", "Distingue evidencia de interpretación."],
            ],
        },
    },
    {
        "id": "com-lectura-1-03",
        "grade": "1",
        "tarea": "Localiza información en un horario de biblioteca y responde preguntas de ubicación temporal.",
        "evidencia": "Tres respuestas correctas y la referencia al dato del horario que las sustenta.",
        "apoyo": "Horario en tabla y una lista de preguntas guía.",
        "student": {
            "reto": [
                "La biblioteca del aula publicó este horario simulado: lunes y miércoles de 9 a 11 a. m.; martes y jueves de 2 a 4 p. m.; viernes cerrado.",
            ],
            "table": {
                "headers": ["Día", "Horario"],
                "rows": [["Lunes", "9 a 11 a. m."], ["Martes", "2 a 4 p. m."], ["Miércoles", "9 a 11 a. m."], ["Jueves", "2 a 4 p. m."], ["Viernes", "Cerrado"]],
            },
            "steps": [
                "Lee el horario y ubica los días y las horas de atención.",
                "Responde a qué hora abre la biblioteca el martes.",
                "Indica qué día permanece cerrada.",
                "Explica cuándo puede ir una persona que solo tiene tiempo por la mañana.",
            ],
            "entrega": [
                "Entrega las tres respuestas y señala en la tabla dónde encontraste cada dato.",
            ],
        },
        "teacher": {
            "proposito": "Localiza información explícita en un horario y la usa para responder preguntas de ubicación temporal.",
            "evidencia": "Respuestas: martes de 2 a 4 p. m.; viernes cerrado; mañana lunes o miércoles.",
            "secuencia": [
                ("Modelado breve (10 min).", "Pregunta al grupo en qué columna buscar y cómo descartar días que no corresponden."),
                ("Práctica en parejas (20 min).", "Una persona lee la pregunta y la otra localiza el dato. Luego intercambian roles."),
                ("Cierre (15 min).", "Pide explicar cómo encontraron la respuesta y qué palabra del horario fue clave."),
            ],
            "respuestas": [
                "El martes abre de 2 a 4 p. m.",
                "El viernes está cerrado.",
                "Por la mañana puede ir lunes o miércoles, de 9 a 11 a. m.",
            ],
            "criterios": [
                ["Localiza el dato", "Responde sin mirar el horario.", "Confunde días u horas.", "Encuentra el dato correcto.", "Señala la celda exacta que lo sustenta."],
                ["Responde con precisión", "La respuesta es ambigua.", "Falta una parte de la respuesta.", "Responde de forma completa.", "Usa el dato sin agregar información inventada."],
                ["Explica el procedimiento", "No explica.", "Explica de forma vaga.", "Indica cómo encontró el dato.", "Distingue información explícita de suposiciones."],
            ],
        },
    },
    {
        "id": "com-lectura-1-04",
        "grade": "1",
        "tarea": "Deduce el significado de una palabra por el contexto y comprueba la sustitución.",
        "evidencia": "Significado probable de 'faena', pistas del contexto y comprobación por sustitución.",
        "apoyo": "Oración con la palabra desconocida y una tabla de pistas.",
        "student": {
            "reto": [
                "Lee esta oración: 'En la faena del domingo, las familias limpiaron el canal antes de que llegara el agua.'",
                "La oración y el uso de la palabra son simulados.",
            ],
            "table": {
                "headers": ["Palabra", "Pistas del contexto", "Significado probable"],
                "rows": [["faena", "domingo, familias, limpiaron juntas", "trabajo colectivo"]],
            },
            "steps": [
                "Lee la oración completa y encierra las palabras que dan pistas sobre 'faena'.",
                "Escribe qué tipo de actividad realizan las familias y en qué momento.",
                "Propón un significado posible para 'faena'.",
                "Reemplaza la palabra por tu propuesta y comprueba si la oración mantiene sentido.",
            ],
            "entrega": [
                "Entrega el significado, las pistas y la oración con la palabra reemplazada.",
            ],
        },
        "teacher": {
            "proposito": "Deduce el significado de una palabra desconocida a partir de las pistas del contexto y verifica la deducción.",
            "evidencia": "Significado 'trabajo colectivo', dos pistas y sustitución coherente.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra cómo las palabras vecinas limitan el significado. Prueba una sustitución incorrecta para ver qué falla."),
                ("Práctica en parejas (20 min).", "Cada pareja subraya pistas, propone un significado y prueba la sustitución."),
                ("Cierre (15 min).", "Pide comparar propuestas y explicar cuál conserva mejor el sentido de la oración."),
            ],
            "respuestas": [
                "Pistas: 'domingo', 'familias' y 'limpiaron' indican una actividad comunitaria.",
                "Significado probable: trabajo colectivo o tarea compartida de la comunidad.",
                "Sustitución: 'En el trabajo colectivo del domingo, las familias limpiaron el canal...' mantiene el sentido.",
            ],
            "criterios": [
                ["Usa el contexto", "Ignora la oración.", "Usa una sola palabra como pista.", "Identifica varias pistas pertinentes.", "Explica cómo las pistas limitan el significado."],
                ["Propone el significado", "Propone un significado sin relación.", "El significado es demasiado general.", "Propone un significado coherente.", "Ajusta el significado al uso en la oración."],
                ["Comprueba la sustitución", "No comprueba.", "La sustitución cambia el sentido.", "Comprueba y mantiene el sentido.", "Justifica por qué la sustitución funciona."],
            ],
        },
    },
    {
        "id": "com-lectura-1-05",
        "grade": "1",
        "tarea": "Identifica el tema de una nota escolar y selecciona las evidencias que lo sustentan.",
        "evidencia": "Tema formulado en una frase y dos evidencias textuales.",
        "apoyo": "Nota breve y una tabla para separar tema, evidencia y opinión.",
        "student": {
            "reto": [
                "Lee esta nota escolar simulada: 'El aula de 1.º organizó una campaña de reciclaje. Durante dos semanas, los estudiantes separaron botellas y papeles. Al final, reunieron ocho bolsas de plástico para reutilizar.'",
            ],
            "table": None,
            "steps": [
                "Lee la nota y subraya de qué se habla principalmente.",
                "Escribe el tema en una sola frase.",
                "Selecciona dos datos del texto que sustenten ese tema.",
                "Distingue un dato del texto de una opinión personal.",
            ],
            "entrega": [
                "Entrega el tema, las dos evidencias y un ejemplo de opinión que no aparece en la nota.",
            ],
        },
        "teacher": {
            "proposito": "Identifica el tema de un texto breve y lo sustenta con evidencias, distinguiendo datos de opiniones.",
            "evidencia": "Tema sobre la campaña de reciclaje y dos evidencias textuales.",
            "secuencia": [
                ("Modelado breve (10 min).", "Pregunta de qué se habla y qué palabras lo confirman. Muestra la diferencia entre tema y título."),
                ("Práctica en parejas (20 min).", "Cada pareja formula el tema y elige dos evidencias. Luego escribe una opinión que no esté en el texto."),
                ("Cierre (15 min).", "Pide comparar temas y elegir el más preciso. Ajustan frases demasiado generales."),
            ],
            "respuestas": [
                "Tema: una campaña de reciclaje organizada por el aula de 1.º.",
                "Evidencias: separaron botellas y papeles; reunieron ocho bolsas de plástico para reutilizar.",
                "Una opinión que no aparece: 'La campaña fue muy divertida'.",
            ],
            "criterios": [
                ["Formula el tema", "No identifica el tema.", "El tema es demasiado general.", "Formula el tema en una frase.", "El tema distingue el asunto principal de los detalles."],
                ["Selecciona evidencias", "No cita el texto.", "Cita datos que no sustentan el tema.", "Selecciona dos evidencias pertinentes.", "Relaciona cada evidencia con el tema."],
                ["Distingue opinión", "Confunde dato y opinión.", "Reconoce la opinión sin explicar.", "Distingue un dato de una opinión.", "Justifica por qué la opinión no está en el texto."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # com-lectura · 2.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "com-lectura-2-01",
        "grade": "2",
        "tarea": "Compara dos avisos sobre una misma jornada y distingue datos, tono y propósito.",
        "evidencia": "Cuadro comparativo con datos, tono y propósito de cada aviso, y una decisión justificada.",
        "apoyo": "Los dos avisos y una tabla de comparación con criterios.",
        "student": {
            "reto": [
                "Lee estos dos avisos simulados sobre la misma jornada.",
                "Aviso A: 'La jornada de limpieza será el sábado a las 8 a. m. Traer escoba.'",
                "Aviso B: '¡No faltes! Sábado, 8 a. m., limpieza del patio. Trae escoba y bolsas.'",
            ],
            "table": {
                "headers": ["Aspecto", "Aviso A", "Aviso B"],
                "rows": [["Tono", "Neutro", "Entusiasta"], ["Datos", "Hora y un objeto", "Hora y dos objetos"], ["Propósito", "Informar", "Informar e invitar"]],
            },
            "steps": [
                "Lee los dos avisos y anota los datos que comparten.",
                "Señala qué información agrega el aviso B y qué tono usa cada uno.",
                "Identifica el propósito de cada aviso.",
                "Decide cuál usarías para convocar a más personas y justifica con dos razones.",
            ],
            "entrega": [
                "Entrega el cuadro comparativo y la decisión con dos razones.",
            ],
        },
        "teacher": {
            "proposito": "Compara dos textos con el mismo tema y distingue información, tono y propósito comunicativo.",
            "evidencia": "Comparación correcta de datos, tono y propósito, con una decisión justificada.",
            "secuencia": [
                ("Modelado breve (10 min).", "Compara oralmente los dos avisos y pregunta qué cambia si se agrega una exclamación o un dato."),
                ("Práctica en parejas (20 min).", "Cada pareja completa el cuadro y discute cuál aviso convoca mejor. Anotan dos razones."),
                ("Cierre (15 min).", "Pide defender la elección y escuchar una postura contraria. Ajustan las razones con datos de los avisos."),
            ],
            "respuestas": [
                "Datos comunes: sábado, 8 a. m. y traer escoba.",
                "El aviso B agrega 'bolsas' y usa un tono entusiasta con la exclamación y la invitación.",
                "Ambos informan, pero B busca invitar y motivar la participación.",
                "Para convocar a más personas, B puede ser más eficaz porque incluye más datos y una invitación directa.",
            ],
            "criterios": [
                ["Compara los datos", "No identifica datos comunes.", "Confunde la información de cada aviso.", "Distingue datos comunes y agregados.", "Explica el efecto de agregar información."],
                ["Distingue el tono", "No distingue tono.", "Confunde tono con propósito.", "Identifica el tono de cada aviso.", "Relaciona palabras y signos con el tono."],
                ["Justifica la elección", "Elige sin razones.", "Da una razón general.", "Justifica con dos razones.", "Contrasta propósitos y público."],
            ],
        },
    },
    {
        "id": "com-lectura-2-02",
        "grade": "2",
        "tarea": "Identifica anáforas y catáforas en una crónica breve y explica a qué se refieren.",
        "evidencia": "Cuatro referencias identificadas y la explicación de cómo mantienen la cohesión.",
        "apoyo": "Crónica breve y una tabla para anotar cada palabra y su referente.",
        "student": {
            "reto": [
                "Lee esta crónica simulada: 'Cuando Rosa llegó al aula, ella vio una caja. En su interior había libros nuevos. Esto sorprendió a todos: los estudiantes no esperaban ese regalo.'",
            ],
            "table": {
                "headers": ["Palabra", "Pista para encontrar el referente"],
                "rows": [["ella", "Busca quién llegó al aula"], ["su", "Busca a qué objeto pertenece el interior"], ["Esto", "Busca el hecho que sorprendió"], ["ese regalo", "Busca lo que no esperaban"]],
            },
            "steps": [
                "Lee la crónica y subraya las palabras que remiten a algo ya mencionado.",
                "Escribe a qué se refiere cada palabra subrayada.",
                "Reemplaza cada palabra por su referente y comprueba si el texto mantiene sentido.",
                "Explica cómo esas referencias evitan repetir los mismos nombres.",
            ],
            "entrega": [
                "Entrega la tabla con las cuatro referencias y una frase sobre su función en el texto.",
            ],
        },
        "teacher": {
            "proposito": "Identifica referencias anafóricas y catafóricas y explica su función en la cohesión del texto.",
            "evidencia": "Referentes correctos para 'ella', 'su', 'Esto' y 'ese regalo', y explicación de la cohesión.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra cómo 'ella' remite a Rosa y cómo 'Esto' resume un hecho. Pregunta qué pasaría si se repitieran los nombres."),
                ("Práctica en parejas (20 min).", "Cada pareja completa la tabla y prueba las sustituciones. Luego redacta la explicación."),
                ("Cierre (15 min).", "Pide leer una sustitución y comprobar si suena natural. Corrigen referentes ambiguos."),
            ],
            "respuestas": [
                "'ella' se refiere a Rosa.",
                "'su' se refiere al interior de la caja.",
                "'Esto' se refiere al hecho de que había libros nuevos en la caja.",
                "'ese regalo' se refiere a los libros nuevos.",
            ],
            "criterios": [
                ["Identifica referentes", "No identifica referencias.", "Confunde algunos referentes.", "Identifica las cuatro referencias.", "Distingue anáfora y catáfora."],
                ["Comprueba sustituciones", "No comprueba.", "La sustitución cambia el sentido.", "Sustituye y mantiene la coherencia.", "Explica por qué la sustitución funciona."],
                ["Explica la cohesión", "No explica.", "La explicación es vaga.", "Explica que evitan repeticiones.", "Relaciona las referencias con la claridad del texto."],
            ],
        },
    },
    {
        "id": "com-lectura-2-03",
        "grade": "2",
        "tarea": "Infiere una condición omitida en un reglamento ficticio y propone cómo completarla.",
        "evidencia": "Dos condiciones omitidas identificadas y una propuesta de redacción clara.",
        "apoyo": "Reglamento breve y una tabla de reglas e información faltante.",
        "student": {
            "reto": [
                "Lee este reglamento simulado: 'Para usar la cancha, los estudiantes deben inscribirse con el delegado. Si llueve, la cancha permanece cerrada. El uso es de 30 minutos por grupo.'",
            ],
            "table": {
                "headers": ["Regla", "Información que falta"],
                "rows": [["Inscripción con el delegado", "Plazo y horario"], ["Cierre por lluvia", "Cómo se avisa"], ["Uso de 30 minutos", "Qué pasa si el grupo llega tarde"]],
            },
            "steps": [
                "Lee el reglamento y subraya las reglas explícitas.",
                "Anota dos situaciones que el reglamento no explica.",
                "Infiere qué condición haría falta para resolver cada situación.",
                "Redacta una regla nueva que complete la información omitida.",
            ],
            "entrega": [
                "Entrega las dos condiciones omitidas y la regla nueva redactada con claridad.",
            ],
        },
        "teacher": {
            "proposito": "Infiere información no explícita en un reglamento y propone una redacción que evite ambigüedades.",
            "evidencia": "Dos condiciones omitidas pertinentes y una regla nueva clara.",
            "secuencia": [
                ("Modelado breve (10 min).", "Pregunta qué ocurre si el delegado no está o si el grupo llega tarde. Muestra cómo una regla incompleta genera dudas."),
                ("Práctica en parejas (20 min).", "Cada pareja identifica dos omisiones y redacta una regla nueva. Luego la compara con el reglamento original."),
                ("Cierre (15 min).", "Pide leer las reglas nuevas y comprobar si eliminan la ambigüedad. Ajustan verbos y condiciones."),
            ],
            "respuestas": [
                "Omisión 1: no se indica hasta cuándo ni en qué horario inscribirse.",
                "Omisión 2: no se explica cómo se avisa del cierre por lluvia ni qué pasa con el turno.",
                "Regla posible: 'La inscripción se realiza con el delegado hasta el jueves anterior, durante el recreo.'",
            ],
            "criterios": [
                ["Identifica omisiones", "No identifica ninguna.", "Señala información que sí aparece.", "Identifica dos omisiones pertinentes.", "Explica por qué cada omisión genera ambigüedad."],
                ["Infiere condiciones", "No infiere.", "La inferencia no se relaciona con la regla.", "Propone condiciones coherentes.", "Las condiciones anticipan casos reales."],
                ["Redacta la regla", "La regla es confusa.", "La regla no completa la omisión.", "La regla es clara y pertinente.", "La regla usa un lenguaje preciso y verificable."],
            ],
        },
    },
    {
        "id": "com-lectura-2-04",
        "grade": "2",
        "tarea": "Interpreta una infografía sobre rutas al colegio y recomienda una según tiempo y seguridad.",
        "evidencia": "Datos de las tres rutas interpretados y una recomendación justificada.",
        "apoyo": "Tabla de rutas con tiempo y riesgo, y criterios para decidir.",
        "student": {
            "reto": [
                "Una infografía simulada muestra tres rutas para llegar al colegio.",
                "Ruta A: 15 minutos, sin cruzar avenidas. Ruta B: 10 minutos, cruza una avenida. Ruta C: 20 minutos, camino iluminado y seguro.",
            ],
            "table": {
                "headers": ["Ruta", "Tiempo", "Riesgo"],
                "rows": [["A", "15 min", "Bajo"], ["B", "10 min", "Alto: cruza avenida"], ["C", "20 min", "Bajo: camino iluminado"]],
            },
            "steps": [
                "Lee los datos de las tres rutas y ordénalas por tiempo.",
                "Identifica cuál es la más rápida y cuál es la más segura.",
                "Explica qué ruta elegirías si tienes poco tiempo y qué riesgo asumirías.",
                "Recomienda una ruta para un estudiante que camina solo y justifica.",
            ],
            "entrega": [
                "Entrega el orden por tiempo, la ruta más segura y dos recomendaciones justificadas.",
            ],
        },
        "teacher": {
            "proposito": "Interpreta datos de una infografía y toma una decisión considerando más de un criterio.",
            "evidencia": "Rutas ordenadas por tiempo, ruta más segura identificada y recomendación justificada.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra que la ruta más rápida no siempre es la mejor. Pregunta qué criterio pesa más según la situación."),
                ("Práctica en parejas (20 min).", "Cada pareja ordena las rutas y escribe dos recomendaciones para perfiles distintos."),
                ("Cierre (15 min).", "Pide comparar recomendaciones y explicar qué criterio priorizaron. Ajustan la justificación."),
            ],
            "respuestas": [
                "Orden por tiempo: B (10 min), A (15 min), C (20 min).",
                "La ruta más segura es C, porque el camino está iluminado y tiene bajo riesgo.",
                "Si hay poco tiempo, B es la más rápida, pero implica cruzar una avenida.",
                "Para un estudiante que camina solo, conviene C o A por el bajo riesgo, aunque tome más tiempo.",
            ],
            "criterios": [
                ["Interpreta los datos", "No usa la tabla.", "Confunde tiempo y riesgo.", "Ordena y compara correctamente.", "Relaciona los datos con el contexto."],
                ["Identifica criterios", "Usa un solo criterio.", "Menciona criterios sin aplicarlos.", "Considera tiempo y seguridad.", "Jerarquiza criterios según la situación."],
                ["Recomienda y justifica", "No recomienda.", "La recomendación no se apoya en datos.", "Recomienda con dos razones.", "La recomendación responde a un perfil concreto."],
            ],
        },
    },
    {
        "id": "com-lectura-2-05",
        "grade": "2",
        "tarea": "Detecta las pistas de intención en dos mensajes comunitarios y compara sus efectos.",
        "evidencia": "Intención de cada mensaje, pistas identificadas y comparación del tono.",
        "apoyo": "Dos mensajes breves y una tabla de pistas e intención.",
        "student": {
            "reto": [
                "Lee estos mensajes comunitarios simulados.",
                "Mensaje A: 'Vecinos, este sábado limpiaremos el canal. Traigan guantes. Al final compartiremos un refrigerio.'",
                "Mensaje B: 'Vecinos, el canal está sucio por culpa de algunos. El sábado esperamos que todos cumplan.'",
            ],
            "table": {
                "headers": ["Mensaje", "Pistas", "Intención"],
                "rows": [["A", "Invita, ofrece un refrigerio", "Convocar y motivar"], ["B", "Culpa a 'algunos', usa 'esperamos'", "Reprochar y presionar"]],
            },
            "steps": [
                "Lee los dos mensajes y encierra las palabras que revelan la intención.",
                "Explica qué busca cada mensaje en quien lo lee.",
                "Compara el tono de los dos mensajes.",
                "Elige el mensaje que convocaría mejor y justifica con dos razones.",
            ],
            "entrega": [
                "Entrega la tabla, la comparación del tono y la elección justificada.",
            ],
        },
        "teacher": {
            "proposito": "Detecta la intención comunicativa a partir de pistas verbales y compara los efectos de dos mensajes.",
            "evidencia": "Intenciones diferenciadas, pistas identificadas y elección justificada.",
            "secuencia": [
                ("Modelado breve (10 min).", "Pregunta qué siente un lector con 'por culpa de algunos' y qué cambia si se elimina esa frase."),
                ("Práctica en parejas (20 min).", "Cada pareja subraya pistas, define la intención y compara el tono."),
                ("Cierre (15 min).", "Pide defender la elección y proponer una versión mejorada del mensaje B."),
            ],
            "respuestas": [
                "A busca convocar y motivar; B busca reprochar y presionar.",
                "Pistas de A: invitación directa y ofrecimiento de un refrigerio. Pistas de B: 'por culpa de algunos' y 'esperamos que todos cumplan'.",
                "El tono de A es cercano y positivo; el de B es acusatorio.",
                "A convocaría mejor porque invita y ofrece algo, sin culpar.",
            ],
            "criterios": [
                ["Detecta la intención", "No identifica la intención.", "Confunde intención y tema.", "Identifica la intención de cada mensaje.", "Explica cómo la intención orienta las palabras."],
                ["Identifica pistas", "No cita palabras.", "Cita palabras sin relacionarlas.", "Selecciona pistas pertinentes.", "Relaciona cada pista con un efecto en el lector."],
                ["Compara y elige", "No compara.", "Compara solo un aspecto.", "Compara el tono y elige.", "Justifica la elección con el propósito y el público."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # com-lectura · 3.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "com-lectura-3-01",
        "grade": "3",
        "tarea": "Contrasta dos relatos sobre una faena comunal e identifica por qué difieren.",
        "evidencia": "Cuadro de contraste con la razón de cada testimonio y una explicación de la diferencia.",
        "apoyo": "Dos testimonios breves y una tabla de contraste.",
        "student": {
            "reto": [
                "Lee estos testimonios simulados sobre la misma faena comunal.",
                "Doña Rosa: 'La faena del domingo fue rápida porque llegamos temprano y había muchas manos.'",
                "Don Julio: 'La faena se alargó porque faltaron herramientas y algunos llegaron tarde.'",
            ],
            "table": {
                "headers": ["Testimonio", "Razón que da"],
                "rows": [["Doña Rosa", "Llegaron temprano y había muchas manos"], ["Don Julio", "Faltaron herramientas y algunos llegaron tarde"]],
            },
            "steps": [
                "Lee los dos testimonios y anota qué hecho comparten.",
                "Identifica la razón que da cada persona para explicar la duración.",
                "Compara las razones y señala en qué se diferencian.",
                "Explica por qué dos personas pueden relatar de forma distinta la misma faena.",
            ],
            "entrega": [
                "Entrega el cuadro de contraste y una explicación de la diferencia en tres o cuatro líneas.",
            ],
        },
        "teacher": {
            "proposito": "Contrasta dos versiones de un mismo hecho y explica cómo la perspectiva influye en el relato.",
            "evidencia": "Razones diferenciadas y explicación de la diferencia de perspectivas.",
            "secuencia": [
                ("Modelado breve (10 min).", "Pregunta cómo una misma situación puede vivirse de forma distinta según el lugar o la información de cada persona."),
                ("Práctica en parejas (20 min).", "Cada pareja completa el cuadro y redacta la explicación. Luego compara con otra pareja."),
                ("Cierre (15 min).", "Pide identificar qué testimonio sería más útil para organizar una próxima faena. Justifican."),
            ],
            "respuestas": [
                "Ambos hablan de la misma faena del domingo.",
                "Doña Rosa destaca la rapidez por la puntualidad y la cantidad de personas; Don Julio, la demora por la falta de herramientas.",
                "Las razones difieren porque cada persona observó aspectos distintos de la organización.",
                "Dos relatos pueden diferir sin que uno sea falso: cambian el foco y la experiencia.",
            ],
            "criterios": [
                ["Identifica el hecho común", "No reconoce el tema común.", "Confunde hechos y opiniones.", "Identifica la faena como hecho común.", "Distingue el hecho de su interpretación."],
                ["Compara las razones", "No compara.", "Menciona una sola razón.", "Contrasta las razones de ambos.", "Explica cómo el foco cambia el relato."],
                ["Explica la diferencia", "No explica.", "La explicación es una opinión.", "Explica la diferencia de perspectivas.", "Relaciona perspectiva, experiencia y propósito."],
            ],
        },
    },
    {
        "id": "com-lectura-3-02",
        "grade": "3",
        "tarea": "Identifica la tesis y las evidencias de una columna de opinión escolar.",
        "evidencia": "Tesis, dos evidencias y evaluación de si las evidencias sostienen la tesis.",
        "apoyo": "Columna breve y una tabla para separar tesis, evidencia y opinión.",
        "student": {
            "reto": [
                "Lee esta columna simulada: 'El recreo debe durar más. Los estudiantes necesitan moverse después de varias horas sentados. Además, muchas veces no terminan de comer. Un recreo más largo permitiría descansar y convivir mejor.'",
            ],
            "table": {
                "headers": ["Afirmación", "¿Es una evidencia?"],
                "rows": [["El recreo debe durar más", "No: es la tesis"], ["Necesitan moverse", "Sí: razón vinculada al descanso"], ["No terminan de comer", "Sí: observación que apoya la tesis"]],
            },
            "steps": [
                "Subraya la afirmación principal que defiende la autora.",
                "Señala dos razones o evidencias que usa para sostenerla.",
                "Distingue la tesis de las evidencias y de las opiniones.",
                "Evalúa si las evidencias son suficientes o si falta información.",
            ],
            "entrega": [
                "Entrega la tesis, las dos evidencias y una evaluación breve de su fuerza.",
            ],
        },
        "teacher": {
            "proposito": "Identifica la tesis y las evidencias de un texto de opinión y evalúa la relación entre ambas.",
            "evidencia": "Tesis correcta, dos evidencias y evaluación de su pertinencia.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra cómo una tesis se distingue de una razón. Pregunta qué evidencia faltaría para convencer a alguien."),
                ("Práctica en parejas (20 min).", "Cada pareja subraya tesis y evidencias, y evalúa si son suficientes."),
                ("Cierre (15 min).", "Pide proponer una evidencia adicional, por ejemplo, una encuesta o un testimonio."),
            ],
            "respuestas": [
                "Tesis: el recreo debe durar más.",
                "Evidencias o razones: los estudiantes necesitan moverse y muchas veces no terminan de comer.",
                "Las evidencias son pertinentes, pero faltan datos como cuántos estudiantes lo necesitan o cuánto tiempo adicional se propone.",
            ],
            "criterios": [
                ["Identifica la tesis", "No la identifica.", "Confunde tesis y evidencia.", "Señala la tesis principal.", "Explica por qué es una tesis discutible."],
                ["Selecciona evidencias", "No selecciona evidencias.", "Confunde opiniones con evidencias.", "Selecciona dos evidencias pertinentes.", "Distingue evidencia de ejemplo y de opinión."],
                ["Evalúa la fuerza", "No evalúa.", "La evaluación es general.", "Evalúa si las evidencias sostienen la tesis.", "Propone qué evidencia falta."],
            ],
        },
    },
    {
        "id": "com-lectura-3-03",
        "grade": "3",
        "tarea": "Compara una noticia ficticia con su afiche y distingue información, propósito y audiencia.",
        "evidencia": "Cuadro comparativo con datos, propósito y audiencia de cada texto.",
        "apoyo": "Noticia y afiche simulados, y una tabla de comparación.",
        "student": {
            "reto": [
                "Lee estos textos simulados sobre la misma feria.",
                "Noticia: 'La feria del libro se realizará el viernes 12 en el patio central. Habrá trueque de libros y lectura en voz alta.'",
                "Afiche: 'FERIA DEL LIBRO. Viernes 12. Patio central. ¡Trae un libro y llévate otro!'",
            ],
            "table": {
                "headers": ["Aspecto", "Noticia", "Afiche"],
                "rows": [["Propósito", "Informar", "Invitar y promover"], ["Audiencia", "Comunidad escolar", "Estudiantes y familias"], ["Detalle que agrega", "Lectura en voz alta", "Invitación a traer un libro"]],
            },
            "steps": [
                "Lee los dos textos y anota los datos que comparten.",
                "Identifica qué información agrega cada uno.",
                "Señala el propósito y la audiencia de cada texto.",
                "Explica por qué el afiche usa frases más breves que la noticia.",
            ],
            "entrega": [
                "Entrega el cuadro comparativo y una explicación del formato de cada texto.",
            ],
        },
        "teacher": {
            "proposito": "Compara dos textos sobre un mismo hecho y explica cómo el formato y el propósito modifican la información.",
            "evidencia": "Datos comunes y diferenciados, propósito, audiencia y explicación del formato.",
            "secuencia": [
                ("Modelado breve (10 min).", "Compara un titular de noticia con un afiche y pregunta qué información se pierde o se destaca."),
                ("Práctica en parejas (20 min).", "Cada pareja completa el cuadro y explica por qué el afiche reduce el texto."),
                ("Cierre (15 min).", "Pide transformar una frase de la noticia en un mensaje de afiche. Comparan resultados."),
            ],
            "respuestas": [
                "Datos comunes: feria del libro, viernes 12 y patio central.",
                "La noticia agrega el trueque y la lectura en voz alta; el afiche agrega la invitación a traer un libro.",
                "La noticia informa a la comunidad escolar; el afiche invita a estudiantes y familias.",
                "El afiche usa frases breves porque debe leerse rápido y motivar una acción.",
            ],
            "criterios": [
                ["Compara la información", "No identifica datos comunes.", "Confunde los datos de cada texto.", "Distingue datos comunes y agregados.", "Explica qué información se jerarquiza."],
                ["Distingue propósito", "No distingue propósito.", "Asigna el mismo propósito a ambos.", "Identifica el propósito de cada texto.", "Relaciona propósito, formato y audiencia."],
                ["Explica el formato", "No explica.", "La explicación es vaga.", "Explica la brevedad del afiche.", "Relaciona brevedad, lectura rápida y acción."],
            ],
        },
    },
    {
        "id": "com-lectura-3-04",
        "grade": "3",
        "tarea": "Sigue un tema a través de los subtítulos de un artículo y resume la idea de cada parte.",
        "evidencia": "Idea principal de cada subtítulo y tema global del artículo.",
        "apoyo": "Artículo con subtítulos y una tabla de seguimiento del tema.",
        "student": {
            "reto": [
                "Lee este artículo simulado con subtítulos.",
                "El agua en la escuela. Problemas detectados: los caños gotean y no hay recipientes para reutilizar el agua. Propuestas: reparar las fugas y colocar baldes en los patios.",
            ],
            "table": {
                "headers": ["Subtítulo", "Idea principal"],
                "rows": [["El agua en la escuela", "Presenta el tema general"], ["Problemas detectados", "Describe las fugas y la falta de recipientes"], ["Propuestas", "Plantea reparaciones y reutilización"]],
            },
            "steps": [
                "Lee el artículo y anota el tema general.",
                "Escribe la idea principal de cada sección a partir de su subtítulo.",
                "Explica cómo los subtítulos ayudan a seguir el tema.",
                "Resume el artículo en una frase que integre las tres partes.",
            ],
            "entrega": [
                "Entrega la tabla de ideas y el resumen en una frase.",
            ],
        },
        "teacher": {
            "proposito": "Usa los subtítulos para seguir el desarrollo de un tema y sintetizar la información de un artículo.",
            "evidencia": "Ideas principales por sección y resumen que integra el tema.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra cómo un subtítulo anticipa el contenido. Pregunta qué esperarían encontrar en 'Propuestas'."),
                ("Práctica en parejas (20 min).", "Cada pareja escribe la idea de cada sección y construye el resumen."),
                ("Cierre (15 min).", "Pide comparar resúmenes y elegir el que integra mejor las tres partes. Ajustan frases que solo copian un subtítulo."),
            ],
            "respuestas": [
                "Tema general: el uso y cuidado del agua en la escuela.",
                "Problemas: fugas en los caños y falta de recipientes para reutilizar agua.",
                "Propuestas: reparar fugas y colocar baldes en los patios.",
                "Resumen posible: 'El artículo describe los problemas de agua en la escuela y propone reparar fugas y reutilizar el agua.'",
            ],
            "criterios": [
                ["Sigue los subtítulos", "Ignora los subtítulos.", "Lee sin relacionar las secciones.", "Relaciona cada subtítulo con su idea.", "Explica cómo los subtítulos organizan el tema."],
                ["Sintetiza cada parte", "Copia fragmentos sin sintetizar.", "Resume solo una sección.", "Resume las tres secciones.", "Distingue idea principal y detalles."],
                ["Integra el resumen", "El resumen es una lista.", "El resumen omite una parte.", "Integra las tres partes en una frase.", "El resumen conserva el sentido global."],
            ],
        },
    },
    {
        "id": "com-lectura-3-05",
        "grade": "3",
        "tarea": "Verifica si una afirmación se sostiene con los datos de dos textos sobre lectura.",
        "evidencia": "Afirmación evaluada, datos usados y explicación de si se sostiene o no.",
        "apoyo": "Dos textos breves con datos y una tabla de verificación.",
        "student": {
            "reto": [
                "Lee estos textos simulados.",
                "Texto A: 'En la escuela, 18 de 40 estudiantes leen por gusto.'",
                "Texto B: 'La mayoría de estudiantes no lee por gusto.'",
            ],
            "table": {
                "headers": ["Afirmación", "Dato disponible", "¿Se sostiene?"],
                "rows": [["La mayoría no lee por gusto", "18 de 40 leen por gusto", "Sí: 22 de 40 no leen por gusto"]],
            },
            "steps": [
                "Lee los dos textos y extrae el dato numérico del texto A.",
                "Calcula cuántos estudiantes no leen por gusto.",
                "Compara ese resultado con la afirmación del texto B.",
                "Explica si la afirmación se sostiene y qué precaución debe tenerse con el tamaño de la muestra.",
            ],
            "entrega": [
                "Entrega el cálculo, la evaluación de la afirmación y una precaución sobre los datos.",
            ],
        },
        "teacher": {
            "proposito": "Verifica una afirmación con datos y distingue una conclusión válida de una generalización apresurada.",
            "evidencia": "Cálculo de 22 de 40 y evaluación de la afirmación con una precaución.",
            "secuencia": [
                ("Modelado breve (10 min).", "Calcula con el grupo el complemento de 18 y pregunta si 40 estudiantes representan a toda la escuela."),
                ("Práctica en parejas (20 min).", "Cada pareja verifica la afirmación y redacta la precaución sobre la muestra."),
                ("Cierre (15 min).", "Pide comparar evaluaciones y distinguir 'en este grupo' de 'en toda la escuela'."),
            ],
            "respuestas": [
                "El texto A indica que 18 de 40 leen por gusto.",
                "Entonces 40 - 18 = 22 estudiantes no leen por gusto.",
                "La afirmación del texto B se sostiene para ese grupo, porque 22 es más de la mitad.",
                "Precaución: los datos corresponden a un grupo de 40; no conviene generalizar a toda la escuela sin más información.",
            ],
            "criterios": [
                ["Extrae el dato", "No usa el dato.", "Confunde las cifras.", "Extrae 18 de 40.", "Identifica qué representa cada cifra."],
                ["Verifica la afirmación", "No verifica.", "Verifica sin calcular.", "Calcula 22 de 40 y compara.", "Distingue el grupo de la población total."],
                ["Formula precauciones", "No formula precauciones.", "La precaución es general.", "Señala el límite de la muestra.", "Explica cómo afectaría una muestra mayor."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # com-lectura · 4.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "com-lectura-4-01",
        "grade": "4",
        "tarea": "Evalúa la credibilidad de tres fuentes en un debate simulado sobre el transporte.",
        "evidencia": "Tipo de fuente, criterios de credibilidad y elección de la fuente más sólida.",
        "apoyo": "Tres fuentes breves y una tabla de criterios de credibilidad.",
        "student": {
            "reto": [
                "Lee estas fuentes simuladas sobre el transporte.",
                "Fuente 1, un vecino en redes: 'Los buses siempre llegan tarde.'",
                "Fuente 2, un informe municipal simulado: 'El 62 % de los buses cumplió el horario en setiembre.'",
                "Fuente 3, una estudiante: 'Mi bus llegó tarde tres veces esta semana.'",
            ],
            "table": {
                "headers": ["Fuente", "Tipo", "Fortaleza o límite"],
                "rows": [["Vecino en redes", "Opinión informal", "Sin datos ni método"], ["Informe municipal", "Documento con datos", "Muestra y periodo definidos"], ["Estudiante", "Testimonio personal", "Experiencia limitada"]],
            },
            "steps": [
                "Identifica qué tipo de fuente es cada una.",
                "Aplica criterios de credibilidad: datos, autoridad, método y actualidad.",
                "Señala una fortaleza y un límite de cada fuente.",
                "Elige la fuente más sólida para afirmar cuántos buses cumplen el horario y justifica.",
            ],
            "entrega": [
                "Entrega la tabla de evaluación y la elección de la fuente con dos razones.",
            ],
        },
        "teacher": {
            "proposito": "Evalúa fuentes según criterios de credibilidad y distingue datos sistemáticos de opiniones o testimonios aislados.",
            "evidencia": "Fuentes clasificadas, criterios aplicados y elección justificada del informe con datos.",
            "secuencia": [
                ("Modelado breve (10 min).", "Pregunta qué fuente permitiría responder cuántos buses cumplen el horario y por qué."),
                ("Práctica en parejas (20 min).", "Cada pareja clasifica las fuentes y aplica los criterios. Luego elige la más sólida."),
                ("Cierre (15 min).", "Pide imaginar cómo se recogieron los datos del informe y qué lo haría más confiable."),
            ],
            "respuestas": [
                "El vecino expresa una opinión sin datos; la estudiante aporta un testimonio personal.",
                "El informe municipal es la fuente más sólida porque presenta un porcentaje con un periodo definido.",
                "Criterios: autoridad de la fuente, existencia de datos, método de recolección y actualidad.",
                "El testimonio y la opinión pueden usarse como ejemplos, pero no para generalizar.",
            ],
            "criterios": [
                ["Clasifica fuentes", "No distingue tipos.", "Confunde opinión con dato.", "Clasifica opinión, informe y testimonio.", "Explica el alcance de cada tipo."],
                ["Aplica criterios", "No usa criterios.", "Usa un criterio sin justificar.", "Aplica datos, autoridad y método.", "Jerarquiza criterios según la pregunta."],
                ["Elige y justifica", "Elige sin razones.", "Elige una fuente débil por simpatía.", "Elige el informe con dos razones.", "Reconoce límites de la fuente elegida."],
            ],
        },
    },
    {
        "id": "com-lectura-4-02",
        "grade": "4",
        "tarea": "Interpreta la ironía en dos textos de opinión y distingue el sentido literal del intencionado.",
        "evidencia": "Sentido literal e irónico de cada texto y las pistas que permiten interpretarlo.",
        "apoyo": "Dos textos breves y una tabla de sentido literal e irónico.",
        "student": {
            "reto": [
                "Lee estos textos simulados.",
                "Texto A: 'Excelente idea: cerrar la biblioteca justo cuando más estudiantes quieren leer.'",
                "Texto B: 'Qué maravilla: otra vez se rompió el proyector antes de la exposición.'",
            ],
            "table": {
                "headers": ["Texto", "Sentido literal", "Sentido irónico"],
                "rows": [["A", "La idea de cerrar es excelente", "La idea es mala o inoportuna"], ["B", "Es maravilloso que se rompa", "Es molesto y previsible"]],
            },
            "steps": [
                "Lee cada texto y escribe su sentido literal.",
                "Identifica las palabras que entran en contradicción con la situación.",
                "Explica el sentido irónico de cada texto.",
                "Señala qué pista ayuda a un lector a no tomar las palabras al pie de la letra.",
            ],
            "entrega": [
                "Entrega la tabla y una explicación de las pistas de ironía.",
            ],
        },
        "teacher": {
            "proposito": "Interpreta enunciados irónicos a partir del contraste entre lo dicho y la situación.",
            "evidencia": "Sentido literal e irónico correctos y pistas identificadas.",
            "secuencia": [
                ("Modelado breve (10 min).", "Di una frase irónica sobre algo que sale mal y pregunta qué se quiso decir realmente."),
                ("Práctica en parejas (20 min).", "Cada pareja completa la tabla y subraya las palabras que producen el contraste."),
                ("Cierre (15 min).", "Pide escribir una frase irónica sobre una situación escolar y explicar el contraste."),
            ],
            "respuestas": [
                "Texto A literal: cerrar la biblioteca es una excelente idea; irónico: es una idea inoportuna.",
                "Texto B literal: es maravilloso que se rompa el proyector; irónico: es molesto y previsible.",
                "Pistas: 'excelente' y 'maravilla' contrastan con situaciones negativas.",
                "La ironía requiere que el lector comparta el contexto para notar el contraste.",
            ],
            "criterios": [
                ["Distingue sentidos", "Solo lee literalmente.", "Confunde literal e irónico.", "Distingue ambos sentidos.", "Explica la relación de contraste."],
                ["Identifica pistas", "No identifica pistas.", "Señala palabras sin explicar.", "Identifica palabras de contraste.", "Relaciona las pistas con el contexto."],
                ["Explica la ironía", "No explica.", "La explicación es confusa.", "Explica el sentido intencionado.", "Explica cómo la ironía critica la situación."],
            ],
        },
    },
    {
        "id": "com-lectura-4-03",
        "grade": "4",
        "tarea": "Analiza el efecto de una metáfora en una crónica de Ayabaca.",
        "evidencia": "Metáfora identificada, elementos comparados y explicación del efecto en el lector.",
        "apoyo": "Fragmento de crónica y una tabla de comparación.",
        "student": {
            "reto": [
                "Lee este fragmento simulado: 'Al amanecer, la feria despertó como un río de sombreros que bajaba por las calles de Ayabaca.'",
            ],
            "table": {
                "headers": ["Expresión", "Qué compara", "Efecto"],
                "rows": [["río de sombreros", "La feria con un río y los sombreros con su corriente", "Muestra movimiento, cantidad y color"]],
            },
            "steps": [
                "Localiza la expresión metafórica del fragmento.",
                "Explica qué elemento real se compara con qué imagen.",
                "Describe qué efecto produce en quien lee: movimiento, cantidad, color o emoción.",
                "Sustituye la metáfora por una descripción literal y compara el efecto.",
            ],
            "entrega": [
                "Entrega la metáfora, los elementos comparados y la comparación entre la versión metafórica y la literal.",
            ],
        },
        "teacher": {
            "proposito": "Interpreta una metáfora y explica cómo contribuye a crear una imagen y un efecto en el lector.",
            "evidencia": "Metáfora identificada, elementos comparados y efecto explicado.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra cómo una metáfora acerca dos imágenes. Pregunta qué se gana frente a una descripción literal."),
                ("Práctica en parejas (20 min).", "Cada pareja completa la tabla y escribe la versión literal. Comparan efectos."),
                ("Cierre (15 min).", "Pide crear una metáfora breve sobre la feria y explicar qué efecto busca."),
            ],
            "respuestas": [
                "La metáfora es 'un río de sombreros'.",
                "Compara la feria con un río y los sombreros con la corriente que baja por las calles.",
                "Produce una imagen de movimiento, cantidad y color; sugiere que la feria fluye y ocupa las calles.",
                "La versión literal ('había muchos sombreros moviéndose por las calles') informa, pero pierde la fuerza visual.",
            ],
            "criterios": [
                ["Identifica la metáfora", "No la identifica.", "La confunde con una comparación simple.", "Localiza la expresión metafórica.", "Distingue metáfora y símil."],
                ["Explica la comparación", "No explica.", "Explica solo un elemento.", "Relaciona los elementos comparados.", "Explica cómo se construye la imagen."],
                ["Analiza el efecto", "No analiza el efecto.", "El efecto es una opinión vaga.", "Describe el efecto en el lector.", "Contrasta el efecto con la versión literal."],
            ],
        },
    },
    {
        "id": "com-lectura-4-04",
        "grade": "4",
        "tarea": "Analiza las técnicas persuasivas de una publicidad escolar inventada.",
        "evidencia": "Técnicas identificadas, palabras que las evidencian y evaluación del efecto.",
        "apoyo": "Anuncio breve y una tabla de técnicas persuasivas.",
        "student": {
            "reto": [
                "Lee este anuncio simulado: '¡Únete al club de lectura! Los mejores estudiantes ya están dentro. ¿Y tú?'",
            ],
            "table": {
                "headers": ["Técnica", "Palabra o frase", "Efecto"],
                "rows": [["Exclusividad", "'Los mejores estudiantes'", "Sugiere que pertenecer es un logro"], ["Presión social", "'ya están dentro'", "Invita a no quedarse fuera"], ["Interpelación", "'¿Y tú?'", "Compromete directamente al lector"]],
            },
            "steps": [
                "Lee el anuncio y subraya las expresiones que buscan influir en el lector.",
                "Identifica al menos dos técnicas persuasivas.",
                "Explica qué efecto busca cada técnica.",
                "Evalúa si el anuncio informa o solo presiona, y propone una versión más informativa.",
            ],
            "entrega": [
                "Entrega la tabla de técnicas y la versión informativa del anuncio.",
            ],
        },
        "teacher": {
            "proposito": "Analiza técnicas persuasivas en un texto publicitario y evalúa su efecto en el lector.",
            "evidencia": "Dos técnicas identificadas con evidencia y una versión informativa del anuncio.",
            "secuencia": [
                ("Modelado breve (10 min).", "Pregunta qué siente el lector con 'los mejores ya están dentro' y qué información falta."),
                ("Práctica en parejas (20 min).", "Cada pareja identifica técnicas, efectos y redacta una versión informativa."),
                ("Cierre (15 min).", "Pide comparar el anuncio original y la versión informativa. Discuten qué se gana y qué se pierde."),
            ],
            "respuestas": [
                "Técnicas: exclusividad ('los mejores estudiantes'), presión social ('ya están dentro') e interpelación ('¿Y tú?').",
                "El anuncio busca que el lector se sienta invitado a pertenecer a un grupo selecto.",
                "Informa poco: no dice cuándo se reúne el club, qué actividades realiza ni cómo inscribirse.",
                "Versión informativa posible: 'El club de lectura se reúne los miércoles en la biblioteca. Inscríbete con tu tutor.'",
            ],
            "criterios": [
                ["Identifica técnicas", "No identifica técnicas.", "Confunde técnica con tema.", "Identifica dos técnicas pertinentes.", "Distingue técnicas y efectos."],
                ["Sustenta con palabras", "No cita el anuncio.", "Cita palabras sin relacionarlas.", "Relaciona cada técnica con una frase.", "Explica cómo la frase produce el efecto."],
                ["Evalúa y propone", "No evalúa.", "La evaluación es una opinión.", "Evalúa si informa o presiona.", "Propone una versión informativa coherente."],
            ],
        },
    },
    {
        "id": "com-lectura-4-05",
        "grade": "4",
        "tarea": "Detecta omisiones en dos fuentes sobre el transporte y explica su efecto en el lector.",
        "evidencia": "Información incluida y omitida en cada texto, y explicación del efecto de la omisión.",
        "apoyo": "Dos textos breves y una tabla de comparación.",
        "student": {
            "reto": [
                "Lee estos textos simulados sobre una nueva ruta de transporte.",
                "Texto A: 'La nueva ruta redujo el tiempo de viaje en 10 minutos.'",
                "Texto B: 'La nueva ruta redujo el tiempo de viaje, aunque aumentó el costo del pasaje.'",
            ],
            "table": {
                "headers": ["Texto", "Información que incluye", "Información que omite"],
                "rows": [["A", "Reducción de 10 minutos", "Aumento del costo"], ["B", "Reducción de tiempo y aumento de costo", "Cifra exacta de la reducción"]],
            },
            "steps": [
                "Lee los dos textos y anota qué información comparten.",
                "Identifica qué información agrega el texto B.",
                "Explica qué omite el texto A y cómo esa omisión afecta la decisión del lector.",
                "Escribe una conclusión sobre cuál texto ofrece una visión más completa.",
            ],
            "entrega": [
                "Entrega la tabla y una conclusión de tres líneas sobre la omisión.",
            ],
        },
        "teacher": {
            "proposito": "Detecta información omitida en una fuente y explica cómo la selección de datos influye en la interpretación.",
            "evidencia": "Omisión identificada, efecto explicado y conclusión sobre la fuente más completa.",
            "secuencia": [
                ("Modelado breve (10 min).", "Pregunta qué decisión tomaría alguien que solo lee el texto A. Luego presenta el texto B."),
                ("Práctica en parejas (20 min).", "Cada pareja completa la tabla y explica el efecto de la omisión."),
                ("Cierre (15 min).", "Pide reescribir el texto A para incluir la información omitida sin perder brevedad."),
            ],
            "respuestas": [
                "Ambos textos mencionan la reducción del tiempo de viaje.",
                "El texto B agrega que aumentó el costo del pasaje.",
                "El texto A omite el aumento del costo; un lector podría pensar que la nueva ruta es mejor sin considerar el gasto.",
                "El texto B ofrece una visión más completa porque presenta una ventaja y una desventaja.",
            ],
            "criterios": [
                ["Identifica la omisión", "No detecta omisiones.", "Confunde información presente con omitida.", "Señala la omisión del texto A.", "Explica por qué la omisión es relevante."],
                ["Explica el efecto", "No explica.", "El efecto es general.", "Explica cómo cambia la decisión del lector.", "Relaciona omisión, propósito y público."],
                ["Concluye", "No concluye.", "La conclusión repite la tabla.", "Concluye cuál texto es más completo.", "Justifica la conclusión con la información omitida."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # com-lectura · 5.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "com-lectura-5-01",
        "grade": "5",
        "tarea": "Compara tres posiciones sobre el acceso al agua en un dossier y evalúa sus argumentos.",
        "evidencia": "Posiciones, argumentos y evidencias comparadas, y una evaluación de la más sustentada.",
        "apoyo": "Tres extractos breves y una tabla de posiciones, argumentos y evidencias.",
        "student": {
            "reto": [
                "Lee estos extractos simulados de un dossier sobre el acceso al agua.",
                "Posición 1, empresa: 'La inversión privada mejora el servicio porque moderniza las redes.'",
                "Posición 2, comunidad: 'El agua es un derecho y no debe depender de una tarifa que no podemos pagar.'",
                "Posición 3, municipio: 'Se necesita un plan mixto: inversión pública y control comunitario.'",
            ],
            "table": {
                "headers": ["Posición", "Argumento principal", "Evidencia que aporta"],
                "rows": [["Empresa", "La inversión privada moderniza", "No presenta datos en el extracto"], ["Comunidad", "El agua es un derecho", "Apela a la experiencia de las tarifas"], ["Municipio", "Plan mixto", "Propone control y financiamiento"]],
            },
            "steps": [
                "Resume la posición de cada extracto en una frase.",
                "Identifica el argumento principal y la evidencia que aporta cada uno.",
                "Compara qué evidencia falta y qué supuestos sostiene cada posición.",
                "Evalúa cuál está mejor sustentada y explica qué información necesitaría para decidir.",
            ],
            "entrega": [
                "Entrega el cuadro comparativo y una evaluación de la posición mejor sustentada.",
            ],
        },
        "teacher": {
            "proposito": "Compara posiciones sobre un problema público y evalúa la calidad de sus argumentos y evidencias.",
            "evidencia": "Tres posiciones resumidas, evidencias comparadas y evaluación argumentada.",
            "secuencia": [
                ("Modelado breve (10 min).", "Pregunta qué diferencia hay entre una afirmación y una evidencia. Aplica la distinción a la posición de la empresa."),
                ("Práctica en parejas (20 min).", "Cada pareja completa el cuadro y evalúa qué información falta para decidir."),
                ("Cierre (15 min).", "Pide defender la posición mejor sustentada y reconocer su punto débil."),
            ],
            "respuestas": [
                "Empresa: la inversión privada mejora el servicio; comunidad: el agua es un derecho; municipio: se requiere un plan mixto.",
                "La comunidad aporta una experiencia, pero no datos; la empresa afirma sin evidencia en el extracto; el municipio propone un mecanismo.",
                "Ninguna posición presenta datos suficientes; la del municipio explicita una forma de control.",
                "Para decidir faltaría conocer costos, cobertura, calidad del servicio y participación comunitaria.",
            ],
            "criterios": [
                ["Resume posiciones", "No distingue las posiciones.", "Confunde argumentos de dos posiciones.", "Resume cada posición con claridad.", "Distingue posición, argumento y evidencia."],
                ["Compara evidencias", "No compara evidencias.", "Señala evidencias sin evaluarlas.", "Compara qué evidencia aporta cada una.", "Explica qué falta para sostener cada posición."],
                ["Evalúa y decide", "Elige sin criterios.", "La evaluación es una opinión.", "Evalúa la posición mejor sustentada.", "Reconoce límites y propone información faltante."],
            ],
        },
    },
    {
        "id": "com-lectura-5-02",
        "grade": "5",
        "tarea": "Compara un testimonio y un editorial sobre el agua y distingue su aporte al debate.",
        "evidencia": "Tipo de texto, propósito y aporte de cada uno, y explicación de su complementariedad.",
        "apoyo": "Testimonio y editorial breves, y una tabla de comparación.",
        "student": {
            "reto": [
                "Lee estos textos simulados.",
                "Testimonio: 'Desde que llegó el agua potable, mis hijos no se enferman como antes.'",
                "Editorial: 'La inversión en agua potable es urgente; ninguna comunidad debe esperar otra década.'",
            ],
            "table": {
                "headers": ["Texto", "Tipo", "Aporte al debate"],
                "rows": [["Testimonio", "Voz personal", "Muestra un efecto concreto en la salud"], ["Editorial", "Opinión argumentada", "Plantea una urgencia y una demanda pública"]],
            },
            "steps": [
                "Identifica el tipo de texto y quién habla en cada uno.",
                "Señala el propósito de cada texto.",
                "Explica qué aporta el testimonio y qué aporta el editorial.",
                "Argumenta por qué ambos pueden complementarse en una exposición.",
            ],
            "entrega": [
                "Entrega la tabla y un párrafo que integre el aporte de ambos textos.",
            ],
        },
        "teacher": {
            "proposito": "Distingue el valor de un testimonio y de un editorial, y explica cómo se complementan para sostener una postura.",
            "evidencia": "Tipos de texto, propósitos y aportes diferenciados, con integración argumentada.",
            "secuencia": [
                ("Modelado breve (10 min).", "Pregunta qué aporta una voz personal que no aporta un editorial, y viceversa."),
                ("Práctica en parejas (20 min).", "Cada pareja completa la tabla y redacta un párrafo de integración."),
                ("Cierre (15 min).", "Pide evaluar si el testimonio puede generalizarse. Distinguen ejemplo y evidencia representativa."),
            ],
            "respuestas": [
                "El testimonio es una voz personal; el editorial es una opinión argumentada de un medio.",
                "El testimonio muestra un efecto concreto en la salud; el editorial plantea una urgencia pública.",
                "Se complementan: el testimonio da un caso cercano y el editorial lo conecta con una demanda colectiva.",
                "El testimonio no prueba que ocurra en toda la comunidad; sirve como ejemplo, no como generalización.",
            ],
            "criterios": [
                ["Distingue tipos", "No distingue testimonio y editorial.", "Confunde opinión con testimonio.", "Identifica tipo y voz de cada texto.", "Explica el alcance de cada tipo."],
                ["Compara propósitos", "No compara propósitos.", "Asigna el mismo propósito a ambos.", "Distingue el propósito de cada texto.", "Relaciona propósito y efecto en el lector."],
                ["Integra aportes", "No integra.", "Integra solo un texto.", "Explica cómo se complementan.", "Usa ambos sin generalizar el testimonio."],
            ],
        },
    },
    {
        "id": "com-lectura-5-03",
        "grade": "5",
        "tarea": "Analiza el sesgo de un titular frente a una tabla simulada y propone un titular más preciso.",
        "evidencia": "Sesgo identificado, datos omitidos y titular alternativo justificado.",
        "apoyo": "Titular, tabla de datos y una lista de preguntas para verificar.",
        "student": {
            "reto": [
                "Lee este titular simulado: 'El 80 % de estudiantes aprueba la nueva medida.'",
                "La tabla indica que se encuestó a 20 estudiantes de 200 y que 16 de los 20 aprobaron.",
            ],
            "table": {
                "headers": ["Dato", "Información"],
                "rows": [["Encuestados", "20 de 200"], ["Aprueba", "16 de 20 (80 %)"], ["No respondió", "180"]],
            },
            "steps": [
                "Identifica qué afirma el titular y qué datos presenta la tabla.",
                "Calcula el porcentaje de aprobación dentro de la muestra y compáralo con el total.",
                "Explica qué información omite el titular y por qué puede inducir a error.",
                "Propón un titular más preciso que incluya el tamaño de la muestra.",
            ],
            "entrega": [
                "Entrega el análisis del sesgo y el titular alternativo.",
            ],
        },
        "teacher": {
            "proposito": "Analiza cómo un titular puede exagerar un resultado y propone una formulación ajustada a los datos.",
            "evidencia": "Sesgo identificado, muestra señalada y titular alternativo preciso.",
            "secuencia": [
                ("Modelado breve (10 min).", "Pregunta si 16 de 20 representa a 200 estudiantes. Muestra la diferencia entre porcentaje de la muestra y del total."),
                ("Práctica en parejas (20 min).", "Cada pareja analiza la omisión y redacta un titular alternativo."),
                ("Cierre (15 min).", "Pide comparar titulares y elegir el más preciso. Justifican con los datos."),
            ],
            "respuestas": [
                "El titular generaliza el 80 % sin indicar que solo respondieron 20 de 200 estudiantes.",
                "El 80 % corresponde a la muestra de 20; los 180 restantes no respondieron.",
                "El titular omite el tamaño y la representatividad de la muestra, por lo que puede hacer creer que toda la escuela aprueba.",
                "Titular alternativo posible: '16 de 20 estudiantes encuestados aprueban la medida; 180 no respondieron.'",
            ],
            "criterios": [
                ["Identifica el sesgo", "No identifica el problema.", "Menciona el porcentaje sin analizarlo.", "Señala la generalización indebida.", "Explica la diferencia entre muestra y total."],
                ["Usa los datos", "No usa la tabla.", "Confunde 20 con 200.", "Calcula y compara los datos.", "Explica el efecto de la no respuesta."],
                ["Propone un titular", "No propone.", "El titular repite el sesgo.", "Propone un titular con la muestra.", "El titular es preciso, breve y verificable."],
            ],
        },
    },
    {
        "id": "com-lectura-5-04",
        "grade": "5",
        "tarea": "Analiza un razonamiento engañoso en una carta pública modelo y lo refuta.",
        "evidencia": "Falacia identificada, explicación del error lógico y refutación con un contraejemplo.",
        "apoyo": "Carta breve y una tabla de afirmaciones y problemas lógicos.",
        "student": {
            "reto": [
                "Lee este fragmento simulado de una carta pública: 'Si no apoyas la campaña, estás en contra de la lectura. Todos los que aman leer apoyan. Por eso, debes apoyar.'",
            ],
            "table": {
                "headers": ["Afirmación", "Problema lógico"],
                "rows": [["Si no apoyas, estás en contra de la lectura", "Falso dilema: reduce las opciones a dos"], ["Todos los que aman leer apoyan", "Generalización sin evidencia"], ["Por eso, debes apoyar", "Conclusión que presiona en lugar de argumentar"]],
            },
            "steps": [
                "Identifica la conclusión que la carta quiere imponer.",
                "Señala la afirmación que reduce las opciones a dos posiciones extremas.",
                "Explica por qué el razonamiento es engañoso y qué alternativa deja fuera.",
                "Escribe una refutación breve con un contraejemplo o una distinción.",
            ],
            "entrega": [
                "Entrega la falacia identificada, la explicación y la refutación.",
            ],
        },
        "teacher": {
            "proposito": "Identifica un falso dilema y una generalización, y refuta el razonamiento con argumentos propios.",
            "evidencia": "Falacia nombrada, error explicado y refutación con contraejemplo.",
            "secuencia": [
                ("Modelado breve (10 min).", "Presenta un falso dilema sencillo y pregunta qué tercera opción deja fuera."),
                ("Práctica en parejas (20 min).", "Cada pareja identifica la falacia, la explica y escribe una refutación."),
                ("Cierre (15 min).", "Pide leer refutaciones y comprobar si responden al argumento sin atacar a la persona."),
            ],
            "respuestas": [
                "La carta concluye que se debe apoyar la campaña.",
                "El falso dilema está en 'si no apoyas, estás en contra de la lectura': se puede apoyar la lectura sin apoyar esa campaña.",
                "También generaliza al afirmar que todos los que aman leer apoyan, sin aportar evidencia.",
                "Refutación posible: 'Se puede estar a favor de la lectura y en desacuerdo con esta campaña; una cosa no implica la otra.'",
            ],
            "criterios": [
                ["Identifica la falacia", "No identifica el problema.", "Confunde falacia con opinión.", "Nombra el falso dilema o la generalización.", "Distingue varias falacias en el texto."],
                ["Explica el error", "No explica.", "La explicación es vaga.", "Explica por qué el razonamiento es engañoso.", "Muestra qué opción deja fuera."],
                ["Refuta", "No refuta.", "Refuta atacando a la persona.", "Refuta con un contraejemplo o distinción.", "Refuta y propone una forma más precisa de argumentar."],
            ],
        },
    },
    {
        "id": "com-lectura-5-05",
        "grade": "5",
        "tarea": "Elabora un dictamen de confiabilidad de tres fuentes para una exposición.",
        "evidencia": "Evaluación de cada fuente, elección de las más confiables y recomendaciones de verificación.",
        "apoyo": "Tres fuentes simuladas y una tabla de criterios.",
        "student": {
            "reto": [
                "Preparas una exposición y encuentras estas fuentes simuladas.",
                "Fuente 1: un blog sin autor que afirma que 'el agua embotellada es siempre más segura'.",
                "Fuente 2: un informe con datos, método y fecha sobre la calidad del agua.",
                "Fuente 3: un video viral que muestra un experimento sin explicar el procedimiento.",
            ],
            "table": {
                "headers": ["Fuente", "Fortaleza", "Límite"],
                "rows": [["Blog sin autor", "Lenguaje sencillo", "Sin autoría ni evidencia"], ["Informe con datos", "Método y fecha", "Puede requerir interpretación"], ["Video viral", "Impacto visual", "Sin procedimiento verificable"]],
            },
            "steps": [
                "Clasifica cada fuente y busca autor, fecha, método y evidencia.",
                "Aplica criterios de confiabilidad y anota una fortaleza y un límite por fuente.",
                "Elige las fuentes que usarías y explica por qué descartas las otras.",
                "Propón qué deberías verificar antes de citar cada fuente.",
            ],
            "entrega": [
                "Entrega el dictamen con la elección de fuentes y dos recomendaciones de verificación.",
            ],
        },
        "teacher": {
            "proposito": "Evalúa la confiabilidad de fuentes y decide cuáles usar en una exposición, justificando la selección.",
            "evidencia": "Fuentes clasificadas y evaluadas, elección justificada y recomendaciones de verificación.",
            "secuencia": [
                ("Modelado breve (10 min).", "Pregunta qué datos buscarían para confiar en un informe y qué les haría desconfiar de un video."),
                ("Práctica en parejas (20 min).", "Cada pareja evalúa las fuentes y redacta el dictamen."),
                ("Cierre (15 min).", "Pide comparar elecciones y proponer una fuente adicional para completar la exposición."),
            ],
            "respuestas": [
                "El blog carece de autoría y evidencia; el video no explica el procedimiento; el informe presenta método y fecha.",
                "La fuente más confiable para la exposición es el informe, siempre que se interpreten bien los datos.",
                "El blog y el video pueden servir para plantear preguntas, no para afirmar conclusiones.",
                "Antes de citar, conviene verificar autoría, fecha, método y si la conclusión se sostiene con los datos.",
            ],
            "criterios": [
                ["Evalúa las fuentes", "No evalúa.", "Evalúa solo por apariencia.", "Aplica autor, fecha, método y evidencia.", "Jerarquiza criterios según el propósito."],
                ["Elige y justifica", "Elige sin razones.", "Elige la fuente más llamativa.", "Elige el informe y justifica.", "Reconoce límites de la fuente elegida."],
                ["Recomienda verificar", "No recomienda.", "La recomendación es general.", "Propone verificaciones concretas.", "Relaciona la verificación con el uso en la exposición."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # com-oral · 2.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "com-oral-2-01",
        "grade": "2",
        "tarea": "Prepara y realiza una entrevista simulada sobre un oficio local, con preguntas abiertas y repreguntas.",
        "evidencia": "Guion de cinco preguntas, registro de respuestas y una repregunta pertinente.",
        "apoyo": "Tabla de momentos de la entrevista y una lista de preguntas abiertas.",
        "student": {
            "reto": [
                "Entrevista a una persona que se dedica a un oficio local. La entrevista es simulada y las respuestas pueden ser inventadas por un compañero.",
            ],
            "table": {
                "headers": ["Momento", "Pregunta"],
                "rows": [["Apertura", "¿Cómo aprendió su oficio?"], ["Desarrollo", "¿Qué materiales usa y por qué?"], ["Cierre", "¿Qué consejo daría a un joven?"]],
            },
            "steps": [
                "Elige un oficio local y escribe cinco preguntas abiertas.",
                "Ordena las preguntas de lo general a lo específico.",
                "Prepara una repregunta para profundizar en una respuesta.",
                "Realiza la entrevista, registra las respuestas y agradece al final.",
            ],
            "entrega": [
                "Entrega el guion, el registro de respuestas y una frase sobre lo que aprendiste.",
            ],
        },
        "teacher": {
            "proposito": "Planifica y realiza una entrevista breve, formula preguntas abiertas y repregunta a partir de lo escuchado.",
            "evidencia": "Guion de cinco preguntas, respuestas registradas y una repregunta pertinente.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra la diferencia entre '¿le gusta su trabajo?' y '¿qué es lo que más le gusta de su trabajo?'. Pide reformular una pregunta cerrada."),
                ("Práctica en parejas (20 min).", "Una persona entrevista y la otra responde con un rol simulado. Luego intercambian roles y registran."),
                ("Cierre (15 min).", "Pide compartir una repregunta que haya funcionado y explicar por qué dio más información."),
            ],
            "respuestas": [
                "Preguntas abiertas posibles: ¿cómo aprendió el oficio?, ¿qué materiales usa?, ¿cómo cambió su trabajo con el tiempo?",
                "Una repregunta pertinente: '¿Por qué eligió ese material y no otro?'.",
                "El registro puede ser literal o resumido, pero debe conservar las ideas principales.",
            ],
            "criterios": [
                ["Formula preguntas", "Las preguntas son cerradas o confusas.", "Mezcla preguntas abiertas y cerradas sin propósito.", "Formula cinco preguntas abiertas.", "Las preguntas siguen una progresión clara."],
                ["Escucha y repregunta", "No escucha ni repregunta.", "Repregunta sin relación con la respuesta.", "Repregunta a partir de lo escuchado.", "La repregunta profundiza y aclara."],
                ["Registra y cierra", "No registra.", "Registra de forma incompleta.", "Registra las ideas principales y agradece.", "Organiza el registro y destaca lo más valioso."],
            ],
        },
    },
    {
        "id": "com-oral-2-02",
        "grade": "2",
        "tarea": "Explica oralmente los pasos para pedir un préstamo de libros en la biblioteca.",
        "evidencia": "Explicación ordenada con conectores, cuatro pasos y comprobación de comprensión.",
        "apoyo": "Tabla de pasos y una lista de conectores de secuencia.",
        "student": {
            "reto": [
                "Explica a un compañero cómo pedir un préstamo de libros en la biblioteca. La situación y los datos son simulados.",
            ],
            "table": {
                "headers": ["Paso", "Qué decir"],
                "rows": [["1", "Preséntate y muestra tu carné"], ["2", "Pide el libro por su título"], ["3", "Registra el préstamo con el bibliotecario"], ["4", "Anota la fecha de devolución"]],
            },
            "steps": [
                "Ordena los pasos del préstamo y verifica que no falte ninguno.",
                "Explica cada paso con un conector de secuencia: primero, luego, después, finalmente.",
                "Practica la explicación con un compañero en un minuto.",
                "Pide a tu compañero que repita un paso para comprobar si te entendió.",
            ],
            "entrega": [
                "Entrega el guion de la explicación y la comprobación que hizo tu compañero.",
            ],
        },
        "teacher": {
            "proposito": "Explica un procedimiento oralmente con orden, conectores y una comprobación de comprensión.",
            "evidencia": "Explicación de cuatro pasos, uso de conectores y comprobación de comprensión.",
            "secuencia": [
                ("Modelado breve (10 min).", "Explica un procedimiento sencillo y pide al grupo repetir los pasos. Señala los conectores usados."),
                ("Práctica en parejas (20 min).", "Una persona explica y la otra repite o pregunta. Luego intercambian roles."),
                ("Cierre (15 min).", "Pide a dos parejas explicar un paso que haya generado dudas. Mejoran la claridad."),
            ],
            "respuestas": [
                "Los pasos son: presentarse y mostrar el carné, pedir el libro, registrar el préstamo y anotar la fecha de devolución.",
                "Conectores: 'primero', 'luego', 'después' y 'finalmente'.",
                "La comprobación puede ser: '¿Qué debes hacer después de pedir el libro?'.",
            ],
            "criterios": [
                ["Ordena los pasos", "Los pasos están desordenados.", "Omite un paso.", "Explica los cuatro pasos en orden.", "Justifica por qué ese orden es necesario."],
                ["Usa conectores", "No usa conectores.", "Repite un solo conector.", "Usa conectores de secuencia variados.", "Los conectores hacen fluida la explicación."],
                ["Comprueba comprensión", "No comprueba.", "Pregunta '¿entendiste?' sin verificar.", "Pide repetir un paso.", "Ajusta la explicación según la respuesta."],
            ],
        },
    },
    {
        "id": "com-oral-2-03",
        "grade": "2",
        "tarea": "Presenta oralmente una leyenda recreada de la comunidad, con inicio, nudo y desenlace.",
        "evidencia": "Presentación de dos minutos con estructura narrativa, voz clara y cierre.",
        "apoyo": "Esquema de leyenda y una pauta para ensayar en voz alta.",
        "student": {
            "reto": [
                "Presenta oralmente una leyenda recreada de tu comunidad. La leyenda puede ser inventada o adaptada para la actividad.",
            ],
            "table": {
                "headers": ["Parte", "Contenido"],
                "rows": [["Inicio", "Lugar, personajes y situación inicial"], ["Nudo", "Conflicto o hecho misterioso"], ["Desenlace", "Resolución y enseñanza"]],
            },
            "steps": [
                "Elige o inventa una leyenda breve y divídela en inicio, nudo y desenlace.",
                "Escribe frases de apertura y cierre para orientar a la audiencia.",
                "Ensayar en voz alta cuidando el volumen, las pausas y la mirada.",
                "Presenta la leyenda en dos minutos y pide una sugerencia al público.",
            ],
            "entrega": [
                "Entrega el esquema de la leyenda y una nota con la sugerencia recibida.",
            ],
        },
        "teacher": {
            "proposito": "Presenta oralmente una narración breve con estructura clara, voz audible y contacto con la audiencia.",
            "evidencia": "Presentación de dos minutos con inicio, nudo, desenlace y cierre.",
            "secuencia": [
                ("Modelado breve (10 min).", "Narra el inicio de una leyenda y pide identificar el lugar y los personajes. Muestra una frase de apertura."),
                ("Práctica en parejas (20 min).", "Cada persona ensaya con una pareja y recibe una sugerencia sobre volumen, orden o cierre."),
                ("Cierre (15 min).", "Pide presentar frente al grupo y evaluar con una pauta breve: se entiende, se escucha y se distingue el desenlace."),
            ],
            "respuestas": [
                "Apertura posible: 'Cuentan en mi comunidad que, hace muchos años, en el cerro...'",
                "El nudo debe presentar un conflicto o un hecho misterioso que despierte interés.",
                "El desenlace debe resolver el conflicto y dejar una enseñanza o una explicación.",
            ],
            "criterios": [
                ["Estructura la leyenda", "No se distingue la estructura.", "Falta el nudo o el desenlace.", "Presenta inicio, nudo y desenlace.", "Las partes se encadenan con suspenso."],
                ["Usa la voz", "No se escucha.", "Lee sin pausas ni mirada.", "Habla con volumen y pausas adecuadas.", "Usa la voz para crear atmósfera."],
                ["Cierra y recibe aportes", "Termina sin cierre.", "El cierre es abrupto.", "Cierra la historia y pide una sugerencia.", "Integra la sugerencia en una próxima versión."],
            ],
        },
    },
    {
        "id": "com-oral-2-04",
        "grade": "2",
        "tarea": "Participa en una ronda de acuerdos para organizar una exposición, escuchando y resumiendo.",
        "evidencia": "Participación con turnos, dos acuerdos registrados y un resumen del consenso.",
        "apoyo": "Tabla de turnos y una lista de frases para pedir la palabra y resumir.",
        "student": {
            "reto": [
                "El equipo debe acordar por turnos cómo organizar una exposición. La situación es simulada.",
            ],
            "table": {
                "headers": ["Turno", "Acuerdo por tomar"],
                "rows": [["1", "Quién presenta cada parte"], ["2", "Qué materiales se usarán"], ["3", "Cuánto tiempo durará la exposición"]],
            },
            "steps": [
                "Establezcan reglas para pedir la palabra y escuchar sin interrumpir.",
                "Discutan cada acuerdo y anoten las propuestas.",
                "Resuman lo que dijo cada persona antes de decidir.",
                "Registren dos acuerdos y una frase que exprese el consenso del equipo.",
            ],
            "entrega": [
                "Entrega el registro de acuerdos y el resumen del consenso.",
            ],
        },
        "teacher": {
            "proposito": "Participa en una conversación de equipo, respeta turnos y resume acuerdos para llegar a un consenso.",
            "evidencia": "Dos acuerdos registrados y un resumen que integra las voces del equipo.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra frases para pedir la palabra y para resumir: 'Entiendo que propones...', '¿Podemos acordar que...?'."),
                ("Práctica en grupos (20 min).", "Los equipos discuten los tres acuerdos y registran el consenso."),
                ("Cierre (15 min).", "Cada equipo lee su resumen y el grupo verifica si refleja lo acordado."),
            ],
            "respuestas": [
                "Frases de turno: '¿Puedo agregar una idea?', 'De acuerdo, ¿y si...?'.",
                "Un acuerdo posible: cada integrante presenta una parte y usa una lámina.",
                "El resumen debe incluir las propuestas y la decisión final, no solo la opinión de quien escribe.",
            ],
            "criterios": [
                ["Respeta turnos", "Interrumpe constantemente.", "Participa sin escuchar.", "Pide la palabra y escucha.", "Facilita que otros participen."],
                ["Resume ideas", "No resume.", "Resume solo su opinión.", "Resume lo dicho por el equipo.", "Distingue propuestas y acuerdos."],
                ["Registra acuerdos", "No registra.", "Registra acuerdos vagos.", "Registra dos acuerdos claros.", "Verifica que el equipo acepte el resumen."],
            ],
        },
    },
    {
        "id": "com-oral-2-05",
        "grade": "2",
        "tarea": "Interpreta oralmente dos avisos y explica la intención de cada uno.",
        "evidencia": "Interpretación de la información, el tono y la intención de dos avisos.",
        "apoyo": "Dos avisos breves y una tabla de interpretación.",
        "student": {
            "reto": [
                "Lee o escucha estos avisos simulados.",
                "Aviso 1: 'Mañana no habrá biblioteca.'",
                "Aviso 2: 'Mañana cerramos la biblioteca para ordenar los libros; vuelve el jueves.'",
            ],
            "table": {
                "headers": ["Aviso", "Información", "Intención"],
                "rows": [["1", "No habrá atención", "Informar de forma breve"], ["2", "Cierre por orden y reapertura", "Informar, explicar y orientar"]],
            },
            "steps": [
                "Escucha o lee los dos avisos y anota la información que dan.",
                "Identifica el tono de cada aviso.",
                "Explica qué intención tiene cada uno y a quién ayuda.",
                "Comenta oralmente cuál de los dos avisos te resultaría más útil y por qué.",
            ],
            "entrega": [
                "Entrega la tabla y un comentario oral de tres frases.",
            ],
        },
        "teacher": {
            "proposito": "Interpreta la información, el tono y la intención de mensajes orales breves.",
            "evidencia": "Dos avisos interpretados con información, tono e intención.",
            "secuencia": [
                ("Modelado breve (10 min).", "Lee los dos avisos con tonos distintos y pregunta qué cambia en la comprensión."),
                ("Práctica en parejas (20 min).", "Cada pareja interpreta los avisos y prepara el comentario oral."),
                ("Cierre (15 min).", "Pide escuchar dos comentarios y comparar cuál explica mejor la intención."),
            ],
            "respuestas": [
                "El aviso 1 solo informa que no habrá biblioteca; el aviso 2 explica el motivo y cuándo vuelve.",
                "El aviso 2 orienta mejor al usuario porque indica qué hacer y cuándo regresar.",
                "La intención del aviso 2 es informar y evitar confusiones.",
            ],
            "criterios": [
                ["Interpreta la información", "No distingue la información.", "Confunde los avisos.", "Identifica qué dice cada aviso.", "Distingue información esencial y complementaria."],
                ["Reconoce el tono", "No reconoce el tono.", "Confunde tono e intención.", "Identifica el tono de cada aviso.", "Relaciona tono, palabras y efecto."],
                ["Explica la intención", "No explica.", "La explicación es vaga.", "Explica la intención de cada aviso.", "Argumenta cuál ayuda más al receptor."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # com-oral · 3.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "com-oral-3-01",
        "grade": "3",
        "tarea": "Organiza y participa en un panel sobre rutas seguras hacia la escuela.",
        "evidencia": "Roles asignados, dos ideas por panelista y una ronda de preguntas moderada.",
        "apoyo": "Tabla de roles y una pauta para preparar intervenciones.",
        "student": {
            "reto": [
                "Organicen un panel sobre rutas seguras hacia la escuela. Un moderador y dos panelistas presentan ideas. La situación es simulada.",
            ],
            "table": {
                "headers": ["Rol", "Función"],
                "rows": [["Moderador", "Presenta el tema, da turnos y cierra"], ["Panelista 1", "Presenta dos riesgos y una propuesta"], ["Panelista 2", "Presenta dos ventajas de una ruta segura"]],
            },
            "steps": [
                "Asignen los roles y definan cuánto tiempo hablará cada panelista.",
                "Cada panelista prepara dos ideas con un ejemplo o dato simulado.",
                "El moderador prepara preguntas para ordenar la conversación y cerrar.",
                "Realicen el panel y abran una ronda breve de preguntas del público.",
            ],
            "entrega": [
                "Entrega el guion del panel con roles, ideas y preguntas del público.",
            ],
        },
        "teacher": {
            "proposito": "Participa en un panel con roles definidos, presenta ideas sustentadas y modera una ronda de preguntas.",
            "evidencia": "Panel con roles, dos ideas por panelista y cierre del moderador.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra cómo un moderador presenta el tema y da la palabra. Ensaya una frase de cierre."),
                ("Práctica en grupos (20 min).", "Los grupos preparan roles e ideas; el moderador organiza las preguntas."),
                ("Cierre (15 min).", "Realizan el panel y el grupo evalúa claridad, turnos y uso de ejemplos."),
            ],
            "respuestas": [
                "El moderador puede iniciar: 'Buenos días. Hoy conversaremos sobre rutas seguras hacia la escuela.'",
                "Un panelista puede presentar el riesgo de cruzar una avenida sin semáforo y proponer usar la ruta iluminada.",
                "El cierre puede resumir dos ideas y agradecer la participación.",
            ],
            "criterios": [
                ["Asume su rol", "No cumple el rol.", "Interviene fuera de turno.", "Cumple la función asignada.", "Ayuda a que el panel fluya."],
                ["Presenta ideas", "No presenta ideas.", "Presenta ideas sin ejemplo.", "Presenta dos ideas con ejemplo.", "Relaciona las ideas con el tema y la audiencia."],
                ["Modera y cierra", "No hay moderación.", "El moderador no ordena los turnos.", "Da turnos y cierra el panel.", "Sintetiza las ideas y gestiona preguntas."],
            ],
        },
    },
    {
        "id": "com-oral-3-02",
        "grade": "3",
        "tarea": "Compara oralmente dos testimonios ficticios sobre una feria y explica sus diferencias.",
        "evidencia": "Comparación de coincidencias y diferencias, y explicación de los puntos de vista.",
        "apoyo": "Dos testimonios breves y una tabla de comparación.",
        "student": {
            "reto": [
                "Escucha o lee estos testimonios simulados sobre la misma feria.",
                "Ana: 'La feria fue tranquila; había espacio para caminar y conversar.'",
                "Beto: 'La feria estuvo llena; casi no se podía avanzar entre los puestos.'",
            ],
            "table": {
                "headers": ["Testimonio", "Punto de vista"],
                "rows": [["Ana", "Valora la tranquilidad y el espacio"], ["Beto", "Destaca la aglomeración"]],
            },
            "steps": [
                "Escucha los dos testimonios y anota qué hecho comparten.",
                "Distingue los datos de las valoraciones de cada persona.",
                "Compara las diferencias y explica a qué pueden deberse.",
                "Presenta oralmente la comparación en un minuto.",
            ],
            "entrega": [
                "Entrega la tabla y el guion de la comparación oral.",
            ],
        },
        "teacher": {
            "proposito": "Compara oralmente dos versiones de un hecho y explica cómo el punto de vista influye en la valoración.",
            "evidencia": "Coincidencias, diferencias y explicación de los puntos de vista.",
            "secuencia": [
                ("Modelado breve (10 min).", "Pregunta cómo una misma feria puede parecer tranquila o llena según la hora y el recorrido."),
                ("Práctica en parejas (20 min).", "Cada pareja compara los testimonios y prepara una intervención de un minuto."),
                ("Cierre (15 min).", "Pide escuchar dos comparaciones y evaluar si distinguen hechos de valoraciones."),
            ],
            "respuestas": [
                "Ambos hablan de la misma feria.",
                "Ana valora la tranquilidad; Beto destaca la aglomeración.",
                "Las diferencias pueden deberse a la hora, al recorrido o a la expectativa de cada persona.",
            ],
            "criterios": [
                ["Identifica coincidencias", "No encuentra el hecho común.", "Confunde testimonios.", "Identifica el hecho compartido.", "Distingue hecho y valoración."],
                ["Compara diferencias", "No compara.", "Menciona una sola diferencia.", "Contrasta las valoraciones.", "Explica posibles causas de la diferencia."],
                ["Presenta oralmente", "Lee sin claridad.", "No organiza la comparación.", "Presenta con orden y claridad.", "Usa conectores de contraste y cierra con una idea."],
            ],
        },
    },
    {
        "id": "com-oral-3-03",
        "grade": "3",
        "tarea": "Expone un problema de residuos en la escuela y responde preguntas del público.",
        "evidencia": "Exposición con problema, datos y propuesta; respuestas a dos preguntas.",
        "apoyo": "Esquema de exposición y una lista de preguntas posibles del público.",
        "student": {
            "reto": [
                "Expón un problema de residuos en la escuela y responde preguntas del público. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Parte", "Contenido"],
                "rows": [["Problema", "Residuos mezclados en el patio"], ["Datos", "Tres tachos sin separación"], ["Propuesta", "Separar plástico y papel con señalización"]],
            },
            "steps": [
                "Define el problema en una frase y presenta los datos disponibles.",
                "Explica una propuesta concreta y quiénes participarían.",
                "Anticipa dos preguntas del público y prepara respuestas breves.",
                "Expón en tres minutos y responde las preguntas con claridad.",
            ],
            "entrega": [
                "Entrega el esquema de la exposición y las respuestas a las preguntas.",
            ],
        },
        "teacher": {
            "proposito": "Expone un problema escolar con datos y propuesta, y responde preguntas del público.",
            "evidencia": "Exposición de tres minutos y respuestas pertinentes a dos preguntas.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra cómo responder una pregunta sin salirse del tema. Ensaya una respuesta breve."),
                ("Práctica en parejas (20 min).", "Una persona expone y la otra formula preguntas. Luego intercambian roles."),
                ("Cierre (15 min).", "Pide evaluar si las respuestas usaron los datos de la exposición."),
            ],
            "respuestas": [
                "Problema: los residuos se mezclan porque no hay tachos diferenciados.",
                "Propuesta: colocar tachos rotulados y explicar su uso en tutoría.",
                "Respuesta posible a '¿quién lo hará?': el aula organizadora con apoyo de la dirección.",
            ],
            "criterios": [
                ["Expone el problema", "No se entiende el problema.", "El problema es general.", "Presenta problema, datos y propuesta.", "Jerarquiza la información para el público."],
                ["Responde preguntas", "No responde.", "Responde fuera del tema.", "Responde con claridad y datos.", "Aclara dudas y reconoce límites."],
                ["Usa el tiempo", "Se excede o no alcanza.", "Lee todo el texto.", "Cumple el tiempo previsto.", "Ajusta el ritmo según el público."],
            ],
        },
    },
    {
        "id": "com-oral-3-04",
        "grade": "3",
        "tarea": "Debate sobre el horario de uso del patio, con argumentos y cierre de acuerdos.",
        "evidencia": "Dos argumentos propios, una respuesta al equipo contrario y un acuerdo posible.",
        "apoyo": "Tabla de posturas y una lista de frases para discrepar con respeto.",
        "student": {
            "reto": [
                "Debate sobre el horario de uso del patio. Un grupo propone turnos y otro propone uso libre. La situación es simulada.",
            ],
            "table": {
                "headers": ["Postura", "Argumento"],
                "rows": [["Turnos", "Permiten que todos usen el espacio"], ["Uso libre", "Respeta la elección de cada grupo"]],
            },
            "steps": [
                "Preparen dos argumentos para su postura y un ejemplo.",
                "Escuchen al equipo contrario y anoten una idea para responder.",
                "Respondan sin interrumpir y reconozcan un punto válido del otro equipo.",
                "Cierren proponiendo un acuerdo que combine ambas posturas.",
            ],
            "entrega": [
                "Entrega los argumentos, la respuesta al equipo contrario y el acuerdo propuesto.",
            ],
        },
        "teacher": {
            "proposito": "Debate con argumentos, escucha activa y disposición a construir un acuerdo.",
            "evidencia": "Dos argumentos, una respuesta respetuosa y un acuerdo posible.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra frases para discrepar: 'Entiendo tu punto, pero...', '¿Cómo responderías a...?'."),
                ("Práctica en grupos (20 min).", "Los grupos preparan argumentos y ensayan la respuesta al otro equipo."),
                ("Cierre (15 min).", "Realizan el debate y redactan un acuerdo que integre ambas posturas."),
            ],
            "respuestas": [
                "Argumento por turnos: un horario rotativo permite que todos los grados usen el patio.",
                "Argumento por uso libre: los estudiantes pueden elegir actividad y organizarse.",
                "Acuerdo posible: uso libre en la primera mitad del recreo y turnos para deportes en la segunda.",
            ],
            "criterios": [
                ["Argumenta", "No presenta argumentos.", "Repite una opinión sin apoyo.", "Presenta dos argumentos con ejemplo.", "Anticipa y responde objeciones."],
                ["Escucha y responde", "Interrumpe.", "Ignora al otro equipo.", "Escucha y responde con respeto.", "Reconoce un punto válido y lo integra."],
                ["Construye acuerdos", "No propone acuerdos.", "El acuerdo ignora una postura.", "Propone un acuerdo posible.", "El acuerdo combina criterios de ambas posturas."],
            ],
        },
    },
    {
        "id": "com-oral-3-05",
        "grade": "3",
        "tarea": "Realiza una entrevista oral con repreguntas y sintetiza la información en un minuto.",
        "evidencia": "Tres preguntas, dos repreguntas y una síntesis oral de las respuestas.",
        "apoyo": "Tabla de respuestas y repreguntas, y una pauta de síntesis.",
        "student": {
            "reto": [
                "Realiza una entrevista sobre la feria escolar y formula repreguntas a partir de las respuestas. La entrevista es simulada.",
            ],
            "table": {
                "headers": ["Respuesta", "Repregunta"],
                "rows": [["'La feria fue organizada por los estudiantes.'", "¿Qué decisiones tomaron ustedes?"], ["'Hubo muchos visitantes.'", "¿Qué actividad atrajo más público?"]],
            },
            "steps": [
                "Prepara tres preguntas abiertas sobre la organización de la feria.",
                "Escucha las respuestas y formula al menos dos repreguntas.",
                "Toma notas breves de las ideas principales.",
                "Sintetiza la entrevista en un minuto, sin copiar todas las respuestas.",
            ],
            "entrega": [
                "Entrega el guion, las repreguntas y la síntesis oral escrita.",
            ],
        },
        "teacher": {
            "proposito": "Entrevista, repregunta a partir de lo escuchado y sintetiza la información en una intervención breve.",
            "evidencia": "Tres preguntas, dos repreguntas pertinentes y una síntesis de un minuto.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra cómo una repregunta surge de una palabra de la respuesta. Da un ejemplo."),
                ("Práctica en parejas (20 min).", "Una persona entrevista y la otra responde; luego cambian roles y sintetizan."),
                ("Cierre (15 min).", "Pide escuchar dos síntesis y comprobar si conservan las ideas principales."),
            ],
            "respuestas": [
                "Una repregunta pertinente usa la respuesta: '¿Qué decisiones tomaron ustedes?'.",
                "La síntesis debe incluir quién organizó, qué actividad destacó y un dato relevante.",
                "No es necesario repetir todas las respuestas; se seleccionan las ideas principales.",
            ],
            "criterios": [
                ["Formula preguntas", "Las preguntas no se entienden.", "Las preguntas son cerradas.", "Formula tres preguntas abiertas.", "Las preguntas siguen una línea de indagación."],
                ["Repregunta", "No repregunta.", "La repregunta no se relaciona.", "Formula dos repreguntas pertinentes.", "La repregunta profundiza y aclara."],
                ["Sintetiza", "Repite todo sin sintetizar.", "Omite ideas principales.", "Sintetiza en un minuto.", "Jerarquiza y conserva el sentido de la entrevista."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # com-oral · 4.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "com-oral-4-01",
        "grade": "4",
        "tarea": "Prepara y realiza una entrevista radial simulada sobre participación comunitaria.",
        "evidencia": "Guion radial con apertura, tres preguntas, repreguntas y cierre.",
        "apoyo": "Tabla de momentos y una pauta para calcular el tiempo en voz alta.",
        "student": {
            "reto": [
                "Prepara una entrevista radial simulada sobre participación comunitaria. La persona entrevistada puede ser representada por un compañero.",
            ],
            "table": {
                "headers": ["Momento", "Contenido"],
                "rows": [["Apertura", "Saludo, presentación del tema y del invitado"], ["Preguntas", "Tres preguntas abiertas y una repregunta"], ["Cierre", "Síntesis y agradecimiento"]],
            },
            "steps": [
                "Define el tema y el rol del invitado simulado.",
                "Escribe una apertura breve que presente el tema y al invitado.",
                "Prepara tres preguntas abiertas y una repregunta.",
                "Ensayar la entrevista en voz alta y ajustar el tiempo a tres minutos.",
            ],
            "entrega": [
                "Entrega el guion radial con tiempos y la repregunta destacada.",
            ],
        },
        "teacher": {
            "proposito": "Planifica y realiza una entrevista radial breve, con apertura, preguntas y cierre.",
            "evidencia": "Guion con apertura, tres preguntas, repregunta y cierre en tres minutos.",
            "secuencia": [
                ("Modelado breve (10 min).", "Escucha una apertura radial y pide identificar saludo, tema e invitado. Cronometra."),
                ("Práctica en parejas (20 min).", "Cada pareja ensaya la entrevista y ajusta preguntas para cumplir el tiempo."),
                ("Cierre (15 min).", "Pide realizar una entrevista frente al grupo y evaluar claridad y cierre."),
            ],
            "respuestas": [
                "Apertura posible: 'Buenos días. Hoy conversamos sobre la participación comunitaria con un dirigente simulado.'",
                "Preguntas posibles: ¿cómo empezó a participar?, ¿qué logros recuerda?, ¿qué retos enfrentan?",
                "Cierre posible: 'Gracias por compartir su experiencia. Invitamos a la audiencia a participar.'",
            ],
            "criterios": [
                ["Prepara la apertura", "No presenta el tema.", "La apertura es confusa.", "Presenta tema e invitado.", "La apertura genera interés y sitúa al oyente."],
                ["Formula preguntas", "No formula preguntas claras.", "Las preguntas son cerradas.", "Formula tres preguntas abiertas.", "Las preguntas siguen una progresión."],
                ["Cierra y ajusta tiempo", "No hay cierre.", "Se excede del tiempo.", "Cierra con síntesis y agradecimiento.", "Ajusta el ritmo sin perder información."],
            ],
        },
    },
    {
        "id": "com-oral-4-02",
        "grade": "4",
        "tarea": "Modera una conversación sobre el uso compartido del agua, dando turnos y resumiendo.",
        "evidencia": "Apertura, al menos tres turnos, una síntesis y un cierre.",
        "apoyo": "Tabla de fases y una lista de frases para moderar.",
        "student": {
            "reto": [
                "Modera una conversación sobre el uso compartido del agua. Los participantes tienen opiniones distintas. La situación es simulada.",
            ],
            "table": {
                "headers": ["Fase", "Acción"],
                "rows": [["Apertura", "Presentar el tema y las reglas"], ["Turnos", "Dar la palabra y evitar interrupciones"], ["Síntesis", "Resumir las ideas principales"], ["Cierre", "Agradecer y señalar acuerdos"]],
            },
            "steps": [
                "Presenta el tema y establece una regla de respeto y turnos.",
                "Da la palabra a cada participante y formula una pregunta para profundizar.",
                "Resume las ideas principales sin tomar partido.",
                "Cierra señalando acuerdos o desacuerdos y agradece la participación.",
            ],
            "entrega": [
                "Entrega el guion de moderación con las frases usadas y la síntesis.",
            ],
        },
        "teacher": {
            "proposito": "Modera una conversación, gestiona turnos y sintetiza posturas sin imponer la propia.",
            "evidencia": "Moderación con apertura, tres turnos, síntesis y cierre.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra frases para dar la palabra y para sintetizar. Pregunta qué hace un moderador cuando dos personas hablan a la vez."),
                ("Práctica en grupos (20 min).", "Un estudiante modera, otros participan y el resto observa el manejo de turnos."),
                ("Cierre (15 min).", "Pide evaluar la moderación con tres criterios: turnos, síntesis y neutralidad."),
            ],
            "respuestas": [
                "Apertura posible: 'Hoy conversaremos sobre el uso del agua. Pedimos respeto y turnos de un minuto.'",
                "Síntesis posible: 'Hay acuerdo en cuidar el agua; las diferencias están en cómo distribuir el uso.'",
                "El moderador no debe imponer su opinión; debe ordenar y resumir.",
            ],
            "criterios": [
                ["Abre la conversación", "No presenta el tema.", "No establece reglas.", "Presenta tema y reglas.", "Motiva la participación y aclara el objetivo."],
                ["Gestiona turnos", "No da turnos.", "Permite interrupciones.", "Da turnos y pide respeto.", "Equilibra la participación y profundiza."],
                ["Sintetiza y cierra", "No resume.", "Resume solo una postura.", "Resume ideas principales y cierra.", "Distingue acuerdos y desacuerdos."],
            ],
        },
    },
    {
        "id": "com-oral-4-03",
        "grade": "4",
        "tarea": "Verifica oralmente un rumor escolar inventado y explica el proceso de verificación.",
        "evidencia": "Rumor identificado, dos fuentes consultadas y explicación oral del proceso.",
        "apoyo": "Tabla de verificación y una lista de fuentes posibles.",
        "student": {
            "reto": [
                "Escuchaste el rumor de que 'se cerrará la biblioteca'. Verifícalo y explica oralmente qué hiciste para comprobarlo. La situación es simulada.",
            ],
            "table": {
                "headers": ["Afirmación", "Cómo verificarla"],
                "rows": [["Se cerrará la biblioteca", "Preguntar a la dirección o revisar un comunicado"], ["El cierre es definitivo", "Confirmar la fecha y el motivo"]],
            },
            "steps": [
                "Identifica el rumor y quién lo difundió.",
                "Consulta dos fuentes confiables: una persona responsable y un comunicado.",
                "Compara la información y determina si el rumor es verdadero, falso o incompleto.",
                "Explica oralmente el proceso y la conclusión en un minuto.",
            ],
            "entrega": [
                "Entrega la tabla de verificación y el guion de la explicación oral.",
            ],
        },
        "teacher": {
            "proposito": "Verifica un rumor con fuentes confiables y explica oralmente el proceso y la conclusión.",
            "evidencia": "Dos fuentes consultadas y explicación clara de la verificación.",
            "secuencia": [
                ("Modelado breve (10 min).", "Pregunta qué fuente sería más confiable para confirmar un cierre y por qué."),
                ("Práctica en parejas (20 min).", "Cada pareja simula la consulta a dos fuentes y redacta la explicación."),
                ("Cierre (15 min).", "Pide explicar el proceso y evaluar si la conclusión se sostiene con las fuentes."),
            ],
            "respuestas": [
                "El rumor puede verificarse con la dirección y con un comunicado oficial.",
                "Si las fuentes no coinciden, la conclusión debe señalar la información faltante.",
                "La explicación debe indicar qué se consultó, qué se encontró y qué se concluye.",
            ],
            "criterios": [
                ["Identifica el rumor", "No identifica la afirmación.", "Confunde rumor y hecho.", "Identifica el rumor y su alcance.", "Distingue lo confirmado de lo supuesto."],
                ["Consulta fuentes", "No consulta fuentes.", "Consulta una fuente no confiable.", "Consulta dos fuentes pertinentes.", "Contrasta y explica la elección de fuentes."],
                ["Explica el proceso", "No explica.", "Explica solo la conclusión.", "Explica fuentes, pasos y conclusión.", "Reconoce límites de la verificación."],
            ],
        },
    },
    {
        "id": "com-oral-4-04",
        "grade": "4",
        "tarea": "Contrasta oralmente dos discursos de campaña ficticios y evalúa sus promesas.",
        "evidencia": "Promesas, evidencias y tono de cada discurso, con una valoración argumentada.",
        "apoyo": "Dos discursos breves y una tabla de contraste.",
        "student": {
            "reto": [
                "Escucha o lee estos discursos simulados de campaña escolar.",
                "Discurso A: 'Si me eligen, habrá más libros y horarios ampliados. Confíen en mí.'",
                "Discurso B: 'Propongo reparar la biblioteca con un presupuesto de S/ 300 y abrir dos tardes por semana.'",
            ],
            "table": {
                "headers": ["Discurso", "Promesa", "Evidencia"],
                "rows": [["A", "Más libros y horarios ampliados", "No presenta datos"], ["B", "Reparación y dos tardes", "Presupuesto y horario"]],
            },
            "steps": [
                "Anota las promesas de cada discurso.",
                "Identifica qué evidencia o dato acompaña cada promesa.",
                "Compara el tono y el tipo de apoyo que ofrece cada candidato.",
                "Presenta oralmente una valoración y explica qué discurso te parece más creíble.",
            ],
            "entrega": [
                "Entrega la tabla y el guion de la valoración oral.",
            ],
        },
        "teacher": {
            "proposito": "Contrasta discursos de campaña y evalúa la credibilidad de sus promesas según la evidencia.",
            "evidencia": "Promesas y evidencias comparadas, y valoración argumentada.",
            "secuencia": [
                ("Modelado breve (10 min).", "Pregunta qué hace creíble una promesa: un dato, un plazo, un responsable."),
                ("Práctica en parejas (20 min).", "Cada pareja compara los discursos y prepara una valoración de un minuto."),
                ("Cierre (15 min).", "Pide escuchar dos valoraciones y comprobar si usan la evidencia de los discursos."),
            ],
            "respuestas": [
                "El discurso A promete más libros y horarios ampliados, pero no indica cómo lo hará.",
                "El discurso B presenta un presupuesto y un horario concreto.",
                "El discurso B es más creíble porque su promesa incluye datos verificables.",
                "Una valoración completa reconoce que el discurso B también necesita explicar de dónde saldrá el presupuesto.",
            ],
            "criterios": [
                ["Identifica promesas", "No identifica promesas.", "Confunde promesa y evidencia.", "Anota las promesas de ambos discursos.", "Distingue promesa, medio y plazo."],
                ["Compara evidencias", "No compara.", "Menciona un solo discurso.", "Contrasta la evidencia de ambos.", "Evalúa la fuerza de cada evidencia."],
                ["Valora oralmente", "No valora.", "Valora por simpatía.", "Argumenta cuál es más creíble.", "Reconoce límites de su valoración."],
            ],
        },
    },
    {
        "id": "com-oral-4-05",
        "grade": "4",
        "tarea": "Presenta una propuesta técnica breve y responde preguntas no anticipadas.",
        "evidencia": "Presentación con datos, propuesta y respuestas claras a dos preguntas imprevistas.",
        "apoyo": "Esquema de presentación y una lista de preguntas difíciles posibles.",
        "student": {
            "reto": [
                "Presenta una propuesta técnica breve para mejorar la iluminación del aula y responde preguntas no anticipadas. Los datos son simulados.",
            ],
            "table": {
                "headers": ["Parte", "Contenido"],
                "rows": [["Problema", "Zonas del aula con poca luz"], ["Datos", "Cuatro luminarias y seis recomendadas"], ["Propuesta", "Instalar dos luminarias y evaluar el cambio"]],
            },
            "steps": [
                "Presenta el problema y los datos en un minuto.",
                "Explica la propuesta y su costo estimado.",
                "Prepara respuestas para dos preguntas difíciles.",
                "Responde las preguntas con claridad y reconoce lo que aún no sabes.",
            ],
            "entrega": [
                "Entrega el esquema y las respuestas a las preguntas imprevistas.",
            ],
        },
        "teacher": {
            "proposito": "Presenta una propuesta técnica breve y responde preguntas no anticipadas con claridad y honestidad.",
            "evidencia": "Presentación con problema, datos y propuesta; respuestas pertinentes a dos preguntas.",
            "secuencia": [
                ("Modelado breve (10 min).", "Formula una pregunta difícil y muestra cómo responder sin inventar datos: 'No lo sé aún, lo verificaría con...'."),
                ("Práctica en parejas (20 min).", "Una persona presenta y la otra formula preguntas imprevistas. Luego cambian roles."),
                ("Cierre (15 min).", "Pide evaluar claridad, uso de datos y honestidad al responder."),
            ],
            "respuestas": [
                "Problema: algunas zonas del aula quedan en sombra con cuatro luminarias.",
                "Propuesta: instalar dos luminarias adicionales con un costo estimado de S/ 240.",
                "Respuesta posible a una pregunta difícil: 'No tengo el dato exacto; lo consultaría con mantenimiento antes de decidir.'",
            ],
            "criterios": [
                ["Presenta la propuesta", "No se entiende la propuesta.", "Faltan datos o problema.", "Presenta problema, datos y propuesta.", "Jerarquiza y ajusta el mensaje al público."],
                ["Responde preguntas", "No responde.", "Invents datos.", "Responde con claridad y honestidad.", "Aclara, ejemplifica y reconoce límites."],
                ["Gestiona la presión", "Se bloquea o se molesta.", "Evade todas las preguntas.", "Mantiene la calma y responde.", "Convierte la pregunta en una oportunidad para precisar."],
            ],
        },
    },
    # ------------------------------------------------------------------
    # com-oral · 5.º de secundaria
    # ------------------------------------------------------------------
    {
        "id": "com-oral-5-01",
        "grade": "5",
        "tarea": "Participa en un foro deliberativo sobre el acceso a materiales impresos.",
        "evidencia": "Postura argumentada, respuesta a otra posición y acuerdos del foro.",
        "apoyo": "Tabla de posiciones y una pauta para deliberar.",
        "student": {
            "reto": [
                "Participa en un foro sobre el acceso a materiales impresos. Las posiciones son: comprar más libros, digitalizar textos y compartir materiales entre aulas. La situación es simulada.",
            ],
            "table": {
                "headers": ["Posición", "Argumento"],
                "rows": [["Comprar más libros", "Amplía la disponibilidad física"], ["Digitalizar", "Reduce costos y facilita el acceso"], ["Compartir entre aulas", "Optimiza lo que ya existe"]],
            },
            "steps": [
                "Elige una posición y prepara dos argumentos con un ejemplo.",
                "Escucha las otras posiciones y anota un punto que puedas retomar.",
                "Interviene respetando turnos y responde a una objeción.",
                "Ayuda a formular un acuerdo que combine dos posiciones.",
            ],
            "entrega": [
                "Entrega los argumentos, la respuesta a una objeción y el acuerdo del foro.",
            ],
        },
        "teacher": {
            "proposito": "Delibera sobre un problema de acceso a materiales, argumenta y contribuye a construir acuerdos.",
            "evidencia": "Dos argumentos, respuesta a una objeción y un acuerdo compartido.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra cómo retomar lo dicho por otra persona: 'Coincido en... y agrego...'."),
                ("Práctica en grupos (20 min).", "Los grupos preparan posiciones y ensayan la deliberación con turnos."),
                ("Cierre (15 min).", "El grupo formula un acuerdo y evalúa si integra más de una posición."),
            ],
            "respuestas": [
                "Argumento por compra de libros: tener textos físicos permite leer sin conexión.",
                "Argumento por digitalización: un mismo archivo puede usarse en varias aulas.",
                "Acuerdo posible: digitalizar materiales de consulta y comprar libros para préstamo.",
            ],
            "criterios": [
                ["Argumenta su postura", "No presenta argumentos.", "Repite una opinión.", "Presenta dos argumentos con ejemplo.", "Anticipa objeciones y las responde."],
                ["Escucha y retoma", "No escucha.", "Ignora las otras posiciones.", "Retoma un punto de otra posición.", "Integra ideas para enriquecer la deliberación."],
                ["Construye acuerdos", "No aporta al acuerdo.", "El acuerdo ignora otras posiciones.", "Ayuda a formular un acuerdo.", "El acuerdo combina criterios y es viable."],
            ],
        },
    },
    {
        "id": "com-oral-5-02",
        "grade": "5",
        "tarea": "Presenta una propuesta estudiantil ante una audiencia simulada y responde preguntas.",
        "evidencia": "Presentación con problema, propuesta y presupuesto; respuestas a dos preguntas.",
        "apoyo": "Esquema de audiencia y una lista de preguntas posibles.",
        "student": {
            "reto": [
                "Presenta una propuesta estudiantil ante una audiencia simulada, por ejemplo, la dirección de la escuela. Los datos son inventados.",
            ],
            "table": {
                "headers": ["Sección", "Contenido"],
                "rows": [["Problema", "Falta de espacios de lectura"], ["Propuesta", "Acondicionar un rincón de lectura"], ["Presupuesto", "S/ 150 para estantes y almohadas"]],
            },
            "steps": [
                "Presenta el problema con una observación y un dato.",
                "Explica la propuesta y el presupuesto de forma clara.",
                "Anticipa dos preguntas de la audiencia y prepara respuestas.",
                "Cierra con una solicitud concreta y agradece.",
            ],
            "entrega": [
                "Entrega el esquema, el presupuesto y las respuestas a las preguntas.",
            ],
        },
        "teacher": {
            "proposito": "Presenta una propuesta a una audiencia y la sustenta con datos, presupuesto y respuestas claras.",
            "evidencia": "Presentación con problema, propuesta, presupuesto y respuestas pertinentes.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra cómo cerrar con una solicitud concreta. Pregunta qué información necesita una audiencia para decidir."),
                ("Práctica en parejas (20 min).", "Una persona presenta y la otra actúa como audiencia con dos preguntas."),
                ("Cierre (15 min).", "Pide evaluar claridad, viabilidad y trato respetuoso con la audiencia."),
            ],
            "respuestas": [
                "Problema: no hay un espacio cómodo para leer en el aula.",
                "Propuesta: acondicionar un rincón con estantes y almohadas por S/ 150.",
                "Cierre posible: 'Solicitamos autorización y apoyo para implementar el rincón este mes.'",
            ],
            "criterios": [
                ["Presenta el problema", "No se entiende el problema.", "El problema es general.", "Presenta problema y dato.", "El problema conecta con la audiencia."],
                ["Sustenta la propuesta", "No presenta propuesta.", "Falta presupuesto o viabilidad.", "Presenta propuesta y presupuesto.", "Justifica la viabilidad con datos."],
                ["Responde y cierra", "No responde preguntas.", "Responde de forma evasiva.", "Responde y cierra con una solicitud.", "Ajusta la respuesta según la audiencia."],
            ],
        },
    },
    {
        "id": "com-oral-5-03",
        "grade": "5",
        "tarea": "Analiza oralmente una falacia en una campaña inventada y la refuta.",
        "evidencia": "Falacia identificada, explicación del error y refutación oral.",
        "apoyo": "Fragmento de campaña y una tabla de falacias frecuentes.",
        "student": {
            "reto": [
                "Analiza oralmente esta campaña simulada: 'Si no votas por nosotros, no te importa la escuela. Todos los estudiantes comprometidos ya nos apoyan.'",
            ],
            "table": {
                "headers": ["Afirmación", "Falacia"],
                "rows": [["Si no votas por nosotros, no te importa la escuela", "Falso dilema"], ["Todos los estudiantes comprometidos ya nos apoyan", "Generalización y presión social"]],
            },
            "steps": [
                "Identifica la conclusión que la campaña quiere imponer.",
                "Señala la frase que reduce las opciones a dos extremos.",
                "Explica por qué el razonamiento es engañoso.",
                "Refuta oralmente con un contraejemplo y propone un argumento más justo.",
            ],
            "entrega": [
                "Entrega el análisis y el guion de la refutación oral.",
            ],
        },
        "teacher": {
            "proposito": "Analiza una falacia y la refuta oralmente con argumentos y contraejemplos.",
            "evidencia": "Falacia nombrada, error explicado y refutación oral pertinente.",
            "secuencia": [
                ("Modelado breve (10 min).", "Presenta un falso dilema y pregunta qué tercera opción deja fuera."),
                ("Práctica en parejas (20 min).", "Cada pareja analiza la campaña y prepara una refutación de un minuto."),
                ("Cierre (15 min).", "Pide escuchar dos refutaciones y evaluar si responden al argumento sin atacar a las personas."),
            ],
            "respuestas": [
                "La campaña concluye que se debe votar por ella para importarle la escuela.",
                "El falso dilema está en 'si no votas por nosotros, no te importa la escuela'.",
                "Se puede apoyar la escuela sin votar por esa campaña; la afirmación generaliza y presiona.",
                "Refutación posible: 'Me importa la escuela y aun así puedo tener otras propuestas; una cosa no elimina la otra.'",
            ],
            "criterios": [
                ["Identifica la falacia", "No identifica el problema.", "Confunde falacia y opinión.", "Nombra el falso dilema y la generalización.", "Distingue varias falacias en el texto."],
                ["Explica el error", "No explica.", "La explicación es vaga.", "Explica por qué el razonamiento engaña.", "Muestra qué opciones deja fuera."],
                ["Refuta oralmente", "No refuta.", "Ataca a las personas.", "Refuta con un contraejemplo.", "Refuta y propone un argumento más justo."],
            ],
        },
    },
    {
        "id": "com-oral-5-04",
        "grade": "5",
        "tarea": "Llega a un consenso argumentado sobre una actividad comunitaria.",
        "evidencia": "Opciones comparadas, argumentos escuchados y un acuerdo registrado.",
        "apoyo": "Tabla de opciones con ventajas y desventajas, y una pauta de consenso.",
        "student": {
            "reto": [
                "El grupo debe elegir una actividad comunitaria: feria, limpieza o campaña de lectura. La situación es simulada.",
            ],
            "table": {
                "headers": ["Opción", "Ventaja", "Desventaja"],
                "rows": [["Feria", "Convoca a muchas personas", "Requiere más organización"], ["Limpieza", "Mejora el espacio", "Puede faltar participación"], ["Campaña de lectura", "Fortalece hábitos", "Menos visible a corto plazo"]],
            },
            "steps": [
                "Presenta la opción que prefieres con dos razones.",
                "Escucha las ventajas y desventajas de las otras opciones.",
                "Compara las opciones con un criterio común, por ejemplo, participación o impacto.",
                "Registra el acuerdo y explica por qué el grupo lo eligió.",
            ],
            "entrega": [
                "Entrega la tabla comparativa y el acuerdo con su justificación.",
            ],
        },
        "teacher": {
            "proposito": "Argumenta, escucha y construye un consenso sobre una actividad comunitaria.",
            "evidencia": "Opciones comparadas y acuerdo registrado con justificación.",
            "secuencia": [
                ("Modelado breve (10 min).", "Muestra cómo comparar opciones con un criterio común. Pregunta qué hace que un acuerdo sea justo."),
                ("Práctica en grupos (20 min).", "Cada grupo presenta su opción, escucha y busca un acuerdo."),
                ("Cierre (15 min).", "Pide leer el acuerdo y verificar si todos pueden explicarlo."),
            ],
            "respuestas": [
                "Un criterio posible es la participación: la feria convoca a más personas, pero exige más organización.",
                "La limpieza tiene impacto visible, aunque puede depender de pocos voluntarios.",
                "El acuerdo debe indicar la opción elegida, las razones y una responsabilidad concreta.",
            ],
            "criterios": [
                ["Argumenta su opción", "No presenta razones.", "Presenta una razón débil.", "Presenta dos razones pertinentes.", "Relaciona su opción con criterios comunes."],
                ["Escucha y compara", "No escucha.", "Ignora las otras opciones.", "Compara ventajas y desventajas.", "Usa un criterio común para comparar."],
                ["Registra el consenso", "No hay acuerdo.", "El acuerdo no se justifica.", "Registra el acuerdo y su justificación.", "Verifica que el acuerdo sea comprensible para todos."],
            ],
        },
    },
    {
        "id": "com-oral-5-05",
        "grade": "5",
        "tarea": "Evalúa un podcast escolar simulado y ofrece retroalimentación oral.",
        "evidencia": "Evaluación de claridad, evidencia y tono, y dos sugerencias de mejora.",
        "apoyo": "Pauta de evaluación y una tabla de criterios.",
        "student": {
            "reto": [
                "Escucha un podcast escolar simulado sobre hábitos de lectura y evalúa su claridad, el uso de evidencia y el tono.",
            ],
            "table": {
                "headers": ["Criterio", "Pregunta para evaluar"],
                "rows": [["Claridad", "¿Se entiende el mensaje principal?"], ["Evidencia", "¿Usa datos o ejemplos?"], ["Tono", "¿Es adecuado para la audiencia?"]],
            },
            "steps": [
                "Escucha el podcast y anota el mensaje principal.",
                "Evalúa cada criterio con una escala de uno a tres.",
                "Señala una fortaleza y una debilidad con ejemplos del audio.",
                "Ofrece oralmente dos sugerencias concretas de mejora.",
            ],
            "entrega": [
                "Entrega la pauta de evaluación y el guion de la retroalimentación.",
            ],
        },
        "teacher": {
            "proposito": "Evalúa un podcast con criterios y ofrece retroalimentación oral específica y respetuosa.",
            "evidencia": "Evaluación de tres criterios y dos sugerencias concretas.",
            "secuencia": [
                ("Modelado breve (10 min).", "Escucha un fragmento y muestra cómo dar una sugerencia específica en lugar de 'estuvo bien'."),
                ("Práctica en parejas (20 min).", "Cada pareja evalúa el podcast y prepara la retroalimentación."),
                ("Cierre (15 min).", "Pide compartir sugerencias y evaluar si son claras y aplicables."),
            ],
            "respuestas": [
                "El mensaje principal puede ser la importancia de leer todos los días.",
                "La evidencia puede ser un dato o un testimonio incluido en el podcast.",
                "Una sugerencia posible: 'Agreguen un ejemplo concreto para que el dato se entienda mejor.'",
            ],
            "criterios": [
                ["Evalúa la claridad", "No identifica el mensaje.", "El mensaje es confuso.", "Identifica el mensaje principal.", "Explica qué ayuda o dificulta la claridad."],
                ["Evalúa la evidencia", "No menciona evidencia.", "Confunde opinión con evidencia.", "Señala datos o ejemplos del podcast.", "Evalúa si la evidencia sostiene el mensaje."],
                ["Da retroalimentación", "No da sugerencias.", "Las sugerencias son generales.", "Ofrece dos sugerencias concretas.", "Las sugerencias son respetuosas y aplicables."],
            ],
        },
    },
]
