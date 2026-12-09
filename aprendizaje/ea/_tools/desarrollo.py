"""Apoyos para materiales de EA y elaboración de actividades con casos propios."""

import json
from dataclasses import dataclass
from pathlib import Path
import re


@dataclass(frozen=True)
class Perfil:
    idea: str
    ejemplo: str
    procedimiento: str
    producto: str
    error: str


PERFILES = {
    'mat-cantidad': Perfil(
        'Para comparar cantidades, expresa las medidas en la misma unidad y anota qué representa cada número.',
        'Si hay 0,8 kg y 350 g, escribe 800 g y 350 g. Juntos son 1 150 g. Una estimación de un poco más de un kilogramo ayuda a revisar el resultado.',
        'Distingue los datos, sus unidades y la cantidad que se busca. Escribe las operaciones antes de ejecutarlas y verifica con una estimación o con la operación inversa.',
        'Modelo numérico con unidades, operaciones comprobadas y una respuesta interpretada en la situación.',
        'Si aparece un resultado imposible, vuelve a la unidad común y a qué cantidad funciona como base. Pide que la persona explique qué representa el signo o el factor que escribió.'),
    'mat-regularidad': Perfil(
        'Una regla debe reproducir los datos conocidos y aclarar para qué valores tiene sentido.',
        'Una mesa de trabajo inicia con 5 tarjetas y recibe 2 por turno. Tras n turnos hay 5 + 2n. Con n = 0 hay 5. La diferencia entre dos turnos consecutivos es 2.',
        'Organiza los datos en una tabla o esquema. Relaciona el cambio o la condición con una expresión. Comprueba al menos dos valores y explica dónde deja de aplicar.',
        'Tabla o representación, expresión comprobada y conclusión ligada al dominio de la situación.',
        'Si se propone una regla a partir de un solo dato, prueba el caso inicial y otro punto. Distingue el valor inicial del incremento y la condición de igualdad del resultado.'),
    'mat-forma': Perfil(
        'Un croquis útil conserva relaciones geométricas y declara sus unidades, su escala y su orientación.',
        'Si 1 cm representa 3 m, un tramo de 4 cm indica 12 m. Si se duplican ambos lados de un rectángulo en el dibujo, el área dibujada se multiplica por cuatro.',
        'Dibuja las formas o tramos antes de calcular. Rotula medidas y marca qué relaciones usas. Comprueba una longitud, un área o un ajuste en el dibujo.',
        'Representación rotulada, procedimiento geométrico argumentado y comprobación de medidas.',
        'Cuando se usa escala de longitud para un área o volumen, marca una unidad de cada tipo y reconstruye qué factores se multiplican. Vuelve al croquis para controlar medidas.'),
    'mat-datos': Perfil(
        'Una tabla o un modelo de azar permite justificar una decisión si conserva la unidad y la base de comparación.',
        'Se observaron 2 resultados de interés en 8 intentos y 4 en 20. Las frecuencias relativas son 25 % y 20 %. Un conteo mayor puede representar una proporción menor.',
        'Aclara qué cuenta como observación o resultado posible. Organiza los datos, compara con la medida adecuada y escribe qué afirma tu evidencia y qué falta confirmar.',
        'Representación adecuada, comparación reproducible y conclusión con el alcance indicado.',
        'Ante una comparación basada solo en los conteos, solicita los denominadores. Si se confunden resultados del ensayo con probabilidades del modelo, pide identificar el origen de cada cifra.'),
    'com-lectura': Perfil(
        'Localizar una frase y explicar lo que esa frase permite deducir son operaciones diferentes.',
        'Un aviso dice «El préstamo termina al recreo». Si alguien llega después, se puede inferir que ese aviso no garantiza un préstamo. No se puede inferir que la biblioteca estará cerrada.',
        'Marca la información explícita, vincula dos pistas y explica qué interpretación permiten. Separa las afirmaciones propias del texto y las tuyas.',
        'Interpretación que recupera pistas y distingue evidencia, inferencia y límite.',
        'Si se inventa información o se copia una frase sin interpretación, pregunta qué dato del texto apoya exactamente la respuesta y cuál quedaría por confirmar.'),
    'com-escritura': Perfil(
        'Una revisión clara comprueba si el texto permite al destinatario entender qué ocurre y qué necesita hacer.',
        '«Nos vemos luego» deja una duda. «El martes, después del recreo, reúne a tu equipo en la mesa de materiales» indica cuándo, dónde y para qué actuar.',
        'Define quién leerá tu texto y con qué propósito. Haz un borrador, revisa un punto de contenido y otro de redacción y registra los cambios.',
        'Texto adecuado a su destinatario y dos cambios de revisión justificados.',
        'Antes de corregir tildes, verifica con un lector si el propósito se entiende. Pide una reformulación que mantenga los hechos y aclare el punto ambiguo.'),
    'com-oral': Perfil(
        'Hablar con claridad también implica escuchar qué entendió la otra persona y corregir un tramo.',
        '«Ve allí» puede generar duda. «Sal del aula, gira junto a la mesa y detente en la puerta» aporta referencias que quien escucha puede repetir.',
        'Organiza las ideas en un inicio, una secuencia y un cierre. Ensaya el mensaje, escucha una reformulación y cambia una frase si hace falta.',
        'Intervención oral organizada, escucha verificable y ajuste tras la retroalimentación.',
        'Si la presentación suena memorizada pero el oyente no puede actuar, detén la ronda y solicita que el oyente indique qué instrucción recibió. Repite solo la parte ambigua.'),
    'cyt-indaga': Perfil(
        'Una comparación es comprobable cuando se identifica qué cambia, qué se mide y qué condiciones se mantienen.',
        'Para comparar cuánto líquido absorben dos telas, corta piezas de la misma área, sumérgelas durante el mismo tiempo y mide cuánto aumenta su masa. Si cambias el área, introduce un segundo factor que tendrías que controlar.',
        'Escribe una pregunta que se pueda probar. Ordena los datos o diseña el registro con unidades. Contrasta el resultado con una predicción y señala una mejora del diseño.',
        'Pregunta comprobable, diseño o registro de ensayos, conclusión basada en resultados y una limitación.',
        'Si se cambian dos factores al mismo tiempo, usa un esquema con una columna para la variable que cambia y otra para los controles. Haz que justifiquen cada control.'),
    'cyt-explica': Perfil(
        'Una explicación científica conecta una evidencia con un mecanismo, y dice dónde podría fallar el modelo.',
        'Una superficie fría reúne gotas del aire. En el modelo, el vapor pierde energía al enfriarse y puede pasar a líquido. El vaso no necesita perder agua para que haya gotas afuera.',
        'Dibuja el fenómeno antes y después. Relaciona cada cambio con una propiedad, interacción o proceso. Revisa si otra explicación también podría ajustarse a los datos.',
        'Modelo o esquema con mecanismo explicado, evidencias localizables y alcance argumentado.',
        'Si la afirmación solo repite el resultado, pregunta qué ocurre entre las dos observaciones. Solicita una flecha rotulada o una cadena de dos pasos con una evidencia para cada vínculo.'),
    'cyt-disena': Perfil(
        'Un prototipo se evalúa con un requisito y una medida concreta, bajo condiciones que permitan comparar.',
        '«Que el soporte funcione» es amplio. «Sostiene la misma tarjeta durante 20 segundos sin volcar» permite probar dos diseños y anotar diferencias.',
        'Anota necesidad, restricciones y requisitos. Boceta alternativas, describe una prueba comparable y registra el resultado o la verificación que harías. Propón un ajuste.',
        'Croquis identificable, criterios de prueba, resultados o protocolo replicable y propuesta de mejora.',
        'Ante un prototipo atractivo pero sin prueba, pide fijar antes la unidad, el umbral y las condiciones. Evita validar una instalación real a partir de una maqueta.'),
    'social-historia': Perfil(
        'Citar una fuente implica distinguir el documento, la fecha que aporta y aquello que permite afirmar.',
        'Una invitación de 2004 indica cuándo se anunció una ceremonia. Un acta posterior puede confirmar si se realizó. Las dos fuentes cumplen funciones distintas.',
        'Identifica las fuentes del caso y qué información aporta cada una. Relaciona fechas, cambios o perspectivas y sustenta una interpretación con una prueba adicional que buscarías.',
        'Organizador temporal o de fuentes que distingue evidencias, interpretación, alcance y dato faltante.',
        'Si se confunden la fecha del documento y la del hecho, marca ambas en colores o columnas distintas. Pregunta qué documento podría confirmar el evento.'),
    'social-ambiente': Perfil(
        'Una decisión sobre el espacio se justifica con ubicación, actores y criterios explícitos.',
        'Un trayecto de 100 m puede tomar más tiempo que otro de 120 m si el primero tiene un cruce sin acceso. Dibuja, anota la barrera y compara según el objetivo del recorrido.',
        'Ubica elementos y actores en un croquis o matriz. Compara dos alternativas con el mismo criterio y explica qué información de campo permitiría revisar tu decisión.',
        'Croquis o matriz rotulada, comparación bajo criterios comunes y decisión con límite explícito.',
        'Si se lee un croquis como si fuera un mapa oficial, pide señalar propósito, escala y cobertura. Revisa que el criterio elegido coincida con el problema.'),
    'social-economia': Perfil(
        'La alternativa más conveniente depende del objetivo, el costo completo y la restricción de presupuesto o tiempo.',
        'Una oferta de 20 más 6 de envío cuesta 26. Si otra cuesta 24 con envío incluido, es menor en desembolso. También pueden importar devolución y plazo.',
        'Identifica los actores, montos y restricciones. Compara las alternativas con el mismo costo o indicador. Explica la decisión y qué supuesto podría cambiarla.',
        'Registro de alternativas con costos o efectos completos y decisión sustentada en las condiciones del caso.',
        'Si se compara solo el número destacado de una oferta, haz que identifiquen importe base, cargos y total. Solicita un escenario en que el orden de preferencia cambie.'),
    'ingles-oral': Perfil(
        'Listen for the key detail, say it in your own words and check that your partner understood.',
        '“The meeting starts at ten.” “Do you mean ten in the morning?” “Yes, at ten.” The second speaker checks a detail instead of guessing.',
        'Escucha o dramatiza el caso. Usa una indicación, pregunta o respuesta en inglés con información concreta. Pide a tu pareja repetir una idea y ajusta tu turno.',
        'Intercambio oral en inglés con un detalle recuperado, una intervención comprensible y una aclaración.',
        'Distingue un error de pronunciación que impide comprender de uno que no cambia el sentido. Modela una repregunta y haz que el estudiante intente de nuevo con su propio mensaje.'),
    'ingles-lectura': Perfil(
        'Read the whole sentence before deciding what an English word or phrase means in context.',
        '“Open to all, except during the show.” The word “except” changes the rule. You can underline it and restate the information with your own words.',
        'Subraya las palabras del texto que permiten responder. Explica el dato o la inferencia con una cita breve en inglés y di si se refiere a todo el público o solo al caso.',
        'Respuesta con una pista textual en inglés, interpretación y límite cuando corresponda.',
        'Si se traduce palabra por palabra y se pierde una condición, marca el conector o expresión de excepción. Pide una paráfrasis breve antes de volver a la pregunta.'),
    'ingles-escritura': Perfil(
        'A useful English message tells a reader what to know or do, using a tone that fits the situation.',
        '“Bring a notebook to Room B by ten.” The action, place and time are clear. “Please bring a notebook…” adds a polite tone without changing the instruction.',
        'Escribe en inglés para el destinatario del caso. Revisa que tenga el propósito, los datos que necesita y expresiones adecuadas. Corrige una frase y justifica el cambio.',
        'Texto en inglés para el propósito del caso y una revisión comprobable de contenido y claridad.',
        'Si se pierde un dato al corregir el idioma, compara versión y consigna. Pide que un lector ubique acción, situación y registro antes de corregir cuestiones gramaticales.'),
    'fisica-motricidad': Perfil(
        'El control del movimiento se observa en apoyos, dirección y ritmo, con variantes accesibles.',
        'Si una pausa cuesta al cerrar los pies, prueba una base más ancha o una opción sentada. Observa si logras señalar el rumbo con más control en la segunda prueba.',
        'Ensaya la secuencia con espacio despejado y una variante cómoda. Cambia un apoyo, señal o ritmo y anota qué observas entre ambas ejecuciones.',
        'Demostración adaptada y observación concreta de un ajuste de control, ritmo u orientación.',
        'Si se evalúa por velocidad, vuelve al criterio de control y a las variantes acordadas. Permite representar o dirigir una secuencia cuando sea la mejor adaptación.'),
    'fisica-salud': Perfil(
        'Un ajuste saludable se decide de acuerdo con las condiciones, el espacio y las señales que la persona reconoce.',
        'En una pausa, una persona elige mover brazos sentada y otra caminar suave. Ambas pueden comprobar si la pausa les permitió retomar su actividad cómodamente.',
        'Describe la situación y el criterio de autocuidado que quieres observar. Propón dos opciones accesibles y deja claro cuándo se pausaría o cambiaría la actividad.',
        'Plan o bitácora con opción de adaptación, señal observable y criterio de revisión.',
        'Evita prescribir cantidades o intensidades uniformes. Pregunta qué ajuste es viable en ese espacio y cuándo se solicitaría apoyo del docente.'),
    'fisica-sociomotriz': Perfil(
        'Un juego cooperativo puede evaluarse por participación y seguridad, además de puntos.',
        'Si el mismo jugador recibe todos los pases, prueba una regla de tres receptores diferentes. Cuenta cuántos roles cambiaron sin aumentar el contacto.',
        'Acuerden roles, señales y una regla de participación. Prueben una ronda con control de espacio y una segunda con un cambio. Expliquen qué mejoró o qué sigue en conflicto.',
        'Regla probada, registro de roles o turnos y explicación del efecto de una modificación.',
        'Si ganar reemplaza la finalidad de cooperación, ofrece dos indicadores al equipo: un logro del juego y uno de participación. Pide justificar una regla con ambos.'),
    'ept-proyecto': Perfil(
        'Una propuesta de valor responde a una necesidad de alguien y se verifica con una prueba acordada.',
        'Si 2 de 3 lectores ven el título pero no el código, agranda el código y repite con la misma distancia. Comparar requiere conservar condiciones y anotar cambios.',
        'Define a quién sirve el proyecto. Compara dos opciones, distribuye responsabilidades y describe una prueba o consulta que permita mejorar el producto o servicio.',
        'Propuesta o prototipo, registro de prueba o costos y mejora argumentada con evidencia.',
        'Si se elige una idea solo por gusto, devuelve la pregunta al usuario y al indicador de utilidad. Registra un antes y un después, aunque la segunda versión no mejore.'),
    'arte-aprecia': Perfil(
        'Una apreciación crítica separa el rasgo observado, el contexto presentado y la interpretación que propones.',
        '«Se repiten líneas rectas» describe. «Las líneas hacen que la mirada avance» interpreta un efecto. Una segunda persona puede señalar otra lectura y sustentarla con un detalle.',
        'Describe dos rasgos perceptibles. Relaciónalos con el contexto del caso y compara una interpretación alternativa. Cita un detalle que apoye cada conclusión.',
        'Comentario con descripción, interpretación fundada y consideración de otra perspectiva.',
        'Si se atribuye un significado cultural sin evidencia, separa lo que muestra la pieza de lo que afirma la fuente. Pide una hipótesis condicional y otra lectura posible.'),
    'arte-crea': Perfil(
        'Crear incluye probar una decisión artística, observar su efecto y registrar por qué la conservas o cambias.',
        'Un foco claro puede lograrse colocando un elemento oscuro sobre fondo claro. Si una persona ve primero otra parte, ajusta tamaño o posición y repite la observación.',
        'Realiza dos ensayos cambiando un recurso expresivo. Elige uno, explica su relación con la intención y pide un comentario concreto que te permita revisarlo.',
        'Producto artístico y nota de proceso con comparación entre pruebas y una decisión argumentada.',
        'Si la evidencia es solo el producto final, recupera un boceto o ensayo. Pregunta qué decisión se probaría de otra manera y cómo afectaría la lectura del público.'),
    'dpcc-identidad': Perfil(
        'Una decisión de cuidado distingue lo que sentimos, las opciones que tenemos y cómo pueden afectar a otras personas.',
        'Un personaje se molesta por perder un turno. Puede pedir una pausa y consultar luego qué ocurrió. La emoción informa una necesidad y no obliga a actuar de inmediato.',
        'Trabaja solo con el caso ficticio. Distingue situación, influencia y opciones. Sustenta una decisión y explica cómo respetaría límites o derechos.',
        'Análisis de un caso con opciones, consecuencias y una decisión razonada y respetuosa.',
        'Si se juzga a la persona, pide describir la acción y su efecto. Mantén el análisis en personajes ficticios y da una opción escrita para participar sin exponer experiencias.'),
    'dpcc-convive': Perfil(
        'Un acuerdo democrático organiza necesidades, turnos y formas de revisión, además de contar votos.',
        'Una mayoría elige un horario, pero dos personas solo pueden participar en otro. Antes de aprobar, se puede ofrecer un turno alternativo y prever cómo se revisará el acuerdo.',
        'Identifica necesidades distintas. Delibera o compara dos propuestas con criterios explícitos. Formula una decisión, un responsable y una manera de revisar su cumplimiento.',
        'Acuerdo o propuesta sustentada en necesidades, derechos, criterios y un mecanismo de revisión.',
        'Si una regla excluye a quien no estuvo presente, pide identificar quién pierde la oportunidad de participar. Ensaya una excepción o canal de devolución con un caso ficticio.'),
    'religion-identidad': Perfil(
        'Un diálogo sobre convicciones distingue lo que dice el relato, cómo se interpreta y qué acción respeta la dignidad.',
        'En un texto una persona invita y deja que la otra elija. Se puede interpretar como un gesto de acogida. Escuchar otra lectura no exige compartir las mismas convicciones.',
        'Localiza una acción o frase de la fuente. Explica una interpretación y escucha una perspectiva diferente. Sustenta una respuesta que reconozca dignidad y libertad.',
        'Interpretación apoyada en el texto, comparación respetuosa y decisión argumentada.',
        'Si se evalúa adhesión a una creencia, vuelve al propósito curricular de comprender, argumentar y dialogar. Permite usar respuestas escritas sobre el caso ficticio.'),
    'religion-encuentro': Perfil(
        'Una reflexión sobre el servicio se vuelve concreta cuando identifica a quién ayuda, qué acción realiza y cómo le da continuidad.',
        'Compartir un folleto es una ayuda. Preguntar si la persona pudo seguir con la lectura permite comprobar su utilidad y modificar el apoyo si tuvo otra necesidad.',
        'Relaciona la enseñanza o situación con tres acciones posibles. Indica quién, cuándo y cómo comprobaría la continuidad del cuidado. Ajusta una acción según otra perspectiva.',
        'Propuesta de servicio con roles, continuidad verificable y reflexión que la vincula con lo estudiado.',
        'Si el compromiso es impreciso, pide especificar una acción pequeña y una comprobación. Evalúa la coherencia y el respeto y ofrece alternativas según el contexto.'),
}


