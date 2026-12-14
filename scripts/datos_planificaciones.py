# -*- coding: utf-8 -*-
"""
Datos editables de las 24 planificaciones de clase.

Cada entrada de PLANES se transforma en un README.md mediante
scripts/generar_planificaciones.py.

Reglas:
- Los temas no se repiten.
- Las destrezas pueden repetirse, pero siempre se copian literalmente
  desde DESTREZAS.
- Cada plan está pensado para dos períodos de 40 minutos.
"""

META = {
    "institucion": "UNIDAD EDUCATIVA “CRISTO REY”",
    "universidad": "UNIVERSIDAD TÉCNICA DE MANABÍ",
    "carrera": "Pedagogía de las ciencias experimentales de la Matemática y Física",
    "docente": "Lic. Allyson Campoverde Gaona",
    "anio_lectivo": "2026",
    "periodos": "Dos periodos de 40 minutos",
}

# ---------------------------------------------------------------------------
# Destrezas, criterios e indicadores (texto literal del currículo priorizado)
# ---------------------------------------------------------------------------

DESTREZAS = {
    "CN.F.5.1.1": {
        "texto": (
            "CN.F.5.1.1. Determinar la posición y el desplazamiento de un objeto "
            "(considerado puntual) que se mueve, a lo largo de una trayectoria "
            "rectilínea, en un sistema de referencia establecida y sistematizar "
            "información relacionada al cambio de posición en función del tiempo, "
            "como resultado de la observación de movimiento de un objeto y el empleo "
            "de tablas y gráficas."
        ),
        "criterio": (
            "CE.CN.F.5.1. Obtener las magnitudes cinemáticas (posición, velocidad, "
            "velocidad media e instantánea, aceleración, aceleración media e "
            "instantánea y desplazamiento) de un objeto que se mueve a lo largo de "
            "una trayectoria rectilínea del Movimiento Rectilíneo Uniforme, según "
            "corresponda, elaborando tablas y gráficas en un sistema de referencia "
            "establecido."
        ),
        "indicador": (
            "Determina magnitudes cinemáticas escalares como: posición, "
            "desplazamiento, rapidez en el MRU, a partir de tablas y gráficas. "
            "(I.1., I.2.) I.CN.F.5.1.1."
        ),
    },
    "CN.F.5.1.12": {
        "texto": (
            "CN.F.5.1.12. Analizar gráficamente que, en el caso particular de que la "
            "trayectoria sea un círculo, la aceleración normal se llama aceleración "
            "central (centrípeta) y determinar que en el movimiento circular solo se "
            "necesita el ángulo (medido en radianes) entre la posición del objeto y "
            "una dirección de referencia, mediante el análisis gráfico de un punto "
            "situado en un objeto que gira alrededor de un eje."
        ),
        "criterio": (
            "CE.CN.F.5.3. Determina mediante representaciones gráficas de un punto "
            "situado en un objeto, que gira alrededor de un eje, las características "
            "y las relaciones entre las cuatro magnitudes de la cinemática del "
            "movimiento circular (posición angular, velocidad angular, aceleración "
            "angular y tiempo) con sus análogas en el MRU y el MCU."
        ),
        "indicador": (
            "Determina las magnitudes cinemáticas del movimiento circular uniforme y "
            "explica las características del mismo considerando las aceleraciones "
            "normal y centrípeta, a base de un objeto que gira en torno a un eje. "
            "I.CN.F.5.3.1."
        ),
    },
    "CN.F.5.1.16": {
        "texto": (
            "CN.F.5.1.16. Indagar los estudios de Aristóteles, Galileo y Newton, para "
            "comparar sus experiencias frente a las razones por las que se mueven los "
            "objetos, y despejar ideas preconcebidas sobre este fenómeno, con la "
            "finalidad de conceptualizar la primera ley de Newton (ley de la inercia) "
            "y determinar por medio de la experimentación que no se produce "
            "aceleración cuando las fuerzas están en equilibrio, por lo que un objeto "
            "continúa moviéndose con rapidez constante o permanece en reposo (primera "
            "ley de Newton o principio de inercia de Galileo)."
        ),
        "criterio": (
            "CE.CN.F.5.4. Elabora diagramas de cuerpo libre y resuelve problemas para "
            "reconocer los sistemas inerciales y los no inerciales, la vinculación de "
            "la masa del objeto con su velocidad, el principio de conservación de la "
            "cantidad de movimiento lineal, aplicando las leyes de Newton (con sus "
            "limitaciones de aplicación) y determinando el centro de masa para un "
            "sistema simple de dos cuerpos."
        ),
        "indicador": (
            "Elabora diagramas de cuerpo libre, resuelve problemas y reconoce sistemas "
            "inerciales y no inerciales, aplicando las leyes de Newton, cuando el "
            "objeto es mucho mayor que una partícula elemental y se mueve a "
            "velocidades inferiores a la de la luz. I.CN.F.5.4.1."
        ),
    },
    "CN.F.5.1.17": {
        "texto": (
            "CN.F.5.1.17. Explicar la segunda ley de Newton, mediante la relación "
            "entre las magnitudes: aceleración y fuerza que actúan sobre un objeto y "
            "su masa, mediante experimentaciones formales o no formales."
        ),
        "criterio": (
            "CE.CN.F.5.4. Elabora diagramas de cuerpo libre y resuelve problemas para "
            "reconocer los sistemas inerciales y los no inerciales, la vinculación de "
            "la masa del objeto con su velocidad, el principio de conservación de la "
            "cantidad de movimiento lineal, aplicando las leyes de Newton (con sus "
            "limitaciones de aplicación) y determinando el centro de masa para un "
            "sistema simple de dos cuerpos."
        ),
        "indicador": (
            "Elabora diagramas de cuerpo libre, resuelve problemas y reconoce sistemas "
            "inerciales y no inerciales, aplicando las leyes de Newton, cuando el "
            "objeto es mucho mayor que una partícula elemental y se mueve a "
            "velocidades inferiores a la de la luz. I.CN.F.5.4.1."
        ),
    },
    "CN.F.5.1.19": {
        "texto": (
            "CN.F.5.1.19. Reconocer sistemas inerciales y no inerciales a través de la "
            "observación de videos y análisis de situaciones cotidianas, y elaborar "
            "diagramas de cuerpo libre para conceptualizar las leyes de Newton, "
            "resolver problemas de aplicación."
        ),
        "criterio": (
            "CE.CN.F.5.4. Elabora diagramas de cuerpo libre y resuelve problemas para "
            "reconocer los sistemas inerciales y los no inerciales, la vinculación de "
            "la masa del objeto con su velocidad, el principio de conservación de la "
            "cantidad de movimiento lineal, aplicando las leyes de Newton (con sus "
            "limitaciones de aplicación) y determinando el centro de masa para un "
            "sistema simple de dos cuerpos."
        ),
        "indicador": (
            "Elabora diagramas de cuerpo libre, resuelve problemas y reconoce sistemas "
            "inerciales y no inerciales, aplicando las leyes de Newton. "
            "(I.2., I.4.) I.CN.F.5.4.1."
        ),
    },
    "CN.F.5.4.2": {
        "texto": (
            "CN.F.5.4.2. Establecer la ley de gravitación universal de Newton y su "
            "explicación del sistema copernicano y de las leyes de Kepler, para "
            "comprender el aporte de la misión geodésica francesa en el Ecuador, con "
            "el apoyo profesional de Don Pedro Vicente Maldonado en la confirmación de "
            "la ley de gravitación, identificando el problema de acción a distancia "
            "que plantea la ley de gravitación newtoniana y su explicación a través "
            "del concepto de campo gravitacional."
        ),
        "criterio": (
            "CE.CN.F.5.17. Argumenta las tres leyes de Kepler y la ley de gravitación "
            "universal de Newton (a partir de las observaciones de Tycho Brahe al "
            "planeta Marte y el concepto de campo gravitacional), y las semejanzas y "
            "diferencias entre el movimiento de la Luna y los satélites artificiales "
            "(mediante el uso de simuladores)."
        ),
        "indicador": (
            "Argumenta las tres leyes de Kepler y la ley de gravitación universal de "
            "Newton. (Ref.I.CN.F.5.17.1.) (I.2.)"
        ),
    },
    "M.4.1.33": {
        "texto": (
            "M.4.1.33. Reconocer y calcular productos notables e identificar factores "
            "de expresiones algebraicas."
        ),
        "criterio": (
            "CE.M.4.2. Emplea las relaciones de orden, las propiedades algebraicas de "
            "las operaciones en R y expresiones algebraicas, para afrontar "
            "inecuaciones, ecuaciones y sistemas de inecuaciones con soluciones de "
            "diferentes campos numéricos, y resolver problemas de la vida real que "
            "involucre las distintas formas de pago, seleccionando la notación y la "
            "forma de cálculo apropiada e interpretando y juzgando las soluciones "
            "obtenidas dentro del contexto del problema; analiza la necesidad del uso "
            "de la tecnología, cajeros automáticos, medios digitales para realizar "
            "transacciones financieras."
        ),
        "indicador": (
            "Establece relaciones de orden en el conjunto de los números reales; "
            "aproxima a decimales; y aplica las propiedades algebraicas de los números "
            "reales en el cálculo de operaciones (adición, producto, potencias, "
            "raíces), la solución de expresiones numéricas (con radicales en el "
            "denominador), algebraicas (productos notables) y problemas que involucren "
            "transacciones financieras en efectivo, o medios de pago digitales "
            "(cajeros automáticos, tarjetas de crédito y débito). I.M.4.2.2."
        ),
    },
    "M.4.1.34": {
        "texto": (
            "M.4.1.34. Aplicar las potencias de números reales con exponentes enteros "
            "para la notación científica."
        ),
        "criterio": (
            "CE.M.4.2. Emplea las relaciones de orden, las propiedades algebraicas de "
            "las operaciones en R y expresiones algebraicas, para afrontar "
            "inecuaciones, ecuaciones y sistemas de inecuaciones con soluciones de "
            "diferentes campos numéricos, y resolver problemas de la vida real que "
            "involucre las distintas formas de pago, seleccionando la notación y la "
            "forma de cálculo apropiada e interpretando y juzgando las soluciones "
            "obtenidas dentro del contexto del problema; analiza la necesidad del uso "
            "de la tecnología, cajeros automáticos, medios digitales para realizar "
            "transacciones financieras."
        ),
        "indicador": (
            "Emplea las potencias de números reales con exponentes enteros para leer y "
            "escribir en notación científica información que contenga números muy "
            "grandes o pequeños. (Ref.I.M.4.2.3.) (I.2., S.3.)"
        ),
    },
    "M.5.1.6": {
        "texto": (
            "M.5.1.6. Resolver analíticamente sistemas de dos ecuaciones lineales con "
            "dos incógnitas utilizando diferentes métodos (igualación, sustitución, "
            "eliminación)."
        ),
        "criterio": (
            "CE.M.5.1. Emplea conceptos básicos de las propiedades algebraicas de los "
            "números reales para optimizar procesos, realizar simplificaciones y "
            "resolver ejercicios de ecuaciones e inecuaciones, aplicados en contextos "
            "reales e hipotéticos."
        ),
        "indicador": (
            "Halla la solución de una ecuación de primer grado, con valor absoluto, "
            "con una o dos variables; resuelve analíticamente una inecuación; expresa "
            "su respuesta en intervalos y la gráfica en la recta numérica; despeja una "
            "variable de una fórmula para aplicarla en diferentes contextos. (I.2.)"
        ),
    },
    "M.5.1.10": {
        "texto": (
            "M.5.1.10. Resolver sistemas de ecuaciones lineales con tres incógnitas "
            "(infinitas soluciones) utilizando los métodos de sustitución o "
            "eliminación gaussiana."
        ),
        "criterio": (
            "CE.M.5.2. Emplea sistemas de ecuaciones 3x3 aplicando diferentes métodos, "
            "incluida la eliminación gaussiana; opera con matrices cuadradas y de "
            "orden mxn."
        ),
        "indicador": (
            "Resuelve sistemas de ecuaciones mxn con diferentes tipos de soluciones y "
            "empleando varios métodos, y los aplica en funciones racionales y en "
            "problemas de aplicación; juzga la validez de sus hallazgos. (I.2.) "
            "I.M.5.2.1."
        ),
    },
    "M.5.1.15": {
        "texto": (
            "M.5.1.15. Realizar las operaciones de adición y producto entre matrices "
            "M2×2[R], producto de escalares por matrices M2×2[R], potencias de "
            "matrices M2×2[R], aplicando las propiedades de números reales."
        ),
        "criterio": (
            "CE.M.5.2. Emplea sistemas de ecuaciones 3x3 aplicando diferentes métodos, "
            "incluida la eliminación gaussiana; opera con matrices cuadradas y de "
            "orden mxn."
        ),
        "indicador": (
            "Opera con matrices de hasta tercer orden, calcula el determinante, la "
            "matriz inversa y las aplica en sistemas de ecuaciones. (I.3.) I.M.5.2.2."
        ),
    },
    "M.5.1.18": {
        "texto": (
            "M.5.1.18. Calcular determinantes de matrices reales cuadradas de orden 2 y "
            "3 para resolver sistemas de ecuaciones."
        ),
        "criterio": (
            "CE.M.5.2. Emplea sistemas de ecuaciones 3x3 aplicando diferentes métodos, "
            "incluida la eliminación gaussiana; opera con matrices cuadradas y de "
            "orden mxn."
        ),
        "indicador": (
            "Opera con matrices de hasta tercer orden, calcula el determinante, la "
            "matriz inversa y las aplica en sistemas de ecuaciones. (I.3.) I.M.5.2.2."
        ),
    },
    "M.5.1.31": {
        "texto": (
            "M.5.1.31. Resolver (con o sin el uso de la tecnología) problemas o "
            "situaciones, reales o hipotéticas, que pueden ser modelizados con "
            "funciones cuadráticas, identificando las variables significativas "
            "presentes y las relaciones entre ellas; juzgar la pertinencia y validez "
            "de los resultados obtenidos."
        ),
        "criterio": (
            "CE.M.5.3. Opera y emplea funciones reales, lineales, cuadráticas, "
            "polinomiales, exponenciales, logarítmicas y trigonométricas para plantear "
            "situaciones hipotéticas y cotidianas que puedan resolverse mediante "
            "modelos matemáticos; reflexiona críticamente sobre la validez y "
            "limitaciones de los procedimientos empleados, ajustando estrategias ante "
            "las dificultades y verifica sus resultados mediante el uso de las TIC."
        ),
        "indicador": (
            "Representa gráficamente funciones cuadráticas; halla las intersecciones "
            "con los ejes, el dominio, rango, vértice y monotonía; emplea sistemas de "
            "ecuaciones para calcular la intersección entre una recta y una parábola o "
            "dos parábolas; emplea modelos cuadráticos para resolver problemas, de "
            "manera intuitiva halla un límite y la derivada; optimiza procesos "
            "empleando las TIC. (I.3., I.4.) I.M.5.3.2."
        ),
    },
    "M.5.1.55": {
        "texto": (
            "M.5.1.55. Aplicar los conocimientos sobre progresiones aritméticas, "
            "progresiones geométricas y sumas parciales finitas de sucesiones "
            "numéricas para resolver aplicaciones, en general y de manera especial en "
            "el ámbito financiero, de las sucesiones numéricas reales."
        ),
        "criterio": (
            "CE.M.5.4. Reconoce patrones presentes en sucesiones numéricas reales, "
            "monótonas y definidas por recurrencia; identifica las progresiones "
            "aritméticas y geométricas; y, mediante sus propiedades y fórmulas, "
            "resuelve problemas reales de matemática financiera e hipotética."
        ),
        "indicador": (
            "Identifica las sucesiones según sus características y halla los "
            "parámetros desconocidos; aplica progresiones en aplicaciones cotidianas y "
            "analiza el sistema financiero local, apreciando la importancia de estos "
            "conocimientos para la toma de decisiones asertivas. (J.2.) I.M.5.4.1."
        ),
    },
    "M.5.3.11": {
        "texto": (
            "M.5.3.11. Aplicar los métodos de conteo: permutaciones, combinaciones "
            "para determinar la probabilidad de eventos simples y a partir de ellos la "
            "probabilidad de eventos compuestos en la resolución de problemas "
            "prácticos como el usado por los guías de plataforma (aviación), lotería, "
            "ofertas de supermercado, contribuyendo a una adecuada cultura de consumo."
        ),
        "criterio": (
            "CE.M.5.10. Emplea técnicas de conteo y teoría de probabilidades para "
            "calcular la posibilidad de que un determinado evento ocurra; identifica "
            "variables aleatorias; resuelve problemas con o sin TIC; contrasta los "
            "procesos, y discute sus resultados."
        ),
        "indicador": (
            "Identifica los experimentos y eventos de un problema y aplica las reglas "
            "de adición, complemento y producto de manera pertinente; se apoya en las "
            "técnicas de conteo y en la tecnología para el cálculo de probabilidades, y "
            "juzga la validez de sus hallazgos de acuerdo con un determinado contexto. "
            "(I.4.) I.M.5.10.1."
        ),
    },
}

# ---------------------------------------------------------------------------
# Adaptaciones curriculares (grado 2, no significativas)
# ---------------------------------------------------------------------------

