# -*- coding: utf-8 -*-
"""Contenido ampliado de las planificaciones 1 a 8."""

CONTEXTOS = {
    1: (
        "En el transporte y la seguridad vial, las leyes de Newton explican por qué "
        "un pasajero se va hacia adelante al frenar, por qué un ascensor se siente "
        "más liviano al bajar y cómo se calcula la fuerza necesaria para mover una "
        "carga. Comprender estas leyes permite tomar decisiones seguras y diseñar "
        "soluciones técnicas."
    ),
    2: (
        "Los sistemas de tres ecuaciones aparecen cuando se reparten presupuestos, "
        "se calculan precios combinados o se resuelven balances de materiales. El "
        "método de Gauss ordena la información y elimina incógnitas paso a paso, "
        "lo que reduce errores y permite justificar cada operación."
    ),
    3: (
        "En una papelería, una cafetería o una feria se compran combinaciones de "
        "productos con precios desconocidos. El método de Cramer permite obtener "
        "cada precio usando determinantes, de manera ordenada y comprobable, cuando "
        "el determinante principal es diferente de cero."
    ),
    4: (
        "Al calcular áreas, simplificar expresiones de costos o preparar materiales, "
        "algunos polinomios no tienen un factor común en todos sus términos. Agrupar "
        "los términos permite encontrar factores comunes parciales y expresar el "
        "polinomio como un producto, lo que facilita su simplificación."
    ),
    5: (
        "En ciencias, las bacterias, las distancias astronómicas y los tamaños "
        "microscópicos se expresan con potencias de diez. Multiplicar y dividir estas "
        "cantidades exige operar los coeficientes y los exponentes por separado, "
        "una habilidad necesaria para leer datos científicos y tecnológicos."
    ),
    6: (
        "Describir el movimiento de un bus, una bicicleta o un caminante permite "
        "planificar tiempos de llegada y distancias de recorrido. En el MRU la "
        "velocidad es constante y la posición cambia de forma lineal con el tiempo, "
        "lo que se representa mediante tablas y gráficas."
    ),
    7: (
        "Las ruedas, los ventiladores y los juegos mecánicos giran con rapidez "
        "constante. El MCU permite calcular el período, la frecuencia, la velocidad "
        "angular y la aceleración centrípeta, magnitudes presentes en el diseño de "
        "máquinas y en la seguridad de los juegos."
    ),
    8: (
        "Al frenar un bus, usar el cinturón o retirar un mantel sin mover los platos "
        "se observa la inercia. Los cuerpos conservan su estado de reposo o de "
        "movimiento cuando la fuerza neta es cero, y comprenderlo ayuda a prevenir "
        "accidentes y a explicar fenómenos cotidianos."
    ),
}

INDICADORES = {
    1: [
        "Identifica y representa en un DCL las fuerzas que actúan sobre un cuerpo en situaciones de transporte, ascensores o carga.",
        "Explica con ejemplos cotidianos cómo las leyes de Newton describen el reposo, el movimiento y los cambios de velocidad.",
        "Resuelve problemas de fuerza, masa y aceleración en contextos reales, comprobando unidades y coherencia del resultado.",
    ],
    2: [
        "Plantea sistemas de tres ecuaciones a partir de situaciones de precios, presupuestos o balances.",
        "Aplica el método de Gauss en orden, eliminando incógnitas y justificando cada operación.",
        "Verifica la solución en las tres ecuaciones e interpreta el resultado en el contexto del problema.",
    ],
    3: [
        "Plantea sistemas de ecuaciones a partir de compras o mezclas con precios desconocidos.",
        "Calcula determinantes de orden 2 y 3 y aplica la regla de Cramer en contextos cotidianos.",
        "Comprueba e interpreta los valores obtenidos, verificando que satisfagan el sistema.",
    ],
    4: [
        "Identifica términos agrupables en expresiones que modelan áreas o costos.",
        "Factoriza por agrupación y comprueba la equivalencia mediante la propiedad distributiva.",
        "Explica el procedimiento con un ejemplo propio y corrige errores de signos.",
    ],
    5: [
        "Interpreta datos científicos escritos en notación científica y distingue coeficiente y exponente.",
        "Multiplica y divide cantidades en notación científica en contextos de ciencias y tecnología.",
        "Expresa y verifica el resultado en notación científica, ajustando el exponente cuando sea necesario.",
    ],
    6: [
        "Determina posición y desplazamiento de un móvil en situaciones de transporte o recorridos cotidianos.",
        "Interpreta tablas y gráficas posición-tiempo y velocidad-tiempo del MRU.",
        "Resuelve problemas de MRU y explica el significado de la pendiente en contexto.",
    ],
    7: [
        "Identifica magnitudes del MCU en objetos que giran, como ruedas, ventiladores o juegos mecánicos.",
        "Calcula período, frecuencia, velocidad angular y aceleración centrípeta en situaciones reales.",
        "Explica la dirección de la velocidad y de la aceleración centrípeta con un ejemplo.",
    ],
    8: [
        "Describe situaciones cotidianas donde se manifiesta la inercia y distingue reposo de movimiento uniforme.",
        "Explica por qué un cuerpo mantiene su estado cuando la fuerza neta es cero, usando ejemplos de transporte o deporte.",
        "Resuelve ejercicios cualitativos sobre la primera ley y justifica sus respuestas.",
    ],
}