GUIA_GRADO = {
    '1': 'Empieza con el ejemplo y completa una primera parte con apoyo. Después explica con tus palabras una decisión.',
    '2': 'Relaciona el ejemplo con el caso. Compara dos respuestas o procedimientos y explica qué criterio usaste.',
    '3': 'Elige una representación, una fuente o una estrategia. Justifica tu elección y registra una condición que limita tu conclusión.',
    '4': 'Contrasta tu respuesta con una alternativa y comprueba si cambia al modificar un dato o supuesto.',
    '5': 'Formula una decisión sustentada, reconoce un límite y especifica una prueba o evidencia que podría hacerte revisarla.',
}

EJEMPLOS_POR_GRADO = {
    'mat-cantidad': {
        '2': 'Un precio de S/ 80 baja 10 % y queda en S/ 72. Si baja otro 10 %, el nuevo descuento es S/ 7,20: el segundo cálculo parte de 72, no de 80.',
        '3': 'Un fondo ficticio de S/ 300 crece 1 % mensual simple. Cada mes suma S/ 3 y en cuatro meses alcanza S/ 312. Cambiar de meses a años exige conservar la unidad de la tasa.',
        '4': 'Un ahorro ficticio de 200 con 2 % por periodo resulta en 208 con interés simple después de dos periodos. Con interés compuesto resulta en 208,08 porque el segundo interés se calcula sobre 204.',
        '5': 'Dos propuestas ficticias cuestan 209 y 204 antes de gastos. Si la segunda añade 7, cuesta 211 y cambia la preferencia. Escribe qué gasto debería no superar para seguir siendo más económica.',
    },
    'mat-regularidad': {
        '2': 'Un plan cuesta 3x y otro 4 + x. Igualando se obtiene x = 2 y ambos cuestan 6. Para x = 1 conviene el primero y para x = 3 el segundo.',
        '3': 'Una tabla 2, 5, 10, 17 tiene diferencias 3, 5 y 7. El cambio de las diferencias es constante. El modelo n² + 1 reproduce los cuatro términos si n empieza en 1.',
        '4': 'Dos rectángulos de perímetro 20 tienen lados 3 y 7, o 5 y 5. Sus áreas son 21 y 25. El modelo x(10 − x) permite comprobar dónde está el máximo.',
        '5': 'Un modelo ajusta 8, 11 y 14 y predice 17 para un cuarto dato. Si el dato reservado es 19, el error de predicción es 2. La identidad del error ayuda a comparar, pero un solo dato no valida el modelo.',
    },
    'mat-forma': {
        '2': 'Una caja de 2 × 3 × 4 cm ocupa 24 cm³. Una semejante con todas las aristas dobles ocupa 192 cm³, ocho veces más. El área de una cara aumenta cuatro veces.',
        '3': 'Una vara de 1 m proyecta 0,8 m de sombra. Si un objeto tiene sombra de 4 m en las mismas condiciones, el modelo de triángulos semejantes le asigna 5 m de altura.',
        '4': 'Un tramo de modelo sube 2 m en 8 m horizontales. Su pendiente es 25 % y el ángulo se obtiene de tan θ = 2/8. La distancia inclinada no es el denominador de esa razón.',
        '5': 'En una cuadrícula, de A(1, 1) a B(4, 5) hay 5 unidades por Pitágoras. Una ruta permitida solo por ejes recorre 7. Una recomendación debe declarar la restricción aplicada.',
    },
    'mat-datos': {
        '2': 'Duraciones 4, 6, 6 y 12 min: media 7 y mediana 6. Si 12 cambia a 20, la mediana sigue en 6 y la media sube a 9. La elección depende de qué quieres comunicar.',
        '3': 'En cuatro lanzamientos un resultado apareció tres veces. En 40 apareció 21 veces. Las frecuencias 0,75 y 0,525 pueden variar aunque el mismo modelo teórico asigne 0,5.',
        '4': 'Dos listas tienen mediana 5: 4, 5, 5, 6 y 1, 4, 6, 9. Sus rangos son 2 y 8. El centro coincide, pero una decisión sobre regularidad necesita dispersión.',
        '5': 'Con cinco fichas, dos verdes, la probabilidad de sacar dos verdes es (2/5)(1/4) sin devolución y (2/5)(2/5) con devolución. La condición del primer resultado modifica la probabilidad siguiente.',
    },
    'com-oral': {
        '2': '«¿Qué ocurrió?» abre una entrevista. Si responden «cambiamos de mesa», la repregunta «¿por qué la cambiaron?» demuestra que escuchaste y aclara la causa.',
        '3': 'En un panel, una voz dice «se redujo la espera» y otra aclara «solo en la primera ronda». Una síntesis oral precisa conserva el dato y la condición añadida.',
        '4': 'Si una entrevista insiste en «todos están de acuerdo», pide evidencia de quiénes hablaron y resume también la objeción. Así separas la intención de convencer de lo que se comprobó.',
        '5': 'En un foro, reformula una postura antes de responder. «Entiendo que priorizas el acceso. Mi objeción es el horario, porque…» distingue coincidencia, controversia y evidencia.',
    },
    'com-lectura': {
        '2': 'Un aviso dice «se recibe papel por la mañana» y otro «por la tarde se recibe cartón». Las dos condiciones pueden coexistir. Comparar exige mirar material y horario a la vez.',
        '3': 'Un relato describe mucha gente y un registro cuenta 18 asistentes de la primera hora. Se puede contrastar percepción y recuento. El número no refuta lo sucedido en otras horas.',
        '4': 'Un afiche promete «la mejor asistencia» y la tabla solo muestra 12 visitantes sin valor anterior. La palabra «mejor» requiere una comparación que el dato no ofrece.',
        '5': 'Dos argumentos justifican una medida con experiencias distintas. Formula la afirmación de cada uno, verifica qué evidencia presenta y determina qué prueba distinguiría sus supuestos.',
    },
    'com-escritura': {
        '2': 'Antes de cerrar una solicitud, verifica petición, razón y despedida. «Solicitamos abrir la sala a las diez porque el ensayo empieza a las once» permite responder de forma concreta.',
        '3': 'Un párrafo propone ampliar un turno y cita un conteo de espera. En revisión, añade a qué grupo corresponde el conteo y cómo apoya la propuesta, sin extenderlo a toda la escuela.',
        '4': 'Un editorial presenta una razón a favor y una objeción. La respuesta a la objeción debe aportar una condición o evidencia, no limitarse a repetir la tesis inicial.',
        '5': 'En un informe de dos fuentes discrepantes, distingue método y periodo de cada una. Al revisar, señala qué conclusión se mantiene y cuál queda condicionada por los datos.',
    },
}