NEE = {
    "TDAH": {
        "nombre": "Trastorno de Déficit de Atención con Hiperactividad (TDAH)",
        "definicion": (
            "Trastorno neurológico que se manifiesta por dificultades para mantener la "
            "atención, seguir reglas, planificar y organizar actividades, junto con "
            "movimiento constante e impulsividad. Su intensidad puede disminuir con el "
            "tiempo y con apoyos adecuados."
        ),
        "caracteristicas": [
            "Deja tareas inconclusas y no cumple con sus deberes.",
            "No atiende detalles y comete errores en su trabajo.",
            "Parece no escuchar cuando se le habla.",
            "Presenta dificultades para organizarse y mantener la concentración.",
            "Se distrae con estímulos externos y olvida instrucciones.",
        ],
        "apoyos": [
            "Verificar que el estudiante comprenda la tarea antes de comenzar.",
            "Dar una instrucción a la vez, breve y acompañada de un ejemplo.",
            "Ubicarlo cerca del docente, lejos de puertas y ventanas.",
            "Usar señales visuales, tarjetas de colores y control próximo.",
            "Reconocer los logros parciales y mantener una comunicación cercana.",
        ],
    },
    "DISCALCULIA": {
        "nombre": "Discalculia (no asociada a discapacidad)",
        "definicion": (
            "Trastorno específico del aprendizaje que afecta la comprensión de "
            "conceptos numéricos, la realización de operaciones matemáticas y el "
            "razonamiento matemático, pese a una enseñanza adecuada."
        ),
        "caracteristicas": [
            "Dificultad para interpretar símbolos y expresiones matemáticas.",
            "Confusión de números, signos y pasos de las operaciones.",
            "Dificultad para organizar los datos de un problema.",
            "Necesita más tiempo para calcular y aplicar fórmulas.",
        ],
        "apoyos": [
            "Permitir el uso de calculadora y de una ficha con fórmulas y unidades.",
            "Presentar los pasos del procedimiento numerados y con un ejemplo resuelto.",
            "Usar colores para diferenciar datos, incógnitas y signos.",
            "Dar tiempo adicional y revisar el avance de forma cercana.",
        ],
    },
    "DISLEXIA": {
        "nombre": "Dislexia",
        "definicion": (
            "Trastorno específico del aprendizaje que afecta la lectura y la escritura, "
            "aun cuando el estudiante tiene una inteligencia promedio, órganos "
            "sensoriales intactos y una enseñanza adecuada. Puede acompañarse de "
            "dificultades en la ortografía y el cálculo."
        ),
        "caracteristicas": [
            "Dificultad persistente para leer y escribir con precisión.",
            "Omisión o confusión de letras, sílabas o palabras.",
            "Lectura lenta y con esfuerzo, que puede afectar la comprensión.",
            "Necesita apoyo para organizar información escrita extensa.",
        ],
        "apoyos": [
            "Leer las consignas en voz alta y verificar la comprensión.",
            "Usar letra amplia, espacios claros y textos breves.",
            "Permitir respuestas orales, esquemas o gráficos.",
            "Dar tiempo adicional y evitar la corrección pública de la lectura.",
        ],
    },
}

# ---------------------------------------------------------------------------
# Bibliografía por asignatura y curso
# ---------------------------------------------------------------------------

BIBLIO = {
    ("Física", "1ero BGU"): [
        "Ministerio de Educación del Ecuador. (2021). Física 1: Texto del estudiante. "
        "Primero de Bachillerato General Unificado. Editorial Don Bosco.\n"
        "https://app.box.com/s/g31s2fim21z2dmj4cgavc8cn0fuf9vkk",
    ],
    ("Física", "2do BGU"): [
        "Ministerio de Educación del Ecuador. (2021). Física 2: Texto del estudiante. "
        "Segundo de Bachillerato General Unificado. Editorial Don Bosco.\n"
        "https://app.box.com/s/v7pdvsbg7rg3zcjvhwn4s85p641ih3ki",
    ],
    ("Física", "3ero BGU"): [
        "Ministerio de Educación del Ecuador. (2021). Física 3: Texto del estudiante. "
        "Tercero de Bachillerato General Unificado. Editorial Don Bosco.\n"
        "https://app.box.com/s/g31s2fim21z2dmj4cgavc8cn0fuf9vkk",
    ],
    ("Matemática", "10mo EGB"): [
        "Ministerio de Educación del Ecuador. (2021). Matemática 10: Texto del "
        "estudiante. Décimo año de Educación General Básica. Editorial Don Bosco.\n"
        "https://app.box.com/s/58pwvz94vcs1ha8b2xj8w047ttxztgns",
    ],
    ("Matemática", "2do BGU"): [
        "Ministerio de Educación del Ecuador. (2021). Matemática 2: Texto del "
        "estudiante. Segundo de Bachillerato General Unificado. Editorial Don Bosco.\n"
        "https://app.box.com/s/bcmg0mfm0f8fcn1g6silhzioray9iuwo",
    ],
    ("Matemática", "3ero BGU"): [
        "Ministerio de Educación del Ecuador. (2021). Matemática 3: Texto del "
        "estudiante. Tercero de Bachillerato General Unificado. Editorial Don Bosco.\n"
        "https://app.box.com/s/6shdd9nlbe1bnrj6i3532xg4et3jp3r9",
    ],
}