EJEMPLOS_CLASE = {
    1: {
        "titulo": "Bloque con fuerza aplicada y rozamiento",
        "enunciado": (
            "Un bloque de 10 kg se desplaza sobre una superficie horizontal. Se le "
            "aplica una fuerza de 50 N y actúa una fuerza de rozamiento de 10 N. "
            "Calcula la fuerza resultante y la aceleración."
        ),
        "pasos": [
            "Datos: m = 10 kg; F = 50 N; fr = 10 N.",
            "Fuerza resultante en la dirección del movimiento: Fneta = F − fr = 50 N − 10 N = 40 N.",
            "Segunda ley de Newton: a = Fneta / m = 40 N / 10 kg = 4 m/s².",
            "El DCL muestra el peso y la normal en el eje vertical, y la fuerza aplicada y el rozamiento en el eje horizontal.",
        ],
        "respuesta": "La fuerza resultante es 40 N y la aceleración del bloque es 4 m/s².",
    },
    2: {
        "titulo": "Sistema de tres ecuaciones con solución entera",
        "enunciado": (
            "Resuelve por eliminación gaussiana: x + y + z = 6; 2x − y + z = 3; "
            "x + 2y − z = 2."
        ),
        "pasos": [
            "Restamos 2 veces la primera ecuación a la segunda: (2x − y + z) − 2(x + y + z) = 3 − 12, de donde −3y − z = −9, es decir, 3y + z = 9.",
            "Restamos la primera ecuación a la tercera: (x + 2y − z) − (x + y + z) = 2 − 6, de donde y − 2z = −4.",
            "De 3y + z = 9 se obtiene z = 9 − 3y. Sustituimos en y − 2z = −4: y − 2(9 − 3y) = −4, entonces 7y = 14 y y = 2.",
            "Con y = 2: z = 9 − 3(2) = 3. De la primera ecuación: x + 2 + 3 = 6, por lo que x = 1.",
        ],
        "respuesta": "La solución es x = 1, y = 2, z = 3; se comprueba en las tres ecuaciones.",
    },
    3: {
        "titulo": "Sistema 3x3 resuelto por determinantes",
        "enunciado": (
            "Resuelve por Cramer: x + y + z = 6; 2x − y + z = 3; x + 2y − z = 2."
        ),
        "pasos": [
            "Calculamos el determinante principal con la regla de Sarrus: D = 1[(−1)(−1) − (1)(2)] − 1[(2)(−1) − (1)(1)] + 1[(2)(2) − (−1)(1)] = −1 + 3 + 5 = 7.",
            "Calculamos Dx = 6[(−1)(−1) − (1)(2)] − 1[(3)(−1) − (1)(2)] + 1[(3)(2) − (−1)(2)] = −6 + 5 + 8 = 7.",
            "Calculamos Dy = 1[(3)(−1) − (1)(2)] − 6[(2)(−1) − (1)(1)] + 1[(2)(2) − (3)(1)] = −5 + 18 + 1 = 14.",
            "Calculamos Dz = 1[(−1)(2) − (3)(2)] − 1[(2)(2) − (3)(1)] + 6[(2)(2) − (−1)(1)] = −8 − 1 + 30 = 21.",
            "Aplicamos las fórmulas: x = Dx/D = 7/7 = 1; y = Dy/D = 14/7 = 2; z = Dz/D = 21/7 = 3.",
        ],
        "respuesta": "La solución es x = 1, y = 2, z = 3.",
    },
    4: {
        "titulo": "Agrupación de cuatro términos",
        "enunciado": "Factoriza por agrupación: 6x² + 9x + 4x + 6.",
        "pasos": [
            "Agrupamos: (6x² + 9x) + (4x + 6).",
            "Extraemos el factor común de cada grupo: 3x(2x + 3) + 2(2x + 3).",
            "El factor común (2x + 3) se extrae: (2x + 3)(3x + 2).",
            "Comprobamos: (2x + 3)(3x + 2) = 6x² + 4x + 9x + 6 = 6x² + 13x + 6.",
        ],
        "respuesta": "6x² + 9x + 4x + 6 = (2x + 3)(3x + 2).",
    },
    5: {
        "titulo": "Producto y cociente en notación científica",
        "enunciado": (
            "Calcula (3 × 10⁵)(4 × 10²) y (8 × 10⁶) ÷ (2 × 10²). Expresa los "
            "resultados en notación científica."
        ),
        "pasos": [
            "En el producto se multiplican los coeficientes y se suman los exponentes: 3 × 4 = 12 y 10⁵ × 10² = 10⁷; resulta 12 × 10⁷.",
            "Como 12 no está entre 1 y 10, se escribe 1,2 × 10⁸.",
            "En el cociente se dividen los coeficientes y se restan los exponentes: 8 ÷ 2 = 4 y 10⁶ ÷ 10² = 10⁴; resulta 4 × 10⁴.",
        ],
        "respuesta": "(3 × 10⁵)(4 × 10²) = 1,2 × 10⁸ y (8 × 10⁶) ÷ (2 × 10²) = 4 × 10⁴.",
    },
    6: {
        "titulo": "Posición de un móvil con velocidad constante",
        "enunciado": (
            "Un automóvil parte de la posición x₀ = 0 m y se mueve con velocidad "
            "constante de 5 m/s. Calcula su posición a los 2 s, 4 s y 6 s."
        ),
        "pasos": [
            "Datos: x₀ = 0 m; v = 5 m/s; t = 2 s, 4 s y 6 s.",
            "Ecuación del MRU: x = x₀ + v · t.",
            "Para t = 2 s: x = 0 + 5(2) = 10 m. Para t = 4 s: x = 20 m. Para t = 6 s: x = 30 m.",
            "La tabla posición-tiempo es 0, 10, 20 y 30 m; la gráfica es una línea recta cuya pendiente es 5 m/s.",
        ],
        "respuesta": "El automóvil está en 10 m, 20 m y 30 m a los 2 s, 4 s y 6 s, respectivamente.",
    },
    7: {
        "titulo": "Magnitudes de una rueda que gira",
        "enunciado": (
            "Una rueda completa una vuelta en 4 s y tiene un radio de 2 m. Calcula "
            "su frecuencia, velocidad angular, velocidad lineal y aceleración centrípeta."
        ),
        "pasos": [
            "Período: T = 4 s. Frecuencia: f = 1/T = 1/4 = 0,25 Hz.",
            "Velocidad angular: ω = 2π/T = 2π/4 ≈ 1,57 rad/s.",
            "Velocidad lineal: v = ω · r = 1,57 × 2 ≈ 3,14 m/s.",
            "Aceleración centrípeta: ac = v²/r = (3,14)²/2 ≈ 4,93 m/s², dirigida hacia el centro.",
        ],
        "respuesta": "f = 0,25 Hz; ω ≈ 1,57 rad/s; v ≈ 3,14 m/s; ac ≈ 4,93 m/s².",
    },
    8: {
        "titulo": "Un libro en reposo sobre la mesa",
        "enunciado": (
            "Un libro de 2 kg está en reposo sobre una mesa horizontal. ¿Cuál es la "
            "fuerza neta que actúa sobre él? ¿Qué ocurre si el bus en el que viaja "
            "frena bruscamente?"
        ),
        "pasos": [
            "El peso del libro es P = m · g = 2 kg × 9,8 m/s² = 19,6 N, hacia abajo.",
            "La mesa ejerce una normal N = 19,6 N, hacia arriba. Las fuerzas verticales se equilibran: Fneta = 0.",
            "Si el bus frena, el libro tiende a conservar su movimiento; por inercia, el pasajero o el libro se desplazan hacia adelante respecto al bus.",
        ],
        "respuesta": "La fuerza neta es cero y el libro permanece en reposo; al frenar el bus, la inercia explica el movimiento relativo hacia adelante.",
    },
}