APOYO_DOCENTE = {
    '1': 'Modela solo el primer paso con otro dato. Deja que las parejas nombren lo que harían después y retira el apoyo al comprobar la entrega.',
    '2': 'Ofrece dos formas de organizar el trabajo. Pide que elijan, comparen una respuesta y hagan una comprobación individual al final.',
    '3': 'Solicita elegir recursos antes de resolver. Pide un registro breve de la decisión y presenta un contraejemplo si falta una condición.',
    '4': 'Propón una revisión entre equipos con criterios compartidos. Haz que comprueben qué ocurre al modificar una condición o supuesto.',
    '5': 'Da tiempo de trabajo autónomo y una segunda lectura crítica. Pide justificar un límite y decidir qué evidencia obtendrían para validar o revisar la propuesta.',
}

TRANSFERENCIAS = (
    'Identifica una condición que se mantuvo. Explica qué tendrías que revisar si esa condición cambiara.',
    'Intercambia el trabajo con otra persona. Pídele reproducir un paso clave y mejora una parte que no se entienda bien.',
    'Presenta una segunda forma de representar tu respuesta y explica qué detalle se ve mejor en cada forma.',
    'Ensaya un ajuste pequeño. Escribe un indicador que te permita decidir si el ajuste mejora el resultado.',
    'Formula una decisión para un caso parecido y describe una situación en la que tendrías que tomar otra decisión.',
)