PLANES = [
    {
        "id": 1,
        "slug": "aplicaciones-de-las-leyes-de-newton",
        "tema": "Aplicaciones de las leyes de Newton",
        "area": "Ciencias Naturales",
        "asignatura": "Física",
        "grado": "3ero BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #1: Mecánica I",
        "bloque": "1",
        "subtemas": [
            "Dinámica del movimiento rectilíneo.",
            "Diagramas de cuerpo libre.",
        ],
        "objetivo": (
            "Analizar las aplicaciones de las leyes de Newton en el movimiento "
            "rectilíneo y circular mediante la elaboración de diagramas de cuerpo "
            "libre y la resolución de problemas."
        ),
        "destreza": "CN.F.5.1.19",
        "eje": "La formación de una ciudadanía democrática",
        "fecha": "Miércoles, 27 de octubre de 2026",
        "recursos": [
            "Pizarra y marcadores.",
            "Libro de Física de 3.º BGU.",
            "Cuaderno, lápiz y esferos.",
            "Ficha de apoyo con fórmulas y unidades de medida.",
            "Plantillas de diagramas de cuerpo libre.",
            "Calculadora y fichas de ejercicios con datos resaltados.",
        ],
        "experiencia": [
            "Se solicita a los estudiantes colocar un cuaderno sobre la mesa y un esfero encima.",
            "Se propone un experimento en el que se intenta mover rápidamente el cuaderno sin desplazar el esfero.",
            "Los estudiantes observan el fenómeno y comentan lo sucedido.",
        ],
        "reflexion": [
            "Se realiza una lluvia de ideas sobre las causas del fenómeno observado.",
            "¿Por qué el esfero permaneció casi en el mismo lugar?",
            "¿Qué fuerza interviene en este caso?",
            "¿Conocen situaciones similares en la vida cotidiana?",
            "Se relacionan las respuestas con el concepto de inercia y con las leyes de Newton.",
        ],
        "conceptualizacion": [
            "La dinámica es la rama de la física que estudia el movimiento de los cuerpos y las causas que lo producen o modifican.",
            "Primera ley (inercia): un cuerpo permanece en reposo o en movimiento rectilíneo uniforme mientras la fuerza resultante que actúa sobre él sea cero.",
            "Segunda ley (principio fundamental de la dinámica): la aceleración de un cuerpo es directamente proporcional a la fuerza resultante e inversamente proporcional a su masa. Se expresa como F = m · a.",
            "Tercera ley (acción y reacción): cuando un cuerpo ejerce una fuerza sobre otro, este responde con una fuerza de igual magnitud y dirección opuesta.",
            "Sistemas de referencia: inercial (reposo o velocidad constante) y no inercial (presenta aceleración respecto a un sistema inercial).",
            "Fuerzas que intervienen: peso (P = m · g), normal, rozamiento (fr = μ · N), tensión y fuerza aplicada.",
            "El diagrama de cuerpo libre (DCL) representa gráficamente todas las fuerzas externas que actúan sobre un cuerpo, con su dirección y sentido.",
            "Ejemplo resuelto: un bloque de 10 kg se desplaza sobre una superficie horizontal con una fuerza de 50 N y una fuerza de rozamiento de 10 N. La fuerza resultante es 40 N y la aceleración es 4 m/s².",
        ],
        "aplicacion": [
            "Resolver de forma grupal: un bloque de 15 kg se desplaza con una fuerza de 90 N y una fuerza de rozamiento de 30 N. Elaborar el DCL y determinar la fuerza resultante y la aceleración.",
            "Resolver de forma grupal: un cuerpo de 20 kg se desplaza sin rozamiento con una aceleración de 3 m/s². Elaborar el DCL y calcular la fuerza aplicada, el peso y la fuerza normal, considerando g = 9,8 m/s².",
            "Comparar los procedimientos y resultados con otro grupo, justificando cada paso.",
        ],
        "indicadores": [
            "Identifica las fuerzas que actúan sobre un cuerpo en diferentes situaciones de movimiento.",
            "Explica las aplicaciones de las leyes de Newton en el movimiento rectilíneo y circular.",
            "Resuelve ejercicios de aplicación utilizando las leyes de Newton.",
            "Argumenta el procedimiento empleado para resolver problemas de dinámica.",
        ],
        "evaluacion_titulo": "Actividad “Identifica, representa y resuelve”.",
        "evaluacion_pasos": [
            "Cada estudiante recibe una ficha con situaciones cotidianas relacionadas con las aplicaciones de las leyes de Newton y ejercicios prácticos de dinámica.",
            "Identificar las fuerzas que actúan sobre los cuerpos en las situaciones planteadas.",
            "Relacionar cada situación con la ley de Newton correspondiente, justificando la respuesta.",
            "Representar las fuerzas mediante diagramas de cuerpo libre, considerando su dirección y sentido.",
            "Resolver los ejercicios propuestos, determinando la fuerza resultante y la aceleración mediante la segunda ley de Newton.",
            "Explicar brevemente el procedimiento empleado y los resultados obtenidos.",
        ],
        "tecnica": "Resolución de problemas y ejercicios prácticos.",
        "instrumento": "Ficha de trabajo y lista de cotejo.",
        "rubrica": [
            "Identifica correctamente las fuerzas que actúan sobre un cuerpo.",
            "Relaciona las situaciones cotidianas con las leyes de Newton, justificando su respuesta.",
            "Elabora diagramas de cuerpo libre considerando la dirección y el sentido de las fuerzas.",
            "Aplica correctamente la segunda ley de Newton para determinar la fuerza resultante y la aceleración.",
            "Explica de manera clara y coherente el procedimiento y los resultados obtenidos.",
        ],
        "nee": "DISCALCULIA",
        "nee_ajustes": [
            "Proporcionar una ficha con las fórmulas, los símbolos y las unidades que se utilizarán.",
            "Presentar el DCL con colores diferenciados para cada fuerza y un ejemplo resuelto como modelo.",
            "Permitir el uso de calculadora y dar tiempo adicional para los cálculos.",
            "Revisar con el estudiante la organización de los datos antes de resolver cada ejercicio.",
        ],
    },
    {
        "id": 2,
        "slug": "metodo-de-eliminacion-gaussiana",
        "tema": "Método de eliminación gaussiana",
        "area": "Matemática",
        "asignatura": "Matemática",
        "grado": "2do BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #1: Sistemas de ecuaciones lineales y probabilidad",
        "bloque": "1",
        "subtemas": ["Método de eliminación gaussiana."],
        "objetivo": (
            "Resolver sistemas de tres ecuaciones lineales con tres incógnitas mediante "
            "el método de eliminación gaussiana, para desarrollar el razonamiento "
            "lógico, aplicar procedimientos algebraicos ordenados y verificar la "
            "validez de las soluciones obtenidas."
        ),
        "destreza": "M.5.1.10",
        "eje": "La formación de una ciudadanía democrática",
        "fecha": "Miércoles, 23 de noviembre de 2026",
        "recursos": [
            "Texto de Matemática de 2.º BGU.",
            "Laptop y proyector.",
            "Pizarra y marcadores.",
            "Cuaderno y lápiz.",
            "Fichas de dominó algebraico.",
        ],
        "experiencia": [
            "La docente proyecta un candado digital con un código de tres cifras y tres pistas matemáticas: x + y + z = 12; 2x − y + z = 7; x + 2y − z = 5.",
            "Los estudiantes, en grupos, disponen de tres minutos para intentar descubrir el código con las estrategias que ya conocen.",
            "Cada grupo registra el procedimiento seguido y las dificultades encontradas.",
        ],
        "reflexion": [
            "¿Qué estrategias utilizaron para resolver el desafío?",
            "¿Los conocimientos que poseen fueron suficientes para encontrar la solución de manera eficiente?",
            "¿Por qué consideran necesario aprender un procedimiento más organizado para resolver este tipo de sistemas?",
            "¿Qué ventajas tendría ordenar las ecuaciones y eliminar una incógnita a la vez?",
        ],
        "conceptualizacion": [
            "Los estudiantes leen el contenido “Método de eliminación gaussiana” en el Texto de Matemática de 2.º BGU (págs. 16 y 17).",
            "La docente explica el procedimiento: escribir el sistema en forma ordenada, eliminar una incógnita, continuar con las ecuaciones restantes y aplicar sustitución regresiva.",
            "Se resuelve un ejemplo en la pizarra, señalando las operaciones elementales permitidas entre ecuaciones.",
            "Los estudiantes registran en sus cuadernos los pasos del método y el ejemplo desarrollado.",
            "Se identifican los casos de solución única, infinitas soluciones e incompatible.",
        ],
        "aplicacion": [
            "Los estudiantes resuelven en parejas los ejercicios de la página 19 del Texto de Matemática de 2.º BGU.",
            "Comparan sus procedimientos y respuestas, justificando cada paso realizado.",
            "La docente retroalimenta en la pizarra y aclara los errores más frecuentes.",
        ],
        "indicadores": [
            "Reconoce los conocimientos previos relacionados con la resolución de ecuaciones lineales y sistemas de dos ecuaciones con dos incógnitas.",
            "Identifica los elementos de un sistema de tres ecuaciones lineales con tres incógnitas y describe las etapas del método de eliminación gaussiana.",
            "Resuelve sistemas de tres ecuaciones lineales con tres incógnitas mediante el método de eliminación gaussiana, justificando el procedimiento empleado.",
        ],
        "evaluacion_titulo": "Dominó algebraico del método de eliminación gaussiana.",
        "evaluacion_pasos": [
            "La docente distribuye a los estudiantes en pequeños grupos y entrega un conjunto de fichas de dominó con sistemas de ecuaciones, operaciones algebraicas, resultados parciales y soluciones.",
            "Relacionar cada ficha con la operación algebraica o el resultado correspondiente.",
            "Construir la secuencia del dominó siguiendo las etapas del método de eliminación gaussiana.",
            "Realizar las operaciones necesarias para comprobar la correspondencia entre las fichas.",
            "Justificar las conexiones establecidas y verificar las soluciones obtenidas.",
            "Socializar los resultados y participar en la retroalimentación colectiva.",
        ],
        "tecnica": "Juego didáctico (dominó algebraico).",
        "instrumento": "Escala de valoración.",
        "rubrica": [
            "Relaciona correctamente las fichas de dominó algebraico.",
            "Aplica las etapas del método de eliminación gaussiana.",
            "Ejecuta correctamente las operaciones algebraicas.",
            "Justifica las conexiones entre las fichas y comprueba los resultados.",
            "Participa activamente y colabora con los integrantes del grupo.",
        ],
        "nee": "DISCALCULIA",
        "nee_ajustes": [
            "Entregar una tarjeta con los pasos del método numerados y un ejemplo resuelto.",
            "Permitir el uso de calculadora para verificar operaciones.",
            "Marcar con colores la incógnita que se elimina en cada etapa.",
            "Ubicar al estudiante cerca del docente y dar tiempo adicional para completar el dominó.",
        ],
    },
    {
        "id": 3,
        "slug": "metodo-de-cramer",
        "tema": "Método de Cramer",
        "area": "Matemática",
        "asignatura": "Matemática",
        "grado": "3ero BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #1: Matrices reales M2×2[R]",
        "bloque": "1",
        "subtemas": [
            "Método de Cramer.",
            "Determinantes de orden 2 y 3.",
        ],
        "objetivo": (
            "Resolver sistemas de ecuaciones lineales mediante el método de Cramer, "
            "aplicando el cálculo de determinantes de orden 2 y 3 para desarrollar el "
            "razonamiento lógico, verificar la validez de los procedimientos y resolver "
            "problemas matemáticos."
        ),
        "destreza": "M.5.1.18",
        "eje": "La protección del medio ambiente",
        "fecha": "Miércoles, 3 de junio de 2026",
        "recursos": [
            "Texto de Matemática de 3.º BGU.",
            "Pizarra y marcadores.",
            "Cuaderno y lápiz.",
            "Tarjetas con situaciones cotidianas.",
            "Calculadora.",
        ],
        "experiencia": [
            "La docente organiza a los estudiantes en equipos y presenta una situación de compras en una papelería.",
            "Primera compra: 1 cuaderno, 2 esferográficos y 1 marcador cuestan $10.",
            "Segunda compra: 2 cuadernos, 1 esferográfico y 3 marcadores cuestan $19.",
            "Tercera compra: 3 cuadernos, 2 esferográficos y 2 marcadores cuestan $22.",
            "Los equipos representan la situación mediante un sistema de tres ecuaciones lineales con tres incógnitas y proponen una estrategia de solución.",
        ],
        "reflexion": [
            "¿Qué conocimientos utilizaron para plantear el sistema de ecuaciones?",
            "¿Qué estrategias propusieron para encontrar el precio de cada artículo?",
            "¿Qué dificultades encontraron al resolver un sistema con tres incógnitas?",
            "¿Consideran que existe un procedimiento más organizado y preciso para resolver este tipo de sistemas? ¿Por qué?",
        ],
        "conceptualizacion": [
            "Los estudiantes leen el contenido “Resolución de sistemas de ecuaciones lineales mediante determinantes” del Texto de Matemática de 3.º BGU (págs. 23 y 24).",
            "La docente explica cómo se calcula un determinante de orden 2 y uno de orden 3, usando la regla de Sarrus para el caso 3×3.",
            "Se presenta la fórmula de Cramer: x = Dx/D, y = Dy/D, z = Dz/D, siempre que D sea diferente de cero.",
            "La docente resuelve un ejemplo completo en la pizarra y aclara las dudas.",
            "Los estudiantes sistematizan el procedimiento y el ejemplo en sus cuadernos.",
        ],
        "aplicacion": [
            "Los estudiantes resuelven de manera individual el ejercicio 9 de la página 25 del Texto de Matemática de 3.º BGU.",
            "En parejas, contrastan los procedimientos, verifican los resultados y justifican la validez de la solución obtenida.",
            "La docente retroalimenta y corrige los errores de signos y de cálculo de determinantes.",
        ],
        "indicadores": [
            "Representa situaciones de la vida cotidiana mediante sistemas de tres ecuaciones lineales con tres incógnitas.",
            "Aplica correctamente el método de Cramer para resolver sistemas de ecuaciones lineales mediante el cálculo de determinantes.",
            "Verifica e interpreta la solución obtenida, justificando el procedimiento empleado en la resolución del sistema.",
        ],
        "evaluacion_titulo": "Cinco tarjetas de situaciones cotidianas para aplicar el método de Cramer.",
        "evaluacion_pasos": [
            "Cada equipo selecciona una de las cinco tarjetas: compras en la papelería, entradas al cine, campaña de reforestación, compras en el mercado o cafetería escolar.",
            "Identificar los datos y las incógnitas presentes en la situación.",
            "Plantear el sistema de ecuaciones lineales que representa la situación.",
            "Construir las matrices correspondientes y calcular el determinante principal y los determinantes asociados a cada incógnita.",
            "Aplicar el método de Cramer para determinar el valor de las incógnitas.",
            "Comprobar los resultados mediante sustitución y explicar su significado en el contexto.",
        ],
        "tecnica": "Resolución de problemas contextualizados.",
        "instrumento": "Cuestionario con cinco preguntas, dos puntos por pregunta.",
        "rubrica": [
            "Identifica los datos y las incógnitas de la situación problemática.",
            "Plantea correctamente el sistema de ecuaciones lineales.",
            "Calcula con orden el determinante principal y los determinantes asociados.",
            "Aplica el método de Cramer y obtiene la solución del sistema.",
            "Comprueba los resultados y explica su significado en el contexto.",
        ],
        "nee": "TDAH",
        "nee_ajustes": [
            "Presentar la situación en una tarjeta con letra amplia y pasos numerados.",
            "Asignar roles breves dentro del equipo y rotarlos durante la actividad.",
            "Usar una plantilla con los determinantes ya organizados para reducir la carga visual.",
            "Dar tiempo adicional y acompañamiento cercano durante los cálculos.",
        ],
    },
    {
        "id": 4,
        "slug": "factorizacion-por-agrupacion-de-terminos",
        "tema": "Factorización por agrupación de términos",
        "area": "Matemática",
        "asignatura": "Matemática",
        "grado": "10mo EGB",
        "paralelo": "A",
        "unidad": "Unidad #1: Nutrición y alimentación saludable",
        "bloque": "1",
        "subtemas": ["Factor común por agrupación de términos."],
        "objetivo": (
            "Aplicar el procedimiento de factor común por agrupación de términos para "
            "factorizar expresiones algebraicas, identificando el factor común en cada "
            "grupo y verificando la equivalencia entre la expresión original y la "
            "expresión factorizada."
        ),
        "destreza": "M.4.1.33",
        "eje": "La protección del medio ambiente",
        "fecha": "Viernes, 6 de noviembre de 2026",
        "recursos": [
            "Guía de aprendizaje elaborada por la docente.",
            "Cuatro tarjetas con elementos para agrupar.",
            "Pizarra y marcadores.",
            "Cuaderno y lápiz.",
        ],
        "experiencia": [
            "La docente organiza a los estudiantes en grupos y entrega cuatro tarjetas: 2 manzanas rojas, 3 peras verdes, 4 manzanas rojas y 6 peras verdes.",
            "Los estudiantes observan los cuatro elementos e intentan agruparlos según las características que comparten.",
            "Cada grupo socializa la forma en que clasificó las tarjetas y explica el criterio utilizado.",
        ],
        "reflexion": [
            "¿Encontraron una sola característica que compartan las cuatro tarjetas al mismo tiempo?",
            "Al no existir un elemento común para las cuatro tarjetas, ¿qué criterio usaron para formar los subgrupos?",
            "En matemáticas, cuando una expresión algebraica no tiene una letra o un número común para todos sus términos, ¿podríamos agruparlos de dos en dos para encontrar factores comunes por partes?",
        ],
        "conceptualizacion": [
            "Factorizar consiste en expresar una expresión algebraica como el producto de dos o más factores. Ejemplo: 6x + 12 = 6(x + 2).",
            "Cuando no todos los términos tienen un mismo factor común, se utiliza el factor común por agrupación de términos.",
            "Paso 1: agrupar los términos. Paso 2: extraer el factor común de cada grupo. Paso 3: extraer el nuevo factor común.",
            "Ejemplo: ax + bx + ay + by = x(a + b) + y(a + b) = (a + b)(x + y).",
            "Ejemplo: 3x + 6 + 2x + 4 = (3x + 6) + (2x + 4) = 3(x + 2) + 2(x + 2) = (x + 2)(3 + 2) = 5(x + 2).",
            "La factorización se comprueba aplicando la propiedad distributiva.",
        ],
        "aplicacion": [
            "Resolver de forma individual: 5x + 10 + 3x + 6.",
            "Resolver de forma individual: 4a − 8 + 2a − 4.",
            "Resolver de forma individual: 6xy + 12x + 3y + 6.",
            "Comparar los procedimientos y resultados en parejas, justificando cada paso.",
            "Algunos estudiantes resuelven los ejercicios en la pizarra y explican el procedimiento.",
        ],
        "indicadores": [
            "Identifica correctamente los términos que pueden agruparse para aplicar el factor común por agrupación de términos.",
            "Aplica de manera ordenada el procedimiento de factorización por agrupación de términos en expresiones algebraicas.",
            "Verifica y justifica la equivalencia entre la expresión algebraica original y la expresión factorizada.",
        ],
        "evaluacion_titulo": "Ficha de trabajo “Factoriza por agrupación”.",
        "evaluacion_pasos": [
            "Resolver cinco expresiones de cuatro términos: ax + ay + bx + by; 2x + ax + 2y + ay; x² + 3x + 2xy + 6y; 3a² + 6a + ab + 2b; x² + xy − 3x − 3y.",
            "Agrupar los términos que poseen factores comunes.",
            "Extraer el factor común de cada grupo.",
            "Identificar el nuevo factor común y completar la factorización.",
            "Comprobar los resultados aplicando la propiedad distributiva.",
            "Intercambiar las fichas en parejas y revisar los procedimientos.",
        ],
        "tecnica": "Resolución de ejercicios algebraicos.",
        "instrumento": "Ficha de coevaluación.",
        "rubrica": [
            "Agrupa correctamente los términos de las expresiones algebraicas.",
            "Identifica y extrae el factor común de cada grupo.",
            "Reconoce el nuevo factor común y completa la factorización.",
            "Desarrolla el procedimiento de manera ordenada, respetando signos y operaciones.",
            "Comprueba la equivalencia entre la expresión original y la factorizada mediante la propiedad distributiva.",
        ],
        "nee": "TDAH",
        "nee_ajustes": [
            "Presentar solo una expresión por vez y señalar con colores los grupos de términos.",
            "Modelar el primer ejercicio completo antes de que el estudiante trabaje de forma autónoma.",
            "Usar una tarjeta con los tres pasos y verificar cada paso antes de continuar.",
            "Dar tiempo adicional y reforzar positivamente los avances parciales.",
        ],
    },
    {
        "id": 5,
        "slug": "multiplicacion-y-division-en-notacion-cientifica",
        "tema": "Multiplicación y división en notación científica",
        "area": "Matemática",
        "asignatura": "Matemática",
        "grado": "10mo EGB",
        "paralelo": "A",
        "unidad": "Unidad #1: Nutrición y alimentación saludable",
        "bloque": "1",
        "subtemas": ["Multiplicación y división en notación científica."],
        "objetivo": (
            "Aplicar el procedimiento para la multiplicación y división en notación "
            "científica, utilizando las propiedades de las potencias de base diez para "
            "resolver correctamente operaciones y expresar los resultados en notación "
            "científica."
        ),
        "destreza": "M.4.1.34",
        "eje": "La protección del medio ambiente",
        "fecha": "Miércoles, 10 de noviembre de 2026",
        "recursos": [
            "Guía de aprendizaje elaborada por la docente.",
            "Pizarra y marcadores.",
            "Cuaderno y lápiz.",
            "Cartones de bingo científico.",
        ],
        "experiencia": [
            "La docente presenta datos reales: 500 000 000 000 000 bacterias por gramo en un alimento en descomposición y 0,0000000002 g de masa de un micronutriente.",
            "Los estudiantes escriben ambas cantidades con el sistema decimal convencional, incluyendo todos los ceros.",
            "En parejas, dialogan sobre la incomodidad, el tiempo empleado y el riesgo de error al copiar tantos ceros.",
        ],
        "reflexion": [
            "¿Qué dificultades, pérdida de tiempo o riesgos de error evidenciaron al escribir, leer o comparar cantidades con muchos ceros y decimales?",
            "Si ya sabemos expresar números muy grandes o pequeños en notación científica (a × 10ⁿ), ¿de qué manera nos facilitaría el trabajo operar los coeficientes por un lado y las potencias de diez por otro?",
            "¿Qué propiedades de la potenciación, como el producto y cociente de potencias de igual base, permiten simplificar estos cálculos?",
        ],
        "conceptualizacion": [
            "La notación científica expresa un número como a × 10ⁿ, donde 1 ≤ a < 10 y n es un entero.",
            "Para multiplicar: se multiplican los coeficientes y se suman los exponentes de las potencias de base diez.",
            "Para dividir: se dividen los coeficientes y se restan los exponentes de las potencias de base diez.",
            "Si el coeficiente resultante no está entre 1 y 10, se ajusta el resultado moviendo la coma decimal y modificando el exponente.",
            "Ejemplo: (3 × 10⁵)(4 × 10²) = 12 × 10⁷ = 1,2 × 10⁸.",
            "Ejemplo: (8 × 10⁶) ÷ (2 × 10²) = 4 × 10⁴.",
            "Se resuelve un ejemplo combinado en la pizarra aplicando potencia de una potencia, producto y cociente de potencias.",
        ],
        "aplicacion": [
            "Resolver en equipos los ejercicios 8 y 9 del Texto de Matemática de 10.º EGB (pág. 21).",
            "Aplicar el procedimiento de multiplicación y división en notación científica y las propiedades de las potencias.",
            "Comparar los procedimientos y resultados con otro grupo, verificando que el resultado esté correctamente expresado en notación científica.",
        ],
        "indicadores": [
            "Reconoce la estructura de un número expresado en notación científica e identifica los coeficientes y exponentes que intervienen en la operación.",
            "Aplica correctamente las propiedades de las potencias para resolver operaciones de multiplicación y división en notación científica.",
            "Expresa y verifica los resultados obtenidos en notación científica, justificando el procedimiento empleado.",
        ],
        "evaluacion_titulo": "Bingo científico.",
        "evaluacion_pasos": [
            "La docente entrega a cada estudiante un cartón de bingo con resultados expresados en notación científica.",
            "Presenta operaciones de multiplicación y división con potencias de base diez.",
            "Resolver las operaciones aplicando las propiedades de la potenciación.",
            "Expresar los resultados correctamente en notación científica.",
            "Identificar y marcar el resultado correspondiente en el cartón.",
            "Justificar los procedimientos realizados para validar las respuestas.",
        ],
        "tecnica": "Observación directa mediante juego didáctico.",
        "instrumento": "Ficha de observación.",
        "rubrica": [
            "Identifica los coeficientes y exponentes de las expresiones en notación científica.",
            "Aplica correctamente las propiedades de las potencias en la multiplicación y división.",
            "Realiza las operaciones de manera ordenada y expresa correctamente los resultados.",
            "Identifica y marca en el cartón los resultados correspondientes.",
            "Justifica el procedimiento y comprueba los resultados obtenidos.",
        ],
        "nee": "TDAH",
        "nee_ajustes": [
            "Entregar un cartón con menos casillas y operaciones cortas.",
            "Leer cada operación en voz alta y dar una pausa breve entre una y otra.",
            "Usar colores para diferenciar coeficientes y exponentes.",
            "Verificar el primer cálculo junto con el estudiante y reforzar el avance.",
        ],
    },
    {
        "id": 6,
        "slug": "movimiento-rectilineo-uniforme",
        "tema": "Movimiento rectilíneo uniforme (MRU)",
        "area": "Ciencias Naturales",
        "asignatura": "Física",
        "grado": "1ero BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #1: Movimiento",
        "bloque": "1",
        "subtemas": [
            "Ecuación del MRU.",
            "Gráficas del MRU.",
        ],
        "objetivo": (
            "Analizar las ecuaciones y gráficas del Movimiento Rectilíneo Uniforme "
            "(MRU) mediante una actividad experimental y la resolución de problemas, "
            "para describir la relación entre posición, velocidad y tiempo en "
            "trayectorias rectilíneas."
        ),
        "destreza": "CN.F.5.1.1",
        "eje": "La protección del medio ambiente",
        "fecha": "Miércoles, 16 de noviembre de 2026",
        "recursos": [
            "Texto de Física de 1.º BGU.",
            "Cinta métrica.",
            "Cronómetro o celular.",
            "Pizarra y marcadores.",
            "Cuaderno, lápiz y calculadora científica.",
        ],
        "experiencia": [
            "Se organiza a los estudiantes en grupos de trabajo.",
            "Cada grupo selecciona a un integrante para caminar en línea recta desde un punto de partida hasta un punto de llegada, manteniendo un paso constante.",
            "Los demás miden la distancia recorrida con una cinta métrica y registran el tiempo con un cronómetro.",
            "Cada grupo registra sus observaciones para utilizarlas durante el desarrollo de la clase.",
        ],
        "reflexion": [
            "¿Cómo podríamos determinar la posición del compañero en diferentes instantes de su recorrido?",
            "Si el recorrido se realiza manteniendo el mismo ritmo, ¿cómo cambia la distancia recorrida a medida que transcurre el tiempo?",
            "¿Cómo podríamos representar la relación entre la distancia recorrida y el tiempo para describir el movimiento?",
            "Se guía a los estudiantes a reconocer que el movimiento puede describirse mediante la relación entre posición y tiempo.",
        ],
        "conceptualizacion": [
            "El MRU es el movimiento de un objeto que se desplaza en línea recta con velocidad constante.",
            "La ecuación de posición es x = x₀ + v · t, donde x es la posición final, x₀ la posición inicial, v la velocidad y t el tiempo.",
            "La velocidad se calcula como v = Δx/Δt y se expresa en m/s.",
            "La gráfica posición-tiempo del MRU es una línea recta cuya pendiente representa la velocidad.",
            "La gráfica velocidad-tiempo es una línea horizontal, porque la velocidad no cambia.",
            "Los estudiantes leen los contenidos del Texto de Física de 1.º BGU (págs. 30-31) y analizan los ejemplos.",
        ],
        "aplicacion": [
            "Resolver en parejas los ejercicios propuestos en el Texto de Física de 1.º BGU (pág. 31).",
            "Aplicar la ecuación del MRU para calcular posición y distancia recorrida.",
            "Elaborar una tabla de posición y tiempo y representarla en una gráfica.",
            "Socializar y verificar los resultados mediante la retroalimentación del docente.",
        ],
        "indicadores": [
            "Determina la posición y el desplazamiento de un móvil mediante la ecuación del MRU.",
            "Interpreta las gráficas posición-tiempo y velocidad-tiempo del MRU.",
            "Relaciona la posición, la velocidad y el tiempo para describir el movimiento de un objeto en una trayectoria rectilínea.",
            "Resuelve situaciones problémicas del MRU utilizando la ecuación y las representaciones gráficas.",
        ],
        "evaluacion_titulo": "Ficha de evaluación “El automóvil en movimiento”.",
        "evaluacion_pasos": [
            "Leer la situación: un automóvil se desplaza en línea recta con una velocidad constante de 5 m/s y parte desde una posición inicial de 0 m.",
            "Identificar los datos de velocidad, posición inicial y tiempo.",
            "Aplicar la ecuación del MRU para determinar la posición del automóvil.",
            "Calcular la distancia recorrida después de 2, 4 y 6 segundos.",
            "Completar una tabla de posición y tiempo.",
            "Representar los resultados en una gráfica posición-tiempo y explicar la relación entre velocidad constante y distancia recorrida.",
        ],
        "tecnica": "Resolución de problemas.",
        "instrumento": "Lista de cotejo.",
        "rubrica": [
            "Identifica correctamente los datos de velocidad, posición inicial y tiempo.",
            "Aplica correctamente la ecuación del MRU.",
            "Calcula correctamente la posición y la distancia recorrida.",
            "Organiza los datos en una tabla y los representa en una gráfica.",
            "Interpreta la gráfica y explica la relación entre posición, velocidad y tiempo.",
        ],
        "nee": "DISLEXIA",
        "nee_ajustes": [
            "Leer la situación problemática en voz alta y explicar las consignas antes de comenzar.",
            "Presentar la ficha con letra amplia, instrucciones numeradas y espacios amplios.",
            "Permitir que el estudiante explique oralmente el procedimiento antes de escribirlo.",
            "Dar tiempo adicional y evitar la lectura en voz alta frente a toda la clase.",
        ],
    },
    {
        "id": 7,
        "slug": "movimiento-circular-uniforme",
        "tema": "Movimiento circular uniforme (MCU)",
        "area": "Ciencias Naturales",
        "asignatura": "Física",
        "grado": "2do BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #1: El Movimiento",
        "bloque": "1",
        "subtemas": [
            "Trayectoria circular.",
            "Período, frecuencia y velocidad angular.",
            "Aceleración centrípeta.",
        ],
        "objetivo": (
            "Analizar las características del Movimiento Circular Uniforme (MCU) a "
            "través de la experimentación práctica, la lectura analítica y la "
            "resolución de ejercicios, para comprender la relación entre la velocidad "
            "angular, el período y la frecuencia en situaciones físicas reales."
        ),
        "destreza": "CN.F.5.1.12",
        "eje": "La protección del medio ambiente",
        "fecha": "Miércoles, 18 de noviembre del 2026",
        "recursos": [
            "Texto de Física de 2.º BGU.",
            "Cuerda corta.",
            "Borrador pequeño.",
            "Pizarra y marcadores.",
            "Cuaderno, lápiz y calculadora.",
            "Cartón “Ruta Circular”.",
        ],
        "experiencia": [
            "La docente solicita a un voluntario que tome una cuerda corta con un borrador atado en el extremo y la haga girar sobre su cabeza a velocidad constante.",
            "La clase observa la trayectoria del objeto y la dirección en la que se mueve.",
            "La docente pide al estudiante que suelte la cuerda en un instante determinado y los demás observan hacia dónde sale disparado el objeto.",
            "En parejas, los estudiantes registran sus observaciones sobre el recorrido y el momento en que el objeto fue soltado.",
        ],
        "reflexion": [
            "¿Qué tipo de trayectoria describió el objeto mientras la cuerda se mantenía sujeta?",
            "Aunque el objeto giraba al mismo ritmo, ¿su dirección cambió a lo largo del recorrido?",
            "Cuando se soltó la cuerda, ¿el objeto continuó moviéndose en círculo o salió en línea recta? ¿Por qué?",
            "¿Qué fuerza ejercía la mano a través de la cuerda para evitar que el objeto saliera disparado?",
        ],
        "conceptualizacion": [
            "El MCU es el movimiento de un cuerpo que describe una trayectoria circular con rapidez constante.",
            "El período (T) es el tiempo que tarda en completar una vuelta; la frecuencia (f) es el número de vueltas por segundo. Se relacionan como f = 1/T.",
            "La velocidad angular se calcula como ω = 2π/T = 2πf y se expresa en rad/s.",
            "La velocidad lineal se calcula como v = ω · r y su dirección es tangente a la trayectoria.",
            "La aceleración centrípeta se calcula como ac = v²/r = ω² · r y apunta hacia el centro de la trayectoria.",
            "Los estudiantes leen la página 45 del Texto de Física de 2.º BGU y la docente resuelve un ejercicio modelo en la pizarra.",
        ],
        "aplicacion": [
            "Resolver de forma individual los ejercicios 38 a 41 del Texto de Física de 2.º BGU (pág. 53).",
            "Intercambiar los cuadernos en parejas para revisar y comparar las estrategias empleadas.",
            "La docente retroalimenta en la pizarra, aclara dudas sobre conversión de unidades y verifica la aplicación de las fórmulas.",
        ],
        "indicadores": [
            "Identifica la trayectoria circular y los cambios de dirección de un cuerpo a partir de la demostración experimental.",
            "Diferencia las magnitudes cinemáticas del MCU: posición angular, velocidad angular, período y frecuencia.",
            "Resuelve problemas cuantitativos aplicando correctamente las fórmulas del MCU y la conversión de unidades.",
        ],
        "evaluacion_titulo": "Juego “Ruta Circular”.",
        "evaluacion_pasos": [
            "La docente entrega a cada estudiante un cartón “Ruta Circular” con valores y conceptos del MCU.",
            "Presenta retos breves sobre trayectoria, aceleración centrípeta, período, frecuencia y velocidad angular.",
            "Situación: un estudiante hace girar un borrador atado a una cuerda y completa 10 vueltas en 5 segundos.",
            "Calcular el período, la frecuencia y la velocidad angular del borrador.",
            "Explicar qué ocurre con la velocidad lineal mientras gira y hacia dónde apunta la aceleración centrípeta.",
            "Indicar qué trayectoria sigue el borrador si se suelta la cuerda y justificar la respuesta.",
        ],
        "tecnica": "Observación directa mediante juego didáctico.",
        "instrumento": "Lista de cotejo.",
        "rubrica": [
            "Identifica la trayectoria circular, la dirección tangencial al soltar la cuerda y el sentido de la aceleración centrípeta.",
            "Aplica correctamente las fórmulas del período, la frecuencia y la velocidad angular utilizando unidades del SI.",
            "Relaciona y marca los resultados correspondientes en el cartón “Ruta Circular”.",
            "Explica de forma verbal o mediante un esquema sencillo el procedimiento realizado.",
        ],
        "nee": "DISLEXIA",
        "nee_ajustes": [
            "Leer los retos en voz alta y presentarlos con letra amplia y una sola idea por línea.",
            "Permitir respuestas orales o mediante un esquema en lugar de textos extensos.",
            "Usar el cartón con apoyos visuales y fórmulas resumidas.",
            "Dar tiempo adicional y evitar la lectura frente a toda la clase.",
        ],
    },
    {
        "id": 8,
        "slug": "primera-ley-de-newton-ley-de-la-inercia",
        "tema": "Primera ley de Newton: ley de la inercia",
        "area": "Ciencias Naturales",
        "asignatura": "Física",
        "grado": "1ero BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #2: Fuerzas",
        "bloque": "2",
        "subtemas": [
            "Primera ley de Newton: ley de la inercia.",
            "Sistemas inerciales y relación entre masa e inercia.",
        ],
        "objetivo": (
            "Conceptualizar el principio de inercia a través de actividades vivenciales y "
            "la resolución de ejercicios cualitativos, reconociendo el estado de reposo "
            "y movimiento constante de los objetos."
        ),
        "destreza": "CN.F.5.1.16",
        "eje": "La protección del medioambiente",
        "fecha": "Viernes, 20 de noviembre de 2026",
        "recursos": [
            "Texto de Física de 1.º BGU.",
            "Hoja de papel bond.",
            "Objeto pequeño.",
            "Pizarra y marcadores.",
            "Cuaderno y lápiz.",
            "Simulador de las Leyes de Newton | SciParaTodos.",
        ],
        "experiencia": [
            "La docente saluda a los estudiantes y organiza el aula en grupos de trabajo.",
            "Cada grupo selecciona a un integrante para realizar la demostración de jalar la hoja de papel bond.",
            "El estudiante coloca la hoja sobre una superficie plana con un objeto pequeño encima y da un tirón seco, rápido y horizontal.",
            "Los demás integrantes observan y registran el comportamiento del objeto y del papel.",
        ],
        "reflexion": [
            "¿Qué sucedió con el objeto que estaba sobre la hoja cuando se dio el tirón rápido?",
            "Si el objeto estaba en reposo, ¿por qué pareció “querer quedarse” en su lugar mientras el papel salía disparado?",
            "¿Qué creen que pasaría si el objeto tuviera mucha más masa o si el papel se retirara muy lentamente?",
            "Los estudiantes comparten sus conclusiones y la docente orienta la discusión hacia el concepto de inercia.",
        ],
        "conceptualizacion": [
            "Los estudiantes leen de forma comprensiva la página 62 del Texto de Física de 1.º BGU.",
            "La primera ley de Newton establece que un cuerpo permanece en reposo o en movimiento rectilíneo uniforme mientras la fuerza neta que actúa sobre él sea cero.",
            "La inercia es la propiedad de los cuerpos de conservar su estado de reposo o de movimiento.",
            "La masa es una medida de la inercia: a mayor masa, mayor dificultad para cambiar el estado de movimiento.",
            "Un sistema inercial es aquel que permanece en reposo o se mueve con velocidad constante; un sistema no inercial presenta aceleración.",
            "La docente explica en la pizarra ejercicios cualitativos sobre la primera ley de Newton.",
            "Los estudiantes elaboran un esquema resumido sobre los sistemas inerciales, la masa y la inercia.",
        ],
        "aplicacion": [
            "Resolver de manera individual el ejercicio 8 de la página 62 del Texto de Física de 1.º BGU.",
            "En parejas, comparar las explicaciones y socializar las respuestas.",
            "La docente retroalimenta la aplicación correcta del concepto de inercia en situaciones cotidianas.",
        ],
        "indicadores": [
            "Observa y describe el comportamiento de los objetos durante la experiencia, participando activamente en el análisis.",
            "Reconoce el principio de inercia y diferencia los estados de reposo y movimiento rectilíneo uniforme en ejemplos cotidianos.",
            "Aplica el principio de inercia para resolver ejercicios cualitativos y justificar sus respuestas.",
        ],
        "evaluacion_titulo": "Simulador de las Leyes de Newton | SciParaTodos.",
        "evaluacion_pasos": [
            "Organizar cuatro grupos heterogéneos con roles definidos: manipulador del simulador, lector de pasos, registrador de datos y expositor.",
            "Grupo 1: analizar la inercia y la ausencia de fuerza neta en el escenario A1.",
            "Grupo 2: comparar la relación entre masa e inercia con bloques de 5 kg y 25 o 30 kg.",
            "Grupo 3: observar la inercia en movimiento al cambiar la masa del bloque.",
            "Grupo 4: comparar la inercia frente a distintas superficies y el rozamiento.",
            "Cada grupo responde las preguntas de la sección “Para pensar” y socializa sus resultados.",
        ],
        "tecnica": "Observación directa y análisis de desempeño.",
        "instrumento": "Lista de cotejo.",
        "rubrica": [
            "Cumple su rol dentro del grupo y sigue las instrucciones paso a paso con apoyo.",
            "Configura y manipula correctamente el simulador SciParaTodos.",
            "Registra de manera ordenada los datos, gráficas o comportamientos observados y responde las preguntas.",
            "Participa en la socialización exponiendo con claridad las conclusiones del equipo.",
        ],
        "nee": "TDAH",
        "nee_ajustes": [
            "Asignar microacciones cortas y rotativas dentro del grupo.",
            "Dar una instrucción a la vez, con apoyo visual y verificación cercana.",
            "Usar una tabla sencilla de dos columnas: “Lo que vi” y “Por qué creo que pasó”.",
            "Reforzar positivamente cada avance y permitir pausas activas breves.",
        ],
    },
    {
        "id": 9,
        "slug": "segunda-ley-de-newton",
        "tema": "Segunda ley de Newton",
        "area": "Ciencias Naturales",
        "asignatura": "Física",
        "grado": "2do BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #2: Fuerzas en la naturaleza",
        "bloque": "2",
        "subtemas": [
            "Segunda ley de Newton.",
            "Relación entre fuerza, masa y aceleración.",
        ],
        "objetivo": (
            "Analizar la relación entre la fuerza, la masa y la aceleración mediante "
            "actividades experimentales, la lectura comprensiva y la resolución de "
            "ejercicios, para aplicar la Segunda Ley de Newton en la interpretación de "
            "situaciones físicas cotidianas."
        ),
        "destreza": "CN.F.5.1.17",
        "eje": "La protección del medio ambiente",
        "fecha": "Viernes, 27 de noviembre de 2026",
        "recursos": [
            "Texto de Física de 2.º BGU.",
            "Cuaderno o libro liviano.",
            "Mochila con libros pesados.",
            "Mesa del aula.",
            "Pizarra, marcadores, cuaderno y lápiz.",
            "Cartas de reto para el juego.",
        ],
        "experiencia": [
            "La docente organiza a los estudiantes en pequeños grupos para realizar dos pruebas de empuje.",
            "Un estudiante empuja sobre una mesa un cuaderno liviano con una fuerza suave y constante; luego empuja con la misma fuerza una mochila cargada de libros.",
            "Sobre la misma mochila, aplica primero un empujón suave y luego uno fuerte, comparando en cuál caso acelera más rápido.",
            "Los integrantes observan, comparan y registran las diferencias al cambiar la masa y la fuerza aplicada.",
        ],
        "reflexion": [
            "Al aplicar la misma fuerza, ¿por qué fue más fácil acelerar el cuaderno liviano que la mochila pesada?",
            "Si aumentamos la masa de un objeto y queremos que alcance la misma aceleración, ¿qué debemos hacer con la fuerza aplicada?",
            "Cuando empujaron la mochila con más fuerza, ¿qué le sucedió a la aceleración?",
            "¿Qué relación existe entre la fuerza aplicada, la masa y la aceleración?",
        ],
        "conceptualizacion": [
            "Los estudiantes leen comprensivamente la página 75 del Texto de Física de 2.º BGU.",
            "La segunda ley de Newton establece que la aceleración de un cuerpo es directamente proporcional a la fuerza neta e inversamente proporcional a su masa.",
            "La ecuación fundamental es F = m · a, donde F se mide en newtons (N), m en kilogramos (kg) y a en m/s².",
            "La docente explica cómo despejar la masa, la fuerza o la aceleración y enfatiza el uso correcto de las unidades.",
            "Los estudiantes elaboran un cuadro resumen con la definición, la ecuación y las equivalencias de unidades.",
        ],
        "aplicacion": [
            "Resolver de manera individual los ejercicios 38 y 39 de la página 110 del Texto de Física de 2.º BGU.",
            "En parejas, comparar los resultados y las estrategias algebraicas empleadas para despejar las variables.",
            "La docente retroalimenta en la pizarra, resuelve dudas y verifica la conversión de unidades.",
        ],
        "indicadores": [
            "Identifica la relación entre la fuerza aplicada, la masa de un cuerpo y la aceleración observada.",
            "Reconoce la Segunda Ley de Newton y utiliza correctamente la ecuación, identificando variables y unidades del SI.",
            "Resuelve ejercicios aplicando la Segunda Ley de Newton, con despeje de variables y conversión de unidades.",
        ],
        "evaluacion_titulo": "Juego “Duelo de Fuerza y Aceleración”.",
        "evaluacion_pasos": [
            "Organizar cuatro equipos y explicar las cuatro rondas del juego.",
            "Ronda 1: calcular la fuerza neta de un patinete de 12 kg que adquiere una aceleración de 3 m/s².",
            "Ronda 2: calcular la aceleración de un bloque de 15 kg sobre el que actúa una fuerza neta de 45 N.",
            "Ronda 3: calcular la fuerza neta necesaria para que un automóvil de 1200 kg alcance 10 m/s en 5 s.",
            "Ronda 4: decidir y justificar si la fuerza neta es cero o distinta de cero en dos situaciones.",
            "Intercambiar fichas entre equipos, comprobar procedimientos y unidades, y sumar puntos con retroalimentación inmediata.",
        ],
        "tecnica": "Observación directa y análisis de producciones en clase.",
        "instrumento": "Lista de cotejo.",
        "rubrica": [
            "Identifica los datos y verifica o convierte correctamente las unidades del SI en cada ronda.",
            "Aplica la Segunda Ley de Newton y despeja con orden la fuerza o la aceleración solicitada.",
            "Explica con claridad cuándo la fuerza neta es cero o produce aceleración.",
            "Respeta las reglas del juego, cumple su rol y participa de forma colaborativa.",
        ],
        "nee": "TDAH",
        "nee_ajustes": [
            "Leer la consigna de cada ronda paso a paso y asignar turnos breves.",
            "Entregar una ficha con la ecuación F = m · a y un ejemplo resuelto.",
            "Usar colores para señalar datos, incógnita y unidad solicitada.",
            "Dar tiempo adicional y retroalimentar de inmediato cada respuesta.",
        ],
    },
    {
        "id": 10,
        "slug": "segunda-ley-de-kepler",
        "tema": "Segunda ley de Kepler (ley de las áreas)",
        "area": "Ciencias Naturales",
        "asignatura": "Física",
        "grado": "3ero BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #1: Mecánica 1",
        "bloque": "1",
        "subtemas": [
            "Segunda ley de Kepler (ley de las áreas).",
            "Velocidad areolar y conservación del momento angular.",
        ],
        "objetivo": (
            "Comprender la Segunda Ley de Kepler (Ley de las áreas) mediante el análisis "
            "conceptual y matemático de la velocidad orbital en el perihelio y afelio, "
            "para explicar la variación del movimiento planetario al acercarse o "
            "alejarse del Sol."
        ),
        "destreza": "CN.F.5.4.2",
        "eje": "La protección del medioambiente",
        "fecha": "Miércoles, 16 de noviembre de 2026",
        "recursos": [
            "Texto de Física de 3.º BGU.",
            "Piola y borrador o peso pequeño.",
            "Pizarra y marcador.",
            "Cuaderno y lápiz.",
            "Simulación interactiva de órbitas de Kepler.",
        ],
        "experiencia": [
            "La docente saluda a los estudiantes y organiza el aula para una dinámica vivencial en parejas o grupos pequeños.",
            "Un estudiante extiende su brazo sosteniendo una piola con un borrador atado al extremo y lo hace girar suavemente en círculos a velocidad constante.",
            "A una señal de la docente, el estudiante acorta rápidamente la longitud de la piola y observa qué sucede con la velocidad del objeto.",
            "Los estudiantes registran sus observaciones cuantitativas y cualitativas en el cuaderno.",
        ],
        "reflexion": [
            "¿Qué le sucedió a la rapidez del objeto cuando se acortó la piola y se acercó al centro?",
            "Si comparamos el Sol con el centro de giro y un planeta con el objeto, ¿en qué punto de su órbita creen que un planeta se moverá más rápido?",
            "¿Por qué la velocidad de un planeta no es exactamente la misma a lo largo de toda su trayectoria elíptica?",
        ],
        "conceptualizacion": [
            "Los estudiantes leen de manera comprensiva la página 40 del Texto de Física de 3.º BGU e identifican el enunciado de la Segunda Ley de Kepler.",
            "La Segunda Ley de Kepler establece que el radio vector que une el Sol con un planeta barre áreas iguales en tiempos iguales.",
            "La velocidad areolar es el área barrida por unidad de tiempo y se mantiene constante.",
            "La ley se relaciona con la conservación del momento angular: r₁ · v₁ = r₂ · v₂ en puntos donde la velocidad es perpendicular al radio vector.",
            "Los estudiantes elaboran un resumen del concepto de velocidad areolar y dibujan una órbita elíptica con las áreas barridas.",
        ],
        "aplicacion": [
            "Resolver en parejas un ejercicio cualitativo: indicar si el planeta se mueve más rápido en el perihelio o en el afelio y justificar.",
            "Resolver un ejercicio de cálculo: si un cometa pasa por el perihelio a 0,5 UA con 60 km/s y su afelio está a 2,5 UA, calcular la velocidad en el afelio.",
            "Socializar los procedimientos y comparar las respuestas con la relación r₁ · v₁ = r₂ · v₂.",
        ],
        "indicadores": [
            "Observa los cambios de velocidad al variar la distancia respecto al centro de giro.",
            "Reconoce la Segunda Ley de Kepler e identifica el perihelio, el afelio y la velocidad areolar.",
            "Resuelve ejercicios aplicando la Segunda Ley de Kepler e interpreta la variación de la velocidad orbital.",
        ],
        "evaluacion_titulo": "Simulación interactiva “Órbitas de Kepler”.",
        "evaluacion_pasos": [
            "Organizar grupos de trabajo y asignar roles: operador del simulador, lector de datos y escritor de la solución.",
            "Reto 1: pausar la simulación cerca y lejos del Sol, comparar el vector velocidad y explicar la relación con las áreas iguales.",
            "Reto 2: comparar dos tramos de igual duración, uno cerca y otro lejos del Sol, e indicar en cuál se recorre mayor arco orbital.",
            "Reto 3: calcular la rapidez en el punto más alejado usando r₁ · v₁ = r₂ · v₂.",
            "Rotar los roles en turnos cortos y comparar las respuestas en la revisión final.",
        ],
        "tecnica": "Observación directa.",
        "instrumento": "Lista de cotejo.",
        "rubrica": [
            "Responde y justifica correctamente el Reto 1 aplicando la Segunda Ley de Kepler.",
            "Explica la relación entre áreas iguales y tiempos iguales en el Reto 2.",
            "Calcula correctamente la rapidez en el punto más alejado en el Reto 3.",
            "Cumple su rol en turnos breves y colabora de forma ordenada con su grupo.",
        ],
        "nee": "TDAH",
        "nee_ajustes": [
            "Presentar los retos en tarjetas separadas y trabajar uno por vez.",
            "Asignar roles concretos y rotarlos en turnos cortos.",
            "Usar un esquema visual de la órbita con perihelio, afelio y áreas coloreadas.",
            "Dar tiempo adicional y verificar la comprensión antes de cada reto.",
        ],
    },
    {
        "id": 11,
        "slug": "movimiento-rectilineo-uniformemente-variado",
        "tema": "Movimiento rectilíneo uniformemente variado (MRUV)",
        "area": "Ciencias Naturales",
        "asignatura": "Física",
        "grado": "1ero BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #1: Movimiento",
        "bloque": "1",
        "subtemas": [
            "Ecuaciones del MRUV.",
            "Gráficas posición-tiempo y velocidad-tiempo.",
        ],
        "objetivo": (
            "Analizar el Movimiento Rectilíneo Uniformemente Variado (MRUV) mediante la "
            "interpretación de sus ecuaciones y gráficas, para describir cómo cambia la "
            "velocidad de un objeto cuando experimenta aceleración constante."
        ),
        "destreza": "CN.F.5.1.1",
        "eje": "La protección del medio ambiente",
        "fecha": "Miércoles, 2 de septiembre de 2026",
        "recursos": [
            "Texto de Física de 1.º BGU.",
            "Rampa o superficie inclinada.",
            "Carrito o pelota pequeña.",
            "Cinta métrica y cronómetro.",
            "Pizarra, marcadores, cuaderno y calculadora.",
        ],
        "experiencia": [
            "La docente organiza a los estudiantes en grupos y entrega una rampa, un carrito y un cronómetro.",
            "Cada grupo suelta el carrito desde el extremo superior de la rampa y mide el tiempo que tarda en recorrer distintas distancias.",
            "Los estudiantes registran los datos en una tabla de distancia y tiempo.",
            "Comparan los intervalos de tiempo y observan si el carrito recorre cada vez más distancia en el mismo tiempo.",
        ],
        "reflexion": [
            "¿La distancia recorrida en cada intervalo de tiempo fue la misma? ¿Por qué?",
            "¿Qué significa que la velocidad del carrito esté cambiando?",
            "¿Cómo se representa en una gráfica velocidad-tiempo un movimiento con aceleración constante?",
            "¿Qué diferencia existe entre el MRU y el MRUV?",
        ],
        "conceptualizacion": [
            "El MRUV es el movimiento rectilíneo en el que la velocidad cambia de manera constante; por ello existe una aceleración constante.",
            "Las ecuaciones principales son: v = v₀ + a · t; x = x₀ + v₀ · t + ½ · a · t²; v² = v₀² + 2 · a · Δx.",
            "La aceleración se calcula como a = (v − v₀)/t y se expresa en m/s².",
            "En la gráfica posición-tiempo, la curva es una parábola; en la gráfica velocidad-tiempo, la recta tiene pendiente igual a la aceleración.",
            "La docente resuelve un ejemplo modelo y los estudiantes registran las ecuaciones y la interpretación de las gráficas.",
        ],
        "aplicacion": [
            "Un automóvil parte del reposo con una aceleración constante de 2 m/s². Calcular su velocidad a los 5 s y la distancia recorrida.",
            "Un tren que viaja a 20 m/s frena uniformemente y se detiene en 8 s. Calcular la aceleración y la distancia de frenado.",
            "Elaborar la gráfica velocidad-tiempo del primer ejercicio e interpretar la pendiente.",
            "Comparar los resultados en parejas y socializar el procedimiento.",
        ],
        "indicadores": [
            "Diferencia el MRU del MRUV a partir de la observación y de los datos obtenidos.",
            "Aplica las ecuaciones del MRUV para calcular velocidad, aceleración, tiempo y distancia.",
            "Interpreta las gráficas posición-tiempo y velocidad-tiempo del MRUV.",
            "Justifica el procedimiento empleado y verifica la coherencia de los resultados.",
        ],
        "evaluacion_titulo": "Ficha de trabajo “Analiza el movimiento”.",
        "evaluacion_pasos": [
            "Completar una tabla con los datos de un móvil que parte del reposo y acelera uniformemente.",
            "Calcular la velocidad y la posición en distintos instantes usando las ecuaciones del MRUV.",
            "Elaborar la gráfica velocidad-tiempo a partir de la tabla.",
            "Interpretar la pendiente de la gráfica y explicar qué representa la aceleración.",
            "Resolver un problema de frenado y comprobar la coherencia de los resultados.",
        ],
        "tecnica": "Resolución de problemas y análisis de gráficas.",
        "instrumento": "Lista de cotejo.",
        "rubrica": [
            "Identifica los datos y las magnitudes del MRUV en cada situación.",
            "Selecciona y aplica correctamente la ecuación del MRUV que corresponde.",
            "Realiza los cálculos con orden y utiliza las unidades correctas.",
            "Elabora e interpreta la gráfica velocidad-tiempo.",
            "Explica y verifica la coherencia de los resultados obtenidos.",
        ],
        "nee": "DISCALCULIA",
        "nee_ajustes": [
            "Entregar una ficha con las tres ecuaciones del MRUV y un ejemplo resuelto.",
            "Usar colores para identificar datos, incógnita y unidad de medida.",
            "Permitir calculadora y descomponer cada problema en pasos numerados.",
            "Dar tiempo adicional y revisar la organización de los datos antes de calcular.",
        ],
    },
    {
        "id": 12,
        "slug": "caida-libre-y-lanzamiento-vertical",
        "tema": "Caída libre y lanzamiento vertical",
        "area": "Ciencias Naturales",
        "asignatura": "Física",
        "grado": "1ero BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #1: Movimiento",
        "bloque": "1",
        "subtemas": [
            "Caída libre.",
            "Lanzamiento vertical hacia arriba.",
        ],
        "objetivo": (
            "Explicar el movimiento de caída libre y de lanzamiento vertical mediante la "
            "aplicación de las ecuaciones del MRUV y la interpretación de datos "
            "experimentales, para comprender la influencia de la gravedad en el "
            "movimiento de los cuerpos."
        ),
        "destreza": "CN.F.5.1.1",
        "eje": "La protección del medio ambiente",
        "fecha": "Viernes, 4 de septiembre de 2026",
        "recursos": [
            "Texto de Física de 1.º BGU.",
            "Dos objetos de distinto peso y similar tamaño.",
            "Hoja de papel.",
            "Cinta métrica y cronómetro.",
            "Pizarra, marcadores, cuaderno y calculadora.",
        ],
        "experiencia": [
            "La docente solicita a los estudiantes soltar al mismo tiempo dos objetos de distinto peso y similar tamaño desde una misma altura.",
            "Luego, comparan la caída de una hoja de papel extendida y de la misma hoja arrugada.",
            "Cada grupo mide el tiempo de caída y registra sus observaciones.",
            "Los estudiantes comparan los resultados y discuten por qué algunos objetos caen de manera diferente.",
        ],
        "reflexion": [
            "¿Los dos objetos de distinto peso cayeron al mismo tiempo? ¿Por qué?",
            "¿Qué ocurre cuando la hoja de papel está extendida y qué ocurre cuando está arrugada?",
            "¿Qué papel cumple la resistencia del aire en la caída de los cuerpos?",
            "¿Qué aceleración actúa sobre un cuerpo en caída libre cerca de la superficie terrestre?",
        ],
        "conceptualizacion": [
            "La caída libre es el movimiento de un cuerpo que se deja caer y sobre el cual actúa únicamente la gravedad, despreciando la resistencia del aire.",
            "La aceleración de la gravedad es g = 9,8 m/s² y apunta hacia abajo.",
            "En caída libre se usan las ecuaciones del MRUV con v₀ = 0: v = g · t; y = ½ · g · t²; v² = 2 · g · y.",
            "En el lanzamiento vertical hacia arriba, la velocidad inicial es positiva y la aceleración es negativa; en el punto más alto la velocidad es cero.",
            "El tiempo de subida es igual al tiempo de bajada cuando el cuerpo regresa al mismo nivel.",
            "Se resuelve un ejemplo modelo y se establece una convención de signos clara.",
        ],
        "aplicacion": [
            "Se deja caer una piedra desde una altura de 45 m. Calcular el tiempo de caída y la velocidad con la que llega al suelo (g = 9,8 m/s²).",
            "Una pelota se lanza verticalmente hacia arriba con una velocidad de 20 m/s. Calcular el tiempo que tarda en alcanzar la altura máxima y la altura máxima.",
            "Resolver un ejercicio adicional de caída libre y comparar los resultados en parejas.",
            "Socializar los procedimientos y verificar el uso correcto de los signos.",
        ],
        "indicadores": [
            "Diferencia la caída libre del lanzamiento vertical y reconoce el efecto de la gravedad.",
            "Aplica las ecuaciones del MRUV a situaciones de caída libre y lanzamiento vertical.",
            "Interpreta el significado del signo de la velocidad y de la aceleración.",
            "Resuelve problemas y verifica la coherencia de los resultados.",
        ],
        "evaluacion_titulo": "Informe de laboratorio “La gravedad en acción”.",
        "evaluacion_pasos": [
            "Registrar los datos obtenidos en la experiencia de caída.",
            "Calcular el tiempo teórico de caída y compararlo con el tiempo medido.",
            "Resolver dos problemas de caída libre y uno de lanzamiento vertical.",
            "Explicar por qué la hoja extendida cae más lentamente que la arrugada.",
            "Concluir sobre el efecto de la gravedad y de la resistencia del aire.",
        ],
        "tecnica": "Observación directa y resolución de problemas.",
        "instrumento": "Lista de cotejo y rúbrica del informe.",
        "rubrica": [
            "Registra y organiza los datos de la experiencia.",
            "Aplica correctamente las ecuaciones de caída libre y lanzamiento vertical.",
            "Utiliza una convención de signos coherente y unidades del SI.",
            "Explica el efecto de la gravedad y de la resistencia del aire.",
            "Elabora conclusiones coherentes con los resultados.",
        ],
        "nee": "TDAH",
        "nee_ajustes": [
            "Realizar la experiencia en pasos cortos y con instrucciones visuales.",
            "Asignar un rol concreto a cada integrante del grupo.",
            "Entregar una ficha con las ecuaciones y una convención de signos destacada.",
            "Dar tiempo adicional y reforzar los avances durante el informe.",
        ],
    },
    {
        "id": 13,
        "slug": "tercera-ley-de-newton-accion-y-reaccion",
        "tema": "Tercera ley de Newton: acción y reacción",
        "area": "Ciencias Naturales",
        "asignatura": "Física",
        "grado": "1ero BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #2: Fuerzas",
        "bloque": "2",
        "subtemas": [
            "Tercera ley de Newton: acción y reacción.",
            "Pares de fuerzas en situaciones cotidianas.",
        ],
        "objetivo": (
            "Analizar la tercera ley de Newton mediante situaciones experimentales de "
            "interacción entre cuerpos, para identificar pares de fuerzas de acción y "
            "reacción y explicar su presencia en fenómenos cotidianos."
        ),
        "destreza": "CN.F.5.1.19",
        "eje": "La protección del medio ambiente",
        "fecha": "Miércoles, 9 de septiembre de 2026",
        "recursos": [
            "Texto de Física de 1.º BGU.",
            "Dos dinamómetros o balanzas de resorte.",
            "Dos estudiantes y una superficie lisa para la demostración.",
            "Globo y sorbete para el cohete de aire.",
            "Pizarra, marcadores, cuaderno y lápiz.",
        ],
        "experiencia": [
            "La docente organiza a los estudiantes en parejas y entrega dos dinamómetros enganchados entre sí.",
            "Un estudiante tira del dinamómetro A y otro del dinamómetro B; ambos observan las lecturas.",
            "Luego, dos estudiantes se colocan sobre superficies lisas, se empujan con las manos y observan cómo se mueven en sentidos opuestos.",
            "Un tercer grupo infla un globo, lo sujeta a un sorbete y lo suelta para observar el movimiento del globo.",
            "Cada grupo registra lo que ocurre con las fuerzas y con el movimiento de los cuerpos.",
        ],
        "reflexion": [
            "Cuando un estudiante tira del dinamómetro A, ¿qué ocurre con la lectura del dinamómetro B?",
            "¿Quién ejerce fuerza sobre quién cuando dos estudiantes se empujan?",
            "¿Por qué los dos estudiantes se mueven en sentidos opuestos?",
            "Si las fuerzas de acción y reacción son iguales y opuestas, ¿por qué no se cancelan?",
        ],
        "conceptualizacion": [
            "La tercera ley de Newton establece que a toda acción corresponde una reacción de igual magnitud y dirección opuesta, pero aplicada sobre un cuerpo diferente.",
            "Las fuerzas de acción y reacción no se cancelan porque actúan sobre cuerpos distintos.",
            "Ejemplos: al caminar, el pie empuja el suelo hacia atrás y el suelo empuja el pie hacia adelante; al nadar, el agua empuja al nadador; un cohete expulsa gases y los gases empujan el cohete.",
            "La docente modela el diagrama de cuerpo libre de dos cuerpos que interactúan y señala cada par de fuerzas.",
            "Los estudiantes elaboran un esquema con tres ejemplos cotidianos y identifican el par acción-reacción.",
        ],
        "aplicacion": [
            "Identificar el par de fuerzas de acción y reacción en cuatro situaciones: caminar, empujar una pared, saltar y un globo que se desinfla.",
            "Explicar por qué las fuerzas de un par acción-reacción no se suman como si actuaran sobre el mismo cuerpo.",
            "Representar mediante un esquema dos cuerpos que interactúan y señalar la dirección y el sentido de cada fuerza.",
            "Socializar las respuestas y corregir las ideas preconcebidas.",
        ],
        "indicadores": [
            "Identifica pares de fuerzas de acción y reacción en situaciones experimentales y cotidianas.",
            "Explica que las fuerzas de acción y reacción actúan sobre cuerpos diferentes y por eso no se cancelan.",
            "Representa mediante diagramas o esquemas la dirección y el sentido de las fuerzas.",
            "Justifica sus respuestas con argumentos basados en la tercera ley de Newton.",
        ],
        "evaluacion_titulo": "Actividad “Detectives de acción y reacción”.",
        "evaluacion_pasos": [
            "Cada equipo recibe seis tarjetas con situaciones cotidianas.",
            "Clasificar las tarjetas en pares de acción y reacción correctos.",
            "Explicar en cada caso cuál es el cuerpo que ejerce la fuerza y cuál la recibe.",
            "Señalar por qué las fuerzas no se cancelan.",
            "Presentar una situación propia y describir su par acción-reacción.",
            "Socializar las respuestas y argumentar con la tercera ley de Newton.",
        ],
        "tecnica": "Observación directa y análisis de argumentos.",
        "instrumento": "Lista de cotejo.",
        "rubrica": [
            "Identifica correctamente los pares de acción y reacción.",
            "Distingue el cuerpo que ejerce la fuerza del que la recibe.",
            "Explica por qué las fuerzas no se cancelan.",
            "Representa las fuerzas mediante esquemas claros.",
            "Argumenta sus respuestas con la tercera ley de Newton.",
        ],
        "nee": "TDAH",
        "nee_ajustes": [
            "Presentar una situación por tarjeta y trabajar una a la vez.",
            "Modelar el primer par acción-reacción antes del trabajo autónomo.",
            "Asignar roles breves y usar señales visuales para mantener el turno.",
            "Dar tiempo adicional y reforzar positivamente cada respuesta fundamentada.",
        ],
    },
    {
        "id": 14,
        "slug": "factorizacion-por-factor-comun-monomio",
        "tema": "Factorización por factor común monomio",
        "area": "Matemática",
        "asignatura": "Matemática",
        "grado": "10mo EGB",
        "paralelo": "A",
        "unidad": "Unidad #1: Nutrición y alimentación saludable",
        "bloque": "1",
        "subtemas": [
            "Máximo factor común numérico y literal.",
            "Factor común monomio.",
        ],
        "objetivo": (
            "Aplicar el procedimiento de factor común monomio para factorizar "
            "expresiones algebraicas, identificando el máximo factor común numérico y "
            "literal y verificando la equivalencia mediante la propiedad distributiva."
        ),
        "destreza": "M.4.1.33",
        "eje": "La protección del medio ambiente",
        "fecha": "Viernes, 11 de septiembre de 2026",
        "recursos": [
            "Guía de aprendizaje elaborada por la docente.",
            "Tarjetas con términos algebraicos.",
            "Pizarra y marcadores.",
            "Cuaderno, lápiz y calculadora.",
        ],
        "experiencia": [
            "La docente entrega a cada grupo tarjetas con los términos 6x², 9x y 12x³.",
            "Los estudiantes observan los coeficientes y las letras de cada término e intentan encontrar un factor que aparezca en todos.",
            "Cada grupo escribe el factor común que encontró y explica cómo lo obtuvo.",
            "Se comparan las respuestas y se identifican las coincidencias y diferencias.",
        ],
        "reflexion": [
            "¿Qué número divide al mismo tiempo a 6, 9 y 12?",
            "¿Qué potencia de x aparece en los tres términos?",
            "¿Cómo se obtiene el máximo factor común de una expresión algebraica?",
            "¿Cómo podemos comprobar que la factorización es correcta?",
        ],
        "conceptualizacion": [
            "El factor común monomio es el mayor monomio que divide exactamente a todos los términos de una expresión.",
            "Para encontrarlo, se calcula el máximo común divisor de los coeficientes y se toma la menor potencia de cada letra que aparezca en todos los términos.",
            "Ejemplo: 6x + 12 = 6(x + 2); el factor común es 6.",
            "Ejemplo: 8x³y² − 12x²y + 4xy = 4xy(2x²y − 3x + 1).",
            "El factor común se extrae dividiendo cada término entre él y se comprueba aplicando la propiedad distributiva.",
            "La docente modela dos ejemplos y los estudiantes registran los pasos en el cuaderno.",
        ],
        "aplicacion": [
            "Factorizar: 6x² + 9x.",
            "Factorizar: 12a³b² − 18a²b + 6ab.",
            "Factorizar: 15m⁴n² + 20m³n³ − 5m²n².",
            "Factorizar: 4x²y − 8xy² + 12xy.",
            "Comprobar cada factorización aplicando la propiedad distributiva.",
            "Resolver dos ejercicios adicionales propuestos por la docente.",
        ],
        "indicadores": [
            "Identifica el máximo factor común numérico y literal de una expresión algebraica.",
            "Aplica el procedimiento de factor común monomio de manera ordenada.",
            "Comprueba la equivalencia entre la expresión original y la factorizada.",
        ],
        "evaluacion_titulo": "Ficha “Factoriza y comprueba”.",
        "evaluacion_pasos": [
            "Resolver seis expresiones aplicando factor común monomio.",
            "Señalar el máximo factor común de cada expresión.",
            "Escribir la factorización completa.",
            "Comprobar cada resultado mediante la propiedad distributiva.",
            "Intercambiar la ficha con un compañero y revisar los procedimientos.",
        ],
        "tecnica": "Resolución de ejercicios algebraicos.",
        "instrumento": "Lista de cotejo y coevaluación.",
        "rubrica": [
            "Identifica el máximo factor común numérico y literal.",
            "Extrae correctamente el factor común de todos los términos.",
            "Escribe la factorización completa y ordenada.",
            "Comprueba la equivalencia mediante la propiedad distributiva.",
            "Corrige sus errores con base en la revisión entre pares.",
        ],
        "nee": "DISCALCULIA",
        "nee_ajustes": [
            "Presentar los coeficientes y las letras con colores diferentes.",
            "Entregar una tabla para calcular el MCD y la menor potencia de cada letra.",
            "Resolver el primer ejercicio de forma conjunta y dejar los demás como práctica guiada.",
            "Permitir calculadora y dar tiempo adicional.",
        ],
    },
    {
        "id": 15,
        "slug": "factorizacion-por-diferencia-de-cuadrados",
        "tema": "Factorización por diferencia de cuadrados",
        "area": "Matemática",
        "asignatura": "Matemática",
        "grado": "10mo EGB",
        "paralelo": "A",
        "unidad": "Unidad #1: Nutrición y alimentación saludable",
        "bloque": "1",
        "subtemas": [
            "Producto notable (a + b)(a − b).",
            "Diferencia de cuadrados.",
        ],
        "objetivo": (
            "Reconocer y factorizar diferencias de cuadrados aplicando el producto "
            "notable (a + b)(a − b) = a² − b², para simplificar expresiones algebraicas "
            "y resolver ejercicios de verificación."
        ),
        "destreza": "M.4.1.33",
        "eje": "La protección del medio ambiente",
        "fecha": "Miércoles, 16 de septiembre de 2026",
        "recursos": [
            "Guía de aprendizaje elaborada por la docente.",
            "Cuadrados de papel de diferentes tamaños.",
            "Tijeras y regla.",
            "Pizarra, marcadores, cuaderno y lápiz.",
        ],
        "experiencia": [
            "La docente entrega a cada grupo un cuadrado de papel de lado a y un cuadrado de lado b, con a > b.",
            "Los estudiantes recortan el cuadrado pequeño de una esquina del cuadrado grande y observan la figura restante.",
            "Se les pide reorganizar la figura restante para formar un rectángulo y escribir sus dimensiones.",
            "Los estudiantes comparan el área original a² − b² con el área del rectángulo (a + b)(a − b).",
        ],
        "reflexion": [
            "¿Qué área queda cuando se quita el cuadrado pequeño?",
            "¿Qué dimensiones tiene el rectángulo que se forma al reorganizar la figura?",
            "¿Qué relación existe entre a² − b² y (a + b)(a − b)?",
            "¿Qué condiciones debe cumplir una expresión para ser una diferencia de cuadrados?",
        ],
        "conceptualizacion": [
            "El producto de la suma por la diferencia de dos términos es igual a la diferencia de sus cuadrados: (a + b)(a − b) = a² − b².",
            "Una diferencia de cuadrados es un binomio formado por dos términos que se restan y que tienen raíz cuadrada exacta.",
            "Para factorizar: se extrae la raíz cuadrada de cada término y se escribe el producto de la suma por la diferencia.",
            "Ejemplo: 9x² − 16 = (3x + 4)(3x − 4).",
            "Ejemplo: 25a⁴ − 49b² = (5a² + 7b)(5a² − 7b).",
            "La comprobación se realiza multiplicando los binomios y verificando que se obtiene la expresión original.",
        ],
        "aplicacion": [
            "Factorizar: x² − 9.",
            "Factorizar: 4y² − 25.",
            "Factorizar: 16a² − 81b².",
            "Factorizar: 1 − 49m².",
            "Comprobar cada factorización multiplicando los binomios.",
            "Resolver un ejercicio adicional con coeficientes y potencias mayores.",
        ],
        "indicadores": [
            "Reconoce una diferencia de cuadrados por sus características.",
            "Extrae correctamente la raíz cuadrada de cada término.",
            "Factoriza la expresión como producto de la suma por la diferencia.",
            "Comprueba la equivalencia entre la expresión original y la factorizada.",
        ],
        "evaluacion_titulo": "Rompecabezas algebraico de diferencias de cuadrados.",
        "evaluacion_pasos": [
            "Cada equipo recibe tarjetas con expresiones factorizadas y desarrolladas.",
            "Emparejar cada diferencia de cuadrados con su factorización correspondiente.",
            "Explicar por qué cada pareja es correcta.",
            "Comprobar una de las parejas mediante multiplicación.",
            "Presentar el rompecabezas completo y justificar las decisiones.",
        ],
        "tecnica": "Observación directa mediante juego didáctico.",
        "instrumento": "Lista de cotejo.",
        "rubrica": [
            "Identifica las expresiones que son diferencia de cuadrados.",
            "Extrae correctamente las raíces cuadradas de los términos.",
            "Empareja cada expresión con su factorización.",
            "Comprueba la equivalencia mediante la multiplicación.",
            "Explica y justifica el procedimiento utilizado.",
        ],
        "nee": "TDAH",
        "nee_ajustes": [
            "Presentar pocas tarjetas por ronda y aumentar progresivamente.",
            "Usar colores para señalar los términos al cuadrado.",
            "Modelar un emparejamiento completo antes de continuar.",
            "Dar tiempo adicional y reforzar cada acierto.",
        ],
    },
    {
        "id": 16,
        "slug": "suma-y-resta-en-notacion-cientifica",
        "tema": "Suma y resta en notación científica",
        "area": "Matemática",
        "asignatura": "Matemática",
        "grado": "10mo EGB",
        "paralelo": "A",
        "unidad": "Unidad #1: Nutrición y alimentación saludable",
        "bloque": "1",
        "subtemas": [
            "Igualación de exponentes.",
            "Adición y sustracción en notación científica.",
        ],
        "objetivo": (
            "Aplicar la suma y resta de números en notación científica igualando "
            "exponentes, para resolver operaciones con cantidades muy grandes o pequeñas "
            "y expresar los resultados correctamente."
        ),
        "destreza": "M.4.1.34",
        "eje": "La protección del medio ambiente",
        "fecha": "Viernes, 18 de septiembre de 2026",
        "recursos": [
            "Guía de aprendizaje elaborada por la docente.",
            "Pizarra y marcadores.",
            "Cuaderno, lápiz y calculadora.",
            "Tarjetas con datos científicos.",
        ],
        "experiencia": [
            "La docente presenta la distancia media de la Tierra al Sol (1,5 × 10¹¹ m) y la distancia media de la Tierra a la Luna (3,8 × 10⁸ m).",
            "Los estudiantes intentan sumar y restar ambas cantidades usando notación científica.",
            "Comparan sus procedimientos y observan que los exponentes son diferentes.",
            "Se discute qué debe hacerse antes de sumar o restar los coeficientes.",
        ],
        "reflexion": [
            "¿Se pueden sumar directamente los coeficientes cuando los exponentes son diferentes? ¿Por qué?",
            "¿Qué debe igualarse antes de sumar o restar?",
            "¿Cómo se ajusta el resultado para que quede en notación científica correcta?",
            "¿En qué situaciones cotidianas resulta útil sumar o restar cantidades en notación científica?",
        ],
        "conceptualizacion": [
            "Para sumar o restar números en notación científica, primero se igualan los exponentes de las potencias de base 10.",
            "Se elige el exponente mayor o menor y se desplaza la coma decimal del coeficiente tantos lugares como sea necesario.",
            "Luego se suman o restan los coeficientes y se conserva la potencia de base 10.",
            "Si el resultado no está entre 1 y 10, se ajusta moviendo la coma decimal y modificando el exponente.",
            "Ejemplo: 3,2 × 10⁵ + 4,7 × 10⁴ = 3,2 × 10⁵ + 0,47 × 10⁵ = 3,67 × 10⁵.",
            "Ejemplo: 8,5 × 10⁻³ − 2,1 × 10⁻³ = 6,4 × 10⁻³.",
        ],
        "aplicacion": [
            "Resolver: 5,6 × 10⁶ + 2,3 × 10⁵.",
            "Resolver: 9,1 × 10⁻⁴ − 3,4 × 10⁻⁵.",
            "Resolver: 1,25 × 10⁸ + 7,5 × 10⁷ − 2,0 × 10⁷.",
            "Resolver un problema contextual con distancias astronómicas.",
            "Comprobar los resultados con la calculadora y expresarlos correctamente.",
        ],
        "indicadores": [
            "Reconoce cuándo es necesario igualar exponentes antes de sumar o restar.",
            "Iguala exponentes desplazando la coma decimal de manera correcta.",
            "Suma y resta coeficientes y expresa el resultado en notación científica.",
            "Verifica los resultados en contextos con cantidades muy grandes o pequeñas.",
        ],
        "evaluacion_titulo": "Situaciones “Presupuesto científico”.",
        "evaluacion_pasos": [
            "Leer tres situaciones con datos en notación científica.",
            "Identificar si se debe sumar o restar y si los exponentes son iguales.",
            "Igualar los exponentes y realizar la operación.",
            "Expresar el resultado en notación científica correcta.",
            "Explicar el significado del resultado dentro de la situación.",
        ],
        "tecnica": "Resolución de problemas contextualizados.",
        "instrumento": "Lista de cotejo.",
        "rubrica": [
            "Identifica la operación y los exponentes involucrados.",
            "Iguala correctamente los exponentes.",
            "Suma o resta los coeficientes sin errores de signo.",
            "Expresa el resultado en notación científica correcta.",
            "Interpreta el resultado en el contexto del problema.",
        ],
        "nee": "DISCALCULIA",
        "nee_ajustes": [
            "Entregar una ficha con el procedimiento paso a paso y un ejemplo resuelto.",
            "Usar colores para marcar exponentes y coeficientes.",
            "Permitir calculadora científica y verificar cada paso.",
            "Dar tiempo adicional y reducir la cantidad de ejercicios por ronda.",
        ],
    },
    {
        "id": 17,
        "slug": "ley-de-gravitacion-universal",
        "tema": "Ley de gravitación universal",
        "area": "Ciencias Naturales",
        "asignatura": "Física",
        "grado": "3ero BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #1: Mecánica 1",
        "bloque": "1",
        "subtemas": [
            "Ley de gravitación universal.",
            "Campo gravitacional.",
        ],
        "objetivo": (
            "Analizar la ley de gravitación universal de Newton mediante la "
            "interpretación de su ecuación y la resolución de problemas, para explicar "
            "la interacción entre cuerpos y el concepto de campo gravitacional."
        ),
        "destreza": "CN.F.5.4.2",
        "eje": "La protección del medio ambiente",
        "fecha": "Miércoles, 23 de septiembre de 2026",
        "recursos": [
            "Texto de Física de 3.º BGU.",
            "Pizarra y marcadores.",
            "Cuaderno, lápiz y calculadora científica.",
            "Video o simulación sobre la gravitación y las órbitas.",
        ],
        "experiencia": [
            "La docente solicita a los estudiantes soltar un objeto desde cierta altura y observar su caída.",
            "Luego, presenta un video o simulación del movimiento de la Luna alrededor de la Tierra y de los planetas alrededor del Sol.",
            "Los estudiantes comparan ambos fenómenos y registran semejanzas y diferencias.",
            "Se plantea la pregunta: ¿qué hace que los cuerpos se atraigan a distancia?",
        ],
        "reflexion": [
            "¿Por qué los objetos caen hacia la Tierra?",
            "¿Por qué la Luna no cae sobre la Tierra de la misma manera que una piedra?",
            "¿La Tierra atrae a la Luna y la Luna atrae a la Tierra? ¿Cómo lo sabes?",
            "¿Qué es un campo gravitacional y cómo se representa?",
        ],
        "conceptualizacion": [
            "La ley de gravitación universal establece que todos los cuerpos se atraen con una fuerza directamente proporcional al producto de sus masas e inversamente proporcional al cuadrado de la distancia que los separa.",
            "La ecuación es F = G · (m₁ · m₂)/r², donde G = 6,67 × 10⁻¹¹ N·m²/kg².",
            "La fuerza gravitacional es siempre de atracción y actúa a lo largo de la línea que une los centros de los cuerpos.",
            "El campo gravitacional es la región del espacio en la que un cuerpo experimenta una fuerza gravitacional; su intensidad es g = G · M/r².",
            "La ley explica las órbitas planetarias y se relaciona con las leyes de Kepler.",
            "En la superficie terrestre, la intensidad del campo gravitacional es aproximadamente 9,8 N/kg, valor que coincide con la aceleración de la gravedad.",
        ],
        "aplicacion": [
            "Calcular la fuerza gravitacional entre la Tierra y un satélite de 500 kg que orbita a 400 km de altura.",
            "Calcular la intensidad del campo gravitacional en la superficie de Marte.",
            "Explicar por qué la fuerza gravitacional disminuye rápidamente al aumentar la distancia.",
            "Comparar la fuerza entre la Tierra y la Luna con la fuerza entre la Tierra y el Sol.",
            "Socializar los procedimientos y verificar las unidades.",
        ],
        "indicadores": [
            "Interpreta el enunciado y la ecuación de la ley de gravitación universal.",
            "Aplica la ecuación para calcular fuerzas gravitacionales y campos gravitacionales.",
            "Explica el concepto de campo gravitacional y su relación con las órbitas.",
            "Resuelve problemas y verifica la coherencia de los resultados.",
        ],
        "evaluacion_titulo": "Problemas “La gravedad en acción”.",
        "evaluacion_pasos": [
            "Identificar los datos de masa y distancia en cada problema.",
            "Aplicar la ecuación F = G · (m₁ · m₂)/r².",
            "Calcular la fuerza gravitacional y expresar el resultado con unidades correctas.",
            "Calcular un campo gravitacional y explicar su significado.",
            "Comparar los resultados y justificar por qué cambian al variar la distancia.",
        ],
        "tecnica": "Resolución de problemas.",
        "instrumento": "Lista de cotejo.",
        "rubrica": [
            "Identifica correctamente los datos y las unidades.",
            "Aplica la ecuación de gravitación universal.",
            "Realiza los cálculos con orden y expresa el resultado con unidades.",
            "Explica el concepto de campo gravitacional.",
            "Interpreta y compara los resultados en contexto.",
        ],
        "nee": "TDAH",
        "nee_ajustes": [
            "Presentar un solo problema por vez con los datos resaltados.",
            "Entregar una ficha con la ecuación y las constantes.",
            "Usar colores para distinguir masa, distancia y fuerza.",
            "Dar tiempo adicional y verificar los cálculos intermedios.",
        ],
    },
    {
        "id": 18,
        "slug": "primera-ley-de-kepler",
        "tema": "Primera ley de Kepler",
        "area": "Ciencias Naturales",
        "asignatura": "Física",
        "grado": "3ero BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #1: Mecánica 1",
        "bloque": "1",
        "subtemas": [
            "Primera ley de Kepler: ley de las órbitas.",
            "Elementos de la elipse.",
        ],
        "objetivo": (
            "Explicar la primera ley de Kepler mediante la observación de simuladores y "
            "el análisis de órbitas elípticas, para comprender que los planetas giran "
            "alrededor del Sol en elipses con el Sol en uno de sus focos."
        ),
        "destreza": "CN.F.5.4.2",
        "eje": "La protección del medio ambiente",
        "fecha": "Viernes, 25 de septiembre de 2026",
        "recursos": [
            "Texto de Física de 3.º BGU.",
            "Cartón, dos chinchetas, piola y lápiz.",
            "Regla y transportador.",
            "Pizarra, marcadores y cuaderno.",
            "Simulador de órbitas planetarias.",
        ],
        "experiencia": [
            "La docente entrega a cada grupo un cartón, dos chinchetas, una piola y un lápiz.",
            "Los estudiantes fijan las chinchetas separadas, atan la piola y dibujan una elipse manteniendo la cuerda tensa.",
            "Identifican los dos focos, el eje mayor, el eje menor y el centro de la elipse.",
            "Observan en un simulador cómo el Sol ocupa uno de los focos de la órbita de un planeta.",
        ],
        "reflexion": [
            "¿La figura que dibujaron es un círculo o una elipse?",
            "¿Dónde se ubican los dos focos de la elipse?",
            "Si el Sol está en uno de los focos, ¿la distancia entre el planeta y el Sol es siempre la misma?",
            "¿Por qué las órbitas planetarias no son círculos perfectos?",
        ],
        "conceptualizacion": [
            "La primera ley de Kepler establece que los planetas describen órbitas elípticas alrededor del Sol, con el Sol situado en uno de los focos.",
            "Una elipse es el conjunto de puntos cuya suma de distancias a dos focos es constante.",
            "Los elementos principales de la elipse son los focos, el eje mayor, el eje menor, el centro y la excentricidad.",
            "La excentricidad mide qué tan alargada es la elipse; si es cercana a 0, la órbita es casi circular.",
            "La docente explica la diferencia entre el modelo copernicano de órbitas circulares y el modelo kepleriano de órbitas elípticas.",
            "Los estudiantes registran el enunciado y un esquema de la elipse con sus elementos.",
        ],
        "aplicacion": [
            "Identificar los focos, ejes y centro en el dibujo de la elipse realizada.",
            "Calcular la excentricidad de una órbita con eje mayor 10 cm y distancia focal 2 cm.",
            "Comparar la excentricidad de la órbita terrestre con la de un cometa.",
            "Explicar por qué la distancia Tierra-Sol cambia a lo largo del año.",
            "Socializar los resultados y corregir las interpretaciones.",
        ],
        "indicadores": [
            "Reconoce las características de una órbita elíptica y sus elementos.",
            "Explica la primera ley de Kepler con sus propias palabras.",
            "Calcula e interpreta la excentricidad de una elipse.",
            "Relaciona la posición del Sol en un foco con la variación de la distancia al planeta.",
        ],
        "evaluacion_titulo": "Actividad “Constructor de órbitas”.",
        "evaluacion_pasos": [
            "Dibujar una elipse con dos focos y señalar sus elementos.",
            "Explicar dónde se ubica el Sol y qué implica para la órbita.",
            "Calcular la excentricidad de la elipse dibujada.",
            "Comparar la órbita dibujada con la de un planeta del sistema solar.",
            "Presentar el esquema y justificar las respuestas.",
        ],
        "tecnica": "Observación directa y análisis de producciones.",
        "instrumento": "Lista de cotejo.",
        "rubrica": [
            "Dibuja y rotula correctamente los elementos de la elipse.",
            "Explica la primera ley de Kepler.",
            "Calcula la excentricidad y la interpreta.",
            "Relaciona la posición del Sol con la forma de la órbita.",
            "Presenta y justifica su esquema con claridad.",
        ],
        "nee": "DISLEXIA",
        "nee_ajustes": [
            "Leer las instrucciones en voz alta y acompañar con un esquema del proceso.",
            "Permitir respuestas orales o mediante el dibujo rotulado.",
            "Usar textos breves y letra amplia.",
            "Dar tiempo adicional y evitar la lectura frente a la clase.",
        ],
    },
    {
        "id": 19,
        "slug": "fuerza-centripeta-en-curvas-y-peraltes",
        "tema": "Fuerza centrípeta en curvas y peraltes",
        "area": "Ciencias Naturales",
        "asignatura": "Física",
        "grado": "2do BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #1: El Movimiento",
        "bloque": "1",
        "subtemas": [
            "Fuerza centrípeta en una curva plana.",
            "Peraltes y ángulo de inclinación.",
        ],
        "objetivo": (
            "Analizar la fuerza centrípeta que actúa sobre un vehículo al tomar una "
            "curva, mediante el estudio de curvas planas y peraltadas, para explicar "
            "las condiciones de seguridad y aplicar la relación tan θ = v²/(r · g) en "
            "la resolución de problemas."
        ),
        "destreza": "CN.F.5.1.12",
        "eje": "La protección del medio ambiente",
        "fecha": "Miércoles, 30 de septiembre de 2026",
        "recursos": [
            "Texto de Física de 2.º BGU.",
            "Pista circular de juguete o carrito pequeño.",
            "Cinta métrica y cronómetro.",
            "Pizarra, marcadores, cuaderno y calculadora.",
            "Ficha con fórmulas y esquema de fuerzas.",
        ],
        "experiencia": [
            "La docente organiza a los estudiantes en grupos y les entrega una pista circular y un carrito pequeño.",
            "Cada grupo hace girar el carrito a distintas rapideces y observa qué ocurre cuando aumenta la velocidad.",
            "Luego, inclinan ligeramente la pista y repiten la experiencia para comparar la estabilidad del carrito.",
            "Los estudiantes registran sus observaciones sobre la velocidad, la inclinación y la tendencia a salir de la curva.",
        ],
        "reflexion": [
            "¿Qué fuerza mantiene al carrito en la trayectoria circular?",
            "¿Qué ocurre con la fuerza necesaria cuando aumenta la velocidad?",
            "¿Por qué las carreteras y las pistas de carreras tienen curvas peraltadas?",
            "¿Qué relación existe entre el ángulo de peralte, la velocidad y el radio de la curva?",
        ],
        "conceptualizacion": [
            "En una curva plana, la fuerza de rozamiento estático entre los neumáticos y el pavimento proporciona la fuerza centrípeta necesaria: Fc = m · v²/r.",
            "Si la velocidad es demasiado alta, el rozamiento no alcanza a mantener el vehículo en la curva y este tiende a salir por la tangente.",
            "En una curva peraltada, la componente horizontal de la fuerza normal contribuye a la fuerza centrípeta.",
            "Para una curva peraltada sin rozamiento, la velocidad segura se obtiene de tan θ = v²/(r · g), donde θ es el ángulo de peralte.",
            "El ángulo de peralte depende de la velocidad y del radio: a mayor velocidad o menor radio, se requiere un ángulo mayor para mantener la misma seguridad.",
            "Los estudiantes elaboran un diagrama de fuerzas para una curva plana y otra peraltada.",
        ],
        "aplicacion": [
            "Calcular la fuerza centrípeta de un automóvil de 1000 kg que toma una curva de 40 m de radio a 20 m/s.",
            "Determinar la velocidad máxima segura en una curva peraltada a 10° con radio de 80 m, sin considerar rozamiento.",
            "Explicar por qué un peralte mal diseñado puede ser peligroso a baja velocidad.",
            "Comparar los resultados en parejas y socializar los procedimientos.",
        ],
        "indicadores": [
            "Identifica la fuerza centrípeta y su dirección en una curva plana y en una peraltada.",
            "Aplica la relación Fc = m · v²/r en la resolución de problemas.",
            "Utiliza la expresión tan θ = v²/(r · g) para analizar curvas peraltadas.",
            "Explica la importancia del peralte y de la velocidad en la seguridad vial.",
        ],
        "evaluacion_titulo": "Ficha “Curvas seguras”.",
        "evaluacion_pasos": [
            "Leer dos situaciones: una curva plana y una curva peraltada.",
            "Elaborar el diagrama de fuerzas de cada situación.",
            "Calcular la fuerza centrípeta o la velocidad segura según corresponda.",
            "Interpretar los resultados en términos de seguridad vial.",
            "Proponer una medida para reducir el riesgo al tomar la curva.",
        ],
        "tecnica": "Resolución de problemas y análisis de diagramas.",
        "instrumento": "Lista de cotejo.",
        "rubrica": [
            "Identifica la fuerza centrípeta y su dirección.",
            "Elabora correctamente el diagrama de fuerzas.",
            "Aplica las fórmulas Fc = m · v²/r y tan θ = v²/(r · g).",
            "Realiza los cálculos con unidades coherentes.",
            "Interpreta los resultados y propone medidas de seguridad.",
        ],
        "nee": "DISCALCULIA",
        "nee_ajustes": [
            "Entregar una ficha con las fórmulas despejadas y un ejemplo resuelto.",
            "Usar colores para distinguir masa, velocidad, radio y ángulo.",
            "Permitir calculadora y resolver un cálculo por vez.",
            "Dar tiempo adicional y revisar la sustitución de datos antes de operar.",
        ],
    },
    {
        "id": 20,
        "slug": "sistemas-de-ecuaciones-2x2-por-sustitucion",
        "tema": "Sistemas de ecuaciones 2x2 por sustitución",
        "area": "Matemática",
        "asignatura": "Matemática",
        "grado": "2do BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #1: Sistemas de ecuaciones lineales y probabilidad",
        "bloque": "1",
        "subtemas": [
            "Método de sustitución.",
            "Sistemas compatibles determinados, indeterminados e incompatibles.",
        ],
        "objetivo": (
            "Resolver sistemas de dos ecuaciones lineales con dos incógnitas mediante "
            "el método de sustitución, despejando una variable y verificando la "
            "solución obtenida en ambas ecuaciones."
        ),
        "destreza": "M.5.1.6",
        "eje": "La formación de una ciudadanía democrática",
        "fecha": "Viernes, 2 de octubre de 2026",
        "recursos": [
            "Texto de Matemática de 2.º BGU.",
            "Pizarra y marcadores.",
            "Cuaderno, lápiz y calculadora.",
            "Tarjetas con situaciones de compras y mezclas.",
        ],
        "experiencia": [
            "La docente presenta una situación: en la tienda escolar, 3 jugos y 2 sándwiches cuestan $7, mientras que 1 jugo y 1 sándwich cuestan $3.",
            "Los estudiantes proponen estrategias para encontrar el precio de cada producto.",
            "En parejas, escriben las ecuaciones que representan la situación y comparan sus propuestas.",
            "La docente registra en la pizarra las distintas estrategias planteadas por los estudiantes.",
        ],
        "reflexion": [
            "¿Qué representan las incógnitas en la situación planteada?",
            "¿Por qué se necesitan dos ecuaciones para encontrar dos valores desconocidos?",
            "¿Qué significa despejar una variable y sustituirla en la otra ecuación?",
            "¿Cómo podemos comprobar que los valores encontrados son correctos?",
        ],
        "conceptualizacion": [
            "Un sistema de dos ecuaciones lineales con dos incógnitas se escribe como a₁x + b₁y = c₁ y a₂x + b₂y = c₂.",
            "El método de sustitución consiste en despejar una incógnita en una ecuación y reemplazarla en la otra.",
            "Pasos: despejar una variable, sustituir en la otra ecuación, resolver la ecuación resultante y calcular el valor de la otra variable.",
            "La solución se verifica reemplazando los valores en ambas ecuaciones originales.",
            "Un sistema puede ser compatible determinado (una solución), compatible indeterminado (infinitas soluciones) o incompatible (ninguna solución).",
            "La docente resuelve un ejemplo modelo y los estudiantes registran los pasos en el cuaderno.",
        ],
        "aplicacion": [
            "Resolver por sustitución: x + y = 10; 2x − y = 2.",
            "Resolver por sustitución: 3x + 2y = 12; x − y = 1.",
            "Resolver por sustitución: 2x + 3y = 7; 4x + 6y = 14 e interpretar el resultado.",
            "Plantear y resolver un problema de compras con dos incógnitas.",
            "Comprobar cada solución sustituyendo en las ecuaciones originales.",
        ],
        "indicadores": [
            "Plantea sistemas de dos ecuaciones lineales a partir de situaciones cotidianas.",
            "Aplica correctamente el método de sustitución para resolver sistemas 2x2.",
            "Verifica la solución obtenida en ambas ecuaciones.",
            "Interpreta el tipo de solución de un sistema según su contexto.",
        ],
        "evaluacion_titulo": "Galería de problemas “El precio justo”.",
        "evaluacion_pasos": [
            "Cada equipo recibe una tarjeta con una situación de compras o mezclas.",
            "Definir las incógnitas y plantear el sistema de ecuaciones.",
            "Resolver el sistema por sustitución mostrando cada paso.",
            "Comprobar la solución en las dos ecuaciones originales.",
            "Presentar el resultado y explicar su significado en la situación.",
        ],
        "tecnica": "Resolución de problemas contextualizados.",
        "instrumento": "Rúbrica de presentación y lista de cotejo.",
        "rubrica": [
            "Define correctamente las incógnitas y plantea el sistema.",
            "Despeja y sustituye de forma ordenada.",
            "Resuelve la ecuación resultante sin errores de signo.",
            "Comprueba la solución en ambas ecuaciones.",
            "Explica el resultado en el contexto del problema.",
        ],
        "nee": "TDAH",
        "nee_ajustes": [
            "Presentar los pasos del método en una tarjeta numerada.",
            "Modelar el primer sistema completo antes del trabajo autónomo.",
            "Usar colores para señalar la variable despejada.",
            "Dar tiempo adicional y verificar cada paso antes de continuar.",
        ],
    },
    {
        "id": 21,
        "slug": "suma-de-matrices-y-producto-por-escalar",
        "tema": "Suma de matrices y producto por escalar",
        "area": "Matemática",
        "asignatura": "Matemática",
        "grado": "2do BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #2: Matrices y determinantes",
        "bloque": "2",
        "subtemas": [
            "Adición de matrices.",
            "Producto de un escalar por una matriz.",
        ],
        "objetivo": (
            "Realizar operaciones de adición y producto por un escalar entre matrices "
            "de orden 2x2, aplicando las propiedades de los números reales y "
            "utilizando matrices para organizar y analizar información."
        ),
        "destreza": "M.5.1.15",
        "eje": "La formación de una ciudadanía democrática",
        "fecha": "Miércoles, 7 de octubre de 2026",
        "recursos": [
            "Texto de Matemática de 2.º BGU.",
            "Pizarra y marcadores.",
            "Cuaderno, lápiz y calculadora.",
            "Tarjetas con datos de inventario.",
            "Hoja de trabajo con matrices.",
        ],
        "experiencia": [
            "La docente presenta una tabla de inventario de dos sucursales con las ventas de lunes y martes.",
            "Los estudiantes organizan los datos en filas y columnas y comparan las tablas.",
            "Se pregunta cómo podrían obtener el total de ventas de ambas sucursales en un solo arreglo.",
            "Los estudiantes proponen sumar los valores correspondientes y representan el resultado.",
        ],
        "reflexion": [
            "¿Qué información representa cada fila y cada columna de la tabla?",
            "¿Qué condiciones deben cumplir dos matrices para poder sumarse?",
            "¿Qué significa multiplicar una matriz por un número real?",
            "¿En qué situaciones cotidianas resulta útil organizar datos en matrices?",
        ],
        "conceptualizacion": [
            "Una matriz es un arreglo rectangular de números organizado en filas y columnas; su orden se indica como m × n.",
            "Dos matrices se pueden sumar si tienen el mismo orden; se suman los elementos que ocupan la misma posición.",
            "El producto de un escalar k por una matriz A se obtiene multiplicando cada elemento de A por k.",
            "Propiedades: A + B = B + A; (A + B) + C = A + (B + C); k(A + B) = kA + kB.",
            "La matriz nula es el elemento neutro de la suma y la matriz opuesta permite restar matrices.",
            "La docente resuelve dos ejemplos en la pizarra y señala el orden de las matrices.",
        ],
        "aplicacion": [
            "Dadas A = [[2, 3], [1, 4]] y B = [[5, −1], [2, 3]], calcular A + B.",
            "Calcular 3A y −2B con las matrices anteriores.",
            "Calcular 2A − B y verificar el orden de la matriz resultante.",
            "Resolver un problema de inventario usando suma de matrices y producto por escalar.",
            "Socializar los procedimientos y comparar resultados en parejas.",
        ],
        "indicadores": [
            "Identifica el orden de una matriz y la posición de sus elementos.",
            "Suma matrices del mismo orden correctamente.",
            "Multiplica una matriz por un escalar aplicando la propiedad distributiva.",
            "Utiliza matrices para organizar y resolver situaciones cotidianas.",
        ],
        "evaluacion_titulo": "Actividad “Inventario en matrices”.",
        "evaluacion_pasos": [
            "Organizar los datos de dos sucursales en matrices de orden 2x2.",
            "Calcular la matriz total de ventas mediante la suma.",
            "Aplicar un factor de incremento usando el producto por escalar.",
            "Interpretar el significado de cada elemento de la matriz resultante.",
            "Presentar el procedimiento y verificar los cálculos.",
        ],
        "tecnica": "Resolución de ejercicios y aplicación contextual.",
        "instrumento": "Lista de cotejo.",
        "rubrica": [
            "Identifica el orden y los elementos de cada matriz.",
            "Suma correctamente matrices del mismo orden.",
            "Multiplica por un escalar sin omitir elementos.",
            "Interpreta la matriz resultante en el contexto.",
            "Presenta el procedimiento de forma ordenada.",
        ],
        "nee": "DISCALCULIA",
        "nee_ajustes": [
            "Entregar matrices con casillas amplias y colores por posición.",
            "Señalar con una flecha la operación que se realiza en cada elemento.",
            "Permitir calculadora y verificar los signos negativos.",
            "Dar tiempo adicional y revisar la matriz resultante antes de interpretar.",
        ],
    },
    {
        "id": 22,
        "slug": "funcion-cuadratica-vertice-y-grafica",
        "tema": "Función cuadrática: vértice y gráfica",
        "area": "Matemática",
        "asignatura": "Matemática",
        "grado": "3ero BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #2: Funciones reales",
        "bloque": "2",
        "subtemas": [
            "Forma general de la función cuadrática.",
            "Vértice, eje de simetría y concavidad.",
            "Gráfica de la parábola.",
        ],
        "objetivo": (
            "Analizar la función cuadrática f(x) = ax² + bx + c mediante el cálculo del "
            "vértice, el eje de simetría y la elaboración de su gráfica, para "
            "interpretar el comportamiento de fenómenos modelados con parábolas."
        ),
        "destreza": "M.5.1.31",
        "eje": "La protección del medio ambiente",
        "fecha": "Viernes, 9 de octubre de 2026",
        "recursos": [
            "Texto de Matemática de 3.º BGU.",
            "Pizarra y marcadores.",
            "Cuaderno, lápiz y calculadora.",
            "Papel milimetrado o graficador digital.",
            "Ficha con tablas de valores.",
        ],
        "experiencia": [
            "La docente presenta la trayectoria de una pelota lanzada al aire y proyecta una imagen de la parábola que describe.",
            "Los estudiantes observan la forma de la curva y responden qué altura alcanza la pelota y en qué punto alcanza su máximo.",
            "En parejas, comparan la trayectoria con la gráfica de una función cuadrática.",
            "La docente solicita estimar el punto más alto y el punto donde la pelota toca el suelo.",
        ],
        "reflexion": [
            "¿Qué forma tiene la trayectoria de la pelota?",
            "¿Qué representa el punto más alto de la curva?",
            "¿Cómo cambia la parábola si el coeficiente a es positivo o negativo?",
            "¿Qué relación existe entre la ecuación de la función y la forma de su gráfica?",
        ],
        "conceptualizacion": [
            "La función cuadrática tiene la forma f(x) = ax² + bx + c, con a ≠ 0.",
            "Su gráfica es una parábola; si a > 0 se abre hacia arriba y si a < 0 se abre hacia abajo.",
            "El vértice se calcula con xᵥ = −b/(2a) y yᵥ = f(xᵥ).",
            "El eje de simetría es la recta vertical x = −b/(2a).",
            "Las intersecciones con el eje x se obtienen resolviendo ax² + bx + c = 0; la intersección con el eje y es el punto (0, c).",
            "El valor máximo o mínimo de la parábola es la ordenada del vértice y depende de la concavidad: si a > 0 hay mínimo y si a < 0 hay máximo.",
        ],
        "aplicacion": [
            "Determinar el vértice, el eje de simetría y la concavidad de f(x) = x² − 6x + 5.",
            "Graficar f(x) = −x² + 4x − 3 e identificar el valor máximo.",
            "Calcular las intersecciones con los ejes de g(x) = x² − 2x − 8.",
            "Interpretar un problema de altura máxima de un proyectil modelado por una función cuadrática.",
            "Comparar las gráficas y socializar los resultados.",
        ],
        "indicadores": [
            "Identifica los coeficientes a, b y c de una función cuadrática.",
            "Calcula el vértice y el eje de simetría correctamente.",
            "Elabora la gráfica de una parábola a partir de una tabla de valores.",
            "Interpreta el vértice y las intersecciones en situaciones reales.",
        ],
        "evaluacion_titulo": "Actividad “Diseña una parábola”.",
        "evaluacion_pasos": [
            "Seleccionar una función cuadrática de la ficha de trabajo.",
            "Identificar la concavidad y calcular el vértice y el eje de simetría.",
            "Completar una tabla de valores y graficar la parábola.",
            "Señalar las intersecciones con los ejes y el rango de la función.",
            "Explicar cómo se relaciona la gráfica con la situación modelada.",
        ],
        "tecnica": "Resolución de ejercicios y análisis gráfico.",
        "instrumento": "Rúbrica de gráfica y lista de cotejo.",
        "rubrica": [
            "Identifica correctamente los coeficientes y la concavidad.",
            "Calcula el vértice y el eje de simetría.",
            "Elabora la tabla de valores y grafica con precisión.",
            "Señala las intersecciones con los ejes.",
            "Interpreta la gráfica en el contexto del problema.",
        ],
        "nee": "DISLEXIA",
        "nee_ajustes": [
            "Presentar la ficha con letra amplia y una instrucción por línea.",
            "Entregar una tarjeta con la fórmula del vértice y un ejemplo resuelto.",
            "Permitir el uso de un graficador digital o de papel milimetrado.",
            "Dar tiempo adicional y leer las consignas en voz alta.",
        ],
    },
    {
        "id": 23,
        "slug": "progresiones-aritmeticas",
        "tema": "Progresiones aritméticas",
        "area": "Matemática",
        "asignatura": "Matemática",
        "grado": "2do BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #3: Sucesiones y series",
        "bloque": "3",
        "subtemas": [
            "Término general de una progresión aritmética.",
            "Suma de los primeros n términos.",
        ],
        "objetivo": (
            "Aplicar las fórmulas de las progresiones aritméticas para calcular "
            "términos, diferencias y sumas parciales, y resolver situaciones "
            "cotidianas y financieras mediante sucesiones numéricas."
        ),
        "destreza": "M.5.1.55",
        "eje": "La formación de una ciudadanía democrática",
        "fecha": "Miércoles, 14 de octubre de 2026",
        "recursos": [
            "Texto de Matemática de 2.º BGU.",
            "Pizarra y marcadores.",
            "Cuaderno, lápiz y calculadora.",
            "Palillos o fichas para construir patrones.",
        ],
        "experiencia": [
            "La docente entrega palillos y solicita construir las primeras figuras de una secuencia: 3, 5, 7, 9 palillos.",
            "Los estudiantes continúan la secuencia y registran la cantidad de palillos de cada figura.",
            "Comparan la diferencia entre términos consecutivos y observan que es constante.",
            "Se pregunta cuántos palillos tendría la figura número 20 sin construirla.",
        ],
        "reflexion": [
            "¿Qué diferencia hay entre un término y el siguiente?",
            "¿Se puede predecir un término lejano sin construir toda la secuencia?",
            "¿Qué fórmula permitiría calcular cualquier término de la progresión?",
            "¿En qué situaciones de la vida diaria aparecen sucesiones con diferencia constante?",
        ],
        "conceptualizacion": [
            "Una progresión aritmética es una sucesión en la que cada término se obtiene sumando una cantidad constante d, llamada diferencia.",
            "El término general es aₙ = a₁ + (n − 1) · d.",
            "La suma de los primeros n términos es Sₙ = n · (a₁ + aₙ)/2.",
            "Si d > 0 la progresión es creciente; si d < 0 es decreciente; si d = 0 es constante.",
            "La diferencia se obtiene restando dos términos consecutivos: d = aₙ − aₙ₋₁, y debe ser la misma en toda la progresión.",
            "Los estudiantes registran las fórmulas y verifican el ejemplo con la secuencia de palillos.",
        ],
        "aplicacion": [
            "Calcular el término 15 de la progresión 4, 7, 10, 13, ...",
            "Hallar la diferencia y el término general de 20, 17, 14, 11, ...",
            "Calcular la suma de los primeros 12 términos de 5, 9, 13, ...",
            "Resolver un problema de graderío: la primera fila de un auditorio tiene 12 asientos y cada fila siguiente tiene 2 asientos más; ¿cuántos asientos tiene la fila 15 y cuántos hay en las primeras 15 filas?",
            "Socializar los procedimientos y verificar los resultados.",
        ],
        "indicadores": [
            "Identifica si una sucesión es una progresión aritmética y calcula su diferencia.",
            "Aplica la fórmula del término general para calcular cualquier término.",
            "Calcula la suma de los primeros n términos de una progresión aritmética.",
            "Resuelve problemas cotidianos y financieros usando progresiones aritméticas.",
        ],
        "evaluacion_titulo": "Proyecto “Ahorro progresivo”.",
        "evaluacion_pasos": [
            "Leer una situación de ahorro con incremento constante.",
            "Identificar a₁, d y n.",
            "Calcular el término correspondiente al mes solicitado.",
            "Calcular la suma acumulada en el período indicado.",
            "Interpretar los resultados y presentar el plan de ahorro.",
        ],
        "tecnica": "Resolución de problemas contextualizados.",
        "instrumento": "Rúbrica del proyecto y lista de cotejo.",
        "rubrica": [
            "Identifica a₁, d y n en la situación.",
            "Aplica correctamente la fórmula del término general.",
            "Calcula la suma parcial con la fórmula adecuada.",
            "Interpreta los resultados en el contexto financiero.",
            "Presenta el procedimiento de forma clara y ordenada.",
        ],
        "nee": "TDAH",
        "nee_ajustes": [
            "Presentar la situación en pasos cortos y con los datos resaltados.",
            "Entregar una tarjeta con las dos fórmulas y un ejemplo resuelto.",
            "Usar la secuencia de palillos como apoyo concreto antes del cálculo.",
            "Dar tiempo adicional y reforzar cada avance.",
        ],
    },
    {
        "id": 24,
        "slug": "probabilidad-con-combinaciones",
        "tema": "Probabilidad con combinaciones",
        "area": "Matemática",
        "asignatura": "Matemática",
        "grado": "3ero BGU",
        "paralelo": "A, B",
        "unidad": "Unidad #3: Probabilidad y estadística",
        "bloque": "3",
        "subtemas": [
            "Combinaciones sin repetición.",
            "Cálculo de probabilidades de eventos simples.",
        ],
        "objetivo": (
            "Aplicar las combinaciones para determinar el número de casos favorables y "
            "posibles en experimentos aleatorios, y calcular la probabilidad de eventos "
            "simples en situaciones prácticas como loterías, sorteos y selección de "
            "equipos."
        ),
        "destreza": "M.5.3.11",
        "eje": "La formación de una ciudadanía democrática",
        "fecha": "Viernes, 16 de octubre de 2026",
        "recursos": [
            "Texto de Matemática de 3.º BGU.",
            "Pizarra y marcadores.",
            "Cuaderno, lápiz y calculadora.",
            "Urna con tarjetas numeradas.",
            "Ficha de problemas de conteo.",
        ],
        "experiencia": [
            "La docente coloca en una urna seis tarjetas numeradas del 1 al 6 y solicita a un estudiante extraer tres sin mirar.",
            "Los estudiantes registran las combinaciones obtenidas y comparan si el orden de extracción importa.",
            "Se repite la experiencia varias veces y se anotan los resultados.",
            "La docente pregunta cuántos grupos distintos de tres tarjetas se pueden formar.",
        ],
        "reflexion": [
            "¿Importa el orden en que se extraen las tarjetas?",
            "¿Cuántos grupos diferentes de tres tarjetas se pueden formar con seis?",
            "¿Cómo se relaciona el número de combinaciones con la probabilidad de un evento?",
            "¿En qué situaciones de la vida real se usa la combinación sin importar el orden?",
        ],
        "conceptualizacion": [
            "Una combinación es una selección de k elementos tomados de un conjunto de n elementos, sin importar el orden.",
            "El número de combinaciones se calcula con C(n, k) = n! / [k! · (n − k)!].",
            "La probabilidad de un evento es P(A) = casos favorables / casos posibles.",
            "Cuando los casos se obtienen mediante combinaciones, se calculan las combinaciones favorables y las posibles para aplicar la fórmula.",
            "En una combinación el orden no importa: elegir a Ana y a Luis es la misma selección que elegir a Luis y a Ana.",
            "Los estudiantes registran la fórmula y el ejemplo en el cuaderno.",
        ],
        "aplicacion": [
            "Calcular C(6, 3) y C(10, 4).",
            "Determinar cuántos equipos de 5 estudiantes se pueden formar con 12 estudiantes.",
            "Calcular la probabilidad de ganar un sorteo si se compran 3 boletos de 50 posibles.",
            "Calcular la probabilidad de seleccionar 2 caramelos azules de una bolsa con 5 rojos y 5 azules al extraer 2 sin reemplazo.",
            "Comparar los resultados y socializar los procedimientos.",
        ],
        "indicadores": [
            "Diferencia una combinación de una permutación según el orden.",
            "Calcula combinaciones aplicando la fórmula correspondiente.",
            "Determina la probabilidad de eventos simples usando combinaciones.",
            "Resuelve problemas prácticos de sorteos, loterías y selección de equipos.",
        ],
        "evaluacion_titulo": "Feria de probabilidades.",
        "evaluacion_pasos": [
            "Cada equipo recibe una situación de sorteo, lotería o selección de equipo.",
            "Identificar si el orden importa y justificar el uso de combinaciones.",
            "Calcular los casos favorables y los casos posibles.",
            "Aplicar la fórmula de probabilidad y expresar el resultado como fracción, decimal y porcentaje.",
            "Presentar la situación y explicar el resultado en contexto.",
        ],
        "tecnica": "Resolución de problemas y exposición grupal.",
        "instrumento": "Rúbrica de exposición y lista de cotejo.",
        "rubrica": [
            "Identifica si el orden importa en la situación.",
            "Calcula correctamente las combinaciones.",
            "Determina casos favorables y posibles.",
            "Calcula la probabilidad y la expresa en distintas formas.",
            "Explica el resultado en el contexto de la situación.",
        ],
        "nee": "DISCALCULIA",
        "nee_ajustes": [
            "Entregar una ficha con la fórmula de combinaciones y un ejemplo resuelto.",
            "Permitir el uso de calculadora y de una tabla de factoriales.",
            "Usar la urna y tarjetas concretas para representar los casos.",
            "Dar tiempo adicional y verificar la interpretación de n y k.",
        ],
    },
]