EVALUACIONES = {
    1: {
        "titulo": "Persona dentro de un ascensor",
        "enunciado": (
            "Una persona de 70 kg está dentro de un ascensor. La balanza del piso "
            "marca 826 N. Considera g = 9,8 m/s² y calcula la aceleración del ascensor."
        ),
        "pasos": [
            "El peso de la persona es P = m · g = 70 × 9,8 = 686 N.",
            "La fuerza normal supera al peso: N − P = m · a.",
            "Sustituimos: 826 − 686 = 70 · a, es decir, 140 = 70a.",
            "Despejamos: a = 140/70 = 2 m/s², dirigida hacia arriba.",
        ],
        "respuesta": "El ascensor acelera hacia arriba a 2 m/s².",
        "consigna": "Resuelve: una persona de 60 kg está en un ascensor que acelera hacia abajo a 1,5 m/s². Calcula la fuerza normal que ejerce el piso.",
    },
    2: {
        "titulo": "Sistema de tres ecuaciones por Gauss",
        "enunciado": (
            "Resuelve por eliminación gaussiana: x + y + z = 6; 2x + y − z = 1; "
            "x − y + 2z = 5."
        ),
        "pasos": [
            "Restamos 2 veces la primera ecuación a la segunda: (2x + y − z) − 2(x + y + z) = 1 − 12, de donde −y − 3z = −11, es decir, y + 3z = 11.",
            "Restamos la primera ecuación a la tercera: (x − y + 2z) − (x + y + z) = 5 − 6, de donde −2y + z = −1, es decir, z = 2y − 1.",
            "Sustituimos en y + 3z = 11: y + 3(2y − 1) = 11, entonces 7y = 14 y y = 2.",
            "Con y = 2: z = 3. De la primera ecuación: x + 2 + 3 = 6, por lo que x = 1.",
        ],
        "respuesta": "La solución es x = 1, y = 2, z = 3.",
        "consigna": "Resuelve por Gauss: x + y + z = 10; 2x − y + z = 11; x + 2y − z = 4.",
    },
    3: {
        "titulo": "Precios de una cafetería por Cramer",
        "enunciado": (
            "Resuelve por Cramer: x + y + z = 6; 3x − y + z = 8; x + 2y − z = 1."
        ),
        "pasos": [
            "Calculamos el determinante principal: D = 1[(−1)(−1) − (1)(2)] − 1[(3)(−1) − (1)(1)] + 1[(3)(2) − (−1)(1)] = −1 + 4 + 7 = 10.",
            "Calculamos Dx = 6[(−1)(−1) − (1)(2)] − 1[(8)(−1) − (1)(1)] + 1[(8)(2) − (−1)(1)] = −6 + 9 + 17 = 20.",
            "Calculamos Dy = 1[(8)(−1) − (1)(1)] − 6[(3)(−1) − (1)(1)] + 1[(3)(1) − (8)(1)] = −9 + 24 − 5 = 10.",
            "Calculamos Dz = 1[(−1)(1) − (8)(2)] − 1[(3)(1) − (8)(1)] + 6[(3)(2) − (−1)(1)] = −17 + 5 + 42 = 30.",
            "Aplicamos Cramer: x = 20/10 = 2; y = 10/10 = 1; z = 30/10 = 3.",
        ],
        "respuesta": "La solución es x = 2, y = 1, z = 3.",
        "consigna": "Resuelve por Cramer: x + y + z = 9; 2x − y + z = 8; x + 2y − z = 3.",
    },
    4: {
        "titulo": "Factorización de un polinomio cúbico",
        "enunciado": "Factoriza por agrupación: 2x³ + x² + 4x + 2.",
        "pasos": [
            "Agrupamos: (2x³ + x²) + (4x + 2).",
            "Extraemos factor común: x²(2x + 1) + 2(2x + 1).",
            "Extraemos (2x + 1): (2x + 1)(x² + 2).",
            "Comprobamos: (2x + 1)(x² + 2) = 2x³ + 4x + x² + 2 = 2x³ + x² + 4x + 2.",
        ],
        "respuesta": "2x³ + x² + 4x + 2 = (2x + 1)(x² + 2).",
        "consigna": "Factoriza por agrupación: 3a² + 6a + ab + 2b.",
    },
    5: {
        "titulo": "Velocidad de un satélite",
        "enunciado": (
            "Un satélite recorre 4,8 × 10⁵ km en 1,6 × 10³ s. Calcula su velocidad "
            "media y expresa el resultado en notación científica."
        ),
        "pasos": [
            "La velocidad media es v = d/t.",
            "Sustituimos: v = (4,8 × 10⁵) ÷ (1,6 × 10³).",
            "Dividimos los coeficientes: 4,8 ÷ 1,6 = 3. Restamos los exponentes: 10⁵ ÷ 10³ = 10².",
            "El resultado es 3 × 10² km/s, que equivale a 300 km/s.",
        ],
        "respuesta": "La velocidad media del satélite es 3 × 10² km/s.",
        "consigna": "Calcula (6 × 10⁻⁴)(5 × 10⁷) y (9 × 10⁸) ÷ (3 × 10⁻²); expresa ambos resultados en notación científica.",
    },
    6: {
        "titulo": "Recorrido de un ciclista",
        "enunciado": (
            "Un ciclista parte de la posición x₀ = 20 m y se mueve con velocidad "
            "constante de 8 m/s. ¿Dónde estará a los 5 s? ¿Cuánto tardará en llegar "
            "a la posición 100 m?"
        ),
        "pasos": [
            "Ecuación del MRU: x = x₀ + v · t.",
            "Para t = 5 s: x = 20 + 8(5) = 20 + 40 = 60 m.",
            "Para x = 100 m: 100 = 20 + 8t, entonces 80 = 8t y t = 10 s.",
        ],
        "respuesta": "A los 5 s estará en 60 m y tardará 10 s en llegar a 100 m.",
        "consigna": "Un tren viaja a 25 m/s y parte de x₀ = 0 m. Calcula su posición a los 12 s y el tiempo que tarda en recorrer 500 m.",
    },
    7: {
        "titulo": "Ventilador que gira",
        "enunciado": (
            "Las aspas de un ventilador completan 30 vueltas en 60 s. Si el radio "
            "de las aspas es 0,5 m, calcula el período, la frecuencia, la velocidad "
            "angular, la velocidad lineal y la aceleración centrípeta."
        ),
        "pasos": [
            "Período: T = tiempo/número de vueltas = 60/30 = 2 s. Frecuencia: f = 1/T = 0,5 Hz.",
            "Velocidad angular: ω = 2πf = 2π(0,5) ≈ 3,14 rad/s.",
            "Velocidad lineal: v = ω · r = 3,14 × 0,5 ≈ 1,57 m/s.",
            "Aceleración centrípeta: ac = v²/r = (1,57)²/0,5 ≈ 4,93 m/s².",
        ],
        "respuesta": "T = 2 s; f = 0,5 Hz; ω ≈ 3,14 rad/s; v ≈ 1,57 m/s; ac ≈ 4,93 m/s².",
        "consigna": "Una rueda de 0,3 m de radio completa una vuelta en 0,5 s. Calcula f, ω, v y ac.",
    },
    8: {
        "titulo": "La moneda y la tarjeta",
        "enunciado": (
            "Se coloca una tarjeta sobre un vaso y una moneda sobre la tarjeta. Al "
            "golpear y retirar la tarjeta rápidamente, la moneda cae dentro del vaso. "
            "Explica el fenómeno con la primera ley de Newton."
        ),
        "pasos": [
            "La moneda está inicialmente en reposo sobre la tarjeta.",
            "Al retirar la tarjeta muy rápido, la fuerza horizontal que actúa sobre la moneda es pequeña y de muy corta duración; la fuerza neta horizontal es aproximadamente cero.",
            "Por inercia, la moneda tiende a conservar su estado de reposo y no acompaña el movimiento de la tarjeta.",
            "Al faltarle el apoyo, la gravedad la hace caer verticalmente dentro del vaso.",
        ],
        "respuesta": "La moneda cae en el vaso porque, por inercia, permanece en reposo mientras la tarjeta se retira rápidamente.",
        "consigna": "Explica, usando la inercia, por qué un pasajero se desplaza hacia adelante cuando el bus frena de golpe.",
    },
}