# El registro hace explícito qué evidencia se espera de cada competencia.
REGISTROS = {
    'mat-cantidad': ('Datos y unidades', 'Operación o estimación', 'Comprobación y significado'),
    'mat-regularidad': ('Valor inicial o condición', 'Regla o modelo', 'Dos verificaciones y alcance'),
    'mat-forma': ('Esquema y escala', 'Relación geométrica', 'Medida y verificación'),
    'mat-datos': ('Unidad de observación', 'Representación y comparación', 'Conclusión y límite'),
    'com-lectura': ('Fragmento que encontré', 'Qué puedo deducir', 'Qué no establece el texto'),
    'com-escritura': ('Destinatario y propósito', 'Versión de una frase clave', 'Qué revisé y por qué'),
    'com-oral': ('Ideas en orden', 'Lo que entendió quien me escuchó', 'Aclaración que hice'),
    'cyt-indaga': ('Pregunta y variables', 'Resultado con unidad', 'Conclusión y mejora'),
    'cyt-explica': ('Observación o dato', 'Mecanismo que lo explica', 'Límite o prueba alternativa'),
    'cyt-disena': ('Requisito del diseño', 'Cómo lo pondré a prueba', 'Resultado previsto o medido y ajuste'),
    'social-historia': ('Fuente, fecha y dato', 'Hecho e interpretación', 'Evidencia que falta'),
    'social-ambiente': ('Ubicación y actores', 'Criterio de comparación', 'Propuesta y validación'),
    'social-economia': ('Monto, actor y restricción', 'Alternativas comparadas', 'Decisión y supuesto'),
    'ingles-oral': ('Key information', 'My question or response', 'One clarification'),
    'ingles-lectura': ('Words from the text', 'Meaning in my own words', 'Evidence or limit'),
    'ingles-escritura': ('Reader and purpose', 'A key sentence from my draft', 'What I changed'),
    'fisica-motricidad': ('Variante elegida', 'Qué observé en el primer ensayo', 'Ajuste y efecto'),
    'fisica-salud': ('Condición de la práctica', 'Opción y señal para ajustar', 'Qué observaré para revisar'),
    'fisica-sociomotriz': ('Rol y regla', 'Registro de la primera ronda', 'Cambio y resultado'),
    'ept-proyecto': ('Necesidad y persona usuaria', 'Prueba o cálculo de la propuesta', 'Mejora y razón'),
    'arte-aprecia': ('Rasgo que percibo', 'Lectura con evidencia', 'Otra lectura posible'),
    'arte-crea': ('Intención expresiva', 'Diferencia entre ensayos', 'Decisión y efecto en el público'),
    'dpcc-identidad': ('Situación e influencia', 'Opciones y efectos', 'Decisión y razón'),
    'dpcc-convive': ('Necesidades que debo considerar', 'Acuerdo y criterios', 'Responsable y revisión'),
    'religion-identidad': ('Detalle de la fuente', 'Interpretación', 'Respuesta que respeta la dignidad'),
    'religion-encuentro': ('Enseñanza o valor', 'Acción y responsable', 'Comprobación del servicio'),
}

TABLAS_PARA_COMPLETAR = {
    'mat-regularidad-2-01', 'mat-regularidad-2-02', 'mat-regularidad-2-03', 'mat-regularidad-2-05',
    'mat-regularidad-3-02', 'mat-regularidad-4-02', 'mat-regularidad-4-03', 'mat-regularidad-4-04',
    'mat-regularidad-4-05', 'mat-regularidad-5-01', 'mat-regularidad-5-02', 'mat-regularidad-5-03',
    'mat-regularidad-5-04', 'mat-regularidad-5-05', 'mat-cantidad-2-02', 'mat-cantidad-3-03',
}

EJEMPLOS_DE_CIENCIA = (
    (r'ecosistemas|redes? tróficas?|red alimentaria|biodiversidad',
     'En una parcela simulada se ocupan 20 celdas. Tras una perturbación quedan 12 y más tarde 18. La pérdida inicial es de 8 y la recuperación de 6. Para comparar dos parcelas se mide con el mismo método y durante el mismo intervalo.'),
    (r'energía|calor|enfriamiento|aislamiento|térmico',
     'Un modelo recibe 20 J y transfiere 6 J a la zona útil. Los otros 14 J pasan a otros lugares o formas de energía. El balance solo es válido si se define qué entra y qué sale del sistema.'),
    (r'péndulo|oscilación|tono|resonancia',
     'Si diez oscilaciones tardan 8 s, el periodo medio es 0,8 s. Contar varias oscilaciones evita que el tiempo de reacción represente una parte grande de la medición.'),
    (r'suelo|sedimento|escorrentía|erosión|ladera',
     'Una bandeja recibe 100 mL y deja 4 g de sedimento en un filtro. Otra deja 8 g. Si el flujo inicial era igual, la masa del depósito sirve para comparar arrastre, no para medir la composición de todo el suelo.'),
    (r'luz|reflector|sombra|linterna|ilumina',
     'En una prueba, dos montajes iluminan la misma cuadrícula. Si una lámpara está más cerca, el resultado no se debe solo al material. Marca la distancia y repite su posición.'),
)


def _perfil(aid):
    return PERFILES[aid.rsplit('-', 2)[0]]


def construir_casos(ruta):
    return json.loads(Path(ruta).read_text(encoding='utf-8'))


def desarrollar_caso(aid, meta, caso):
    """Convierte una situación y su orientación esperada en dos recursos de aula."""
    perfil = _perfil(aid)
    group = aid.rsplit('-', 2)[0]
    grade = meta['grade']
    indicadores = REGISTROS[group]
    primer_criterio = re.split(r'(?<=[.!?])\s+', caso['respuesta'], maxsplit=1)[0]
    return {
        'id': aid,
        'grade': grade,
        'tarea': caso['situacion'],
        'evidencia': perfil.producto,
        'apoyo': GUIA_GRADO[grade],
        'student': {
            'reto': [caso['situacion']],
            'steps': [perfil.procedimiento,
                      f'Para ordenar tu trabajo, identifica {indicadores[0].lower()} y registra {indicadores[1].lower()}.',
                      'Comprueba que cada dato, observación o afirmación se pueda localizar en el caso o en tu registro.'],
            'entrega': [perfil.producto],
        },
        'teacher': {
            'proposito': meta['desempeno'],
            'evidencia': perfil.producto,
            'secuencia': [
                ('Inicio · 10 min', 'Presenta el caso y pregunta qué información hace falta usar. Demuestra el enfoque con el ejemplo de la ficha.'),
                ('Desarrollo · 25 min', APOYO_DOCENTE[grade]),
                ('Cierre · 10 min', 'Pide una respuesta sustentada y una comprobación. Compara con la solución comentada o con los criterios de una respuesta abierta.'),
            ],
            'respuestas': [caso['respuesta']],
            'criterios': [
                [indicadores[0], 'Responde sin localizar datos o rasgos del caso.', 'Ubica parte de la información con apoyo.',
                 'Selecciona información pertinente y explica su procedencia.', 'Contrasta la información y explica qué falta confirmar.'],
                [indicadores[1], 'No relaciona pasos con el propósito.', 'Resuelve una parte con apoyo.',
                 'Aplica el procedimiento y deja un registro que se puede revisar.', 'Compara alternativas y mejora el procedimiento con evidencia.'],
                [indicadores[2], 'Presenta una conclusión sin sustento.', 'Menciona una evidencia aislada.',
                 primer_criterio, 'Justifica el alcance de su respuesta y propone una comprobación adicional.'],
            ],
        },
    }


def ampliar(c):
    """Agrega apoyo antes de la tarea y una revisión posterior, para ambos formatos."""
    perfil = _perfil(c['id'])
    slot = int(c['id'].rsplit('-', 1)[-1])
    group = c['id'].rsplit('-', 2)[0]
    ejemplo = EJEMPLOS_POR_GRADO.get(group, {}).get(c['grade'], perfil.ejemplo)
    if group.startswith('cyt-'):
        titulo = c['title'].casefold()
        ejemplo = next((texto for patron, texto in EJEMPLOS_DE_CIENCIA if re.search(patron, titulo)), ejemplo)
    c['student']['orientacion'] = [perfil.idea, ejemplo, GUIA_GRADO[c['grade']]]
    c['student']['transferencia'] = [TRANSFERENCIAS[slot - 1]]
    primer, segundo, tercero = REGISTROS[group]
    c['student']['autoverificacion'] = [
        f'Ordena tu respuesta con estas tres anotaciones: {primer.lower()}, {segundo.lower()} y {tercero.lower()}.',
        '¿Puedo localizar en mi trabajo la comprobación o la evidencia que respalda mi respuesta?',
    ]
    c['teacher']['orientacion'] = [perfil.idea, ejemplo]
    c['teacher']['retroalimentacion'] = [perfil.error, APOYO_DOCENTE[c['grade']],
        'Antes de cerrar, solicita que indiquen una evidencia de su avance y una mejora concreta. Usa la rúbrica para acordar el siguiente paso.']
    if c['id'] in TABLAS_PARA_COMPLETAR:
        for row in c['student']['table']['rows']:
            if row[0] != 'Datos':
                row[2:] = ['…'] * (len(row) - 2)
    return c
