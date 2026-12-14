# -*- coding: utf-8 -*-
"""Contenido ampliado de las planificaciones 17 a 24."""

CONTEXTOS = {
    17: (
        "La caída de los cuerpos, las mareas y las órbitas de los satélites se "
        "explican por la atracción gravitacional. La ley de gravitación universal de "
        "Newton permite calcular esa fuerza a partir de las masas y de la distancia "
        "que separa a los cuerpos."
    ),
    18: (
        "Las órbitas de los planetas y de los cometas no son círculos perfectos. La "
        "primera ley de Kepler describe su forma elíptica y establece que el Sol ocupa "
        "uno de los focos, lo que explica por qué la distancia entre el planeta y el "
        "Sol cambia a lo largo del año."
    ),
    19: (
        "Tomar una curva, girar en bicicleta o diseñar una carretera peraltada requiere "
        "una fuerza dirigida hacia el centro de la trayectoria. Si esa fuerza no es "
        "suficiente, el vehículo tiende a salir por la tangente, lo que convierte este "
        "tema en una aplicación directa de la seguridad vial."
    ),
    20: (
        "Comprar jugos y sándwiches, mezclar alimentos o repartir costos son "
        "situaciones que se modelan con dos ecuaciones y dos incógnitas. El método de "
        "sustitución permite encontrar los valores desconocidos y comprobar que la "
        "solución satisface ambas condiciones."
    ),
    21: (
        "Las matrices organizan inventarios, calificaciones y ventas por sucursal. "
        "Sumar matrices y multiplicarlas por un escalar permite consolidar información "
        "y comparar datos de forma ordenada, habilidades útiles en administración y "
        "en análisis de datos."
    ),
    22: (
        "La trayectoria de una pelota, los ingresos de una venta o la altura de un "
        "arco describen parábolas. El vértice indica el máximo o el mínimo de la "
        "función, y la gráfica permite interpretar el comportamiento de fenómenos "
        "modelados con funciones cuadráticas."
    ),
    23: (
        "Los asientos de un estadio, el ahorro mensual y las cuotas de un préstamo "
        "pueden seguir un patrón aritmético. En una progresión aritmética cada término "
        "aumenta o disminuye en una cantidad constante, lo que permite predecir valores "
        "futuros y calcular sumas acumuladas."
    ),
    24: (
        "Elegir un equipo, comprar boletos de lotería o seleccionar caramelos de una "
        "bolsa son experimentos donde el orden no importa. Las combinaciones permiten "
        "contar los casos posibles y calcular la probabilidad de eventos en contextos "
        "prácticos."
    ),
}

INDICADORES = {
    17: [
        "Interpreta la ley de gravitación universal y su aplicación en órbitas, mareas y satélites.",
        "Calcula fuerzas y campos gravitacionales con datos reales.",
        "Explica el concepto de campo gravitacional y su relación con la distancia.",
    ],
    18: [
        "Reconoce los elementos de una órbita elíptica y la posición del Sol en uno de los focos.",
        "Calcula la excentricidad y las distancias en el perihelio y el afelio.",
        "Explica la primera ley de Kepler con ejemplos del sistema solar.",
    ],
    19: [
        "Identifica la fuerza centrípeta en curvas planas y peraltadas.",
        "Calcula fuerza centrípeta, velocidad segura y ángulo de peralte en situaciones viales.",
        "Explica la importancia del peralte y de la velocidad para la seguridad vial.",
    ],
    20: [
        "Plantea sistemas 2x2 a partir de compras, mezclas o repartos.",
        "Resuelve por sustitución y comprueba la solución en ambas ecuaciones.",
        "Interpreta el tipo de solución y su significado en el contexto.",
    ],
    21: [
        "Organiza datos de inventarios o ventas en matrices y reconoce su orden.",
        "Suma matrices y multiplica por un escalar en contextos escolares.",
        "Interpreta la matriz resultante y explica su significado.",
    ],
    22: [
        "Identifica los coeficientes y la concavidad de una función cuadrática en situaciones reales.",
        "Calcula vértice, eje de simetría e intersecciones y elabora la gráfica.",
        "Interpreta el máximo o mínimo en problemas de trayectorias o ingresos.",
    ],
    23: [
        "Identifica progresiones aritméticas en patrones y situaciones financieras.",
        "Calcula el término general y la suma de términos en contextos de ahorro o producción.",
        "Interpreta los resultados y justifica el uso de la progresión.",
    ],
    24: [
        "Distingue combinaciones de permutaciones según el orden en situaciones de sorteos y equipos.",
        "Calcula combinaciones y probabilidades en contextos prácticos.",
        "Interpreta la probabilidad obtenida y la expresa como fracción, decimal y porcentaje.",
    ],
}

EJEMPLOS_CLASE = {
    17: {
        "titulo": "Fuerza gravitacional entre la Tierra y la Luna",
        "enunciado": (
            "Calcula la fuerza de atracción entre la Tierra y la Luna. Datos: "
            "M_T = 5,97 × 10²⁴ kg; M_L = 7,35 × 10²² kg; r = 3,84 × 10⁸ m; "
            "G = 6,67 × 10⁻¹¹ N·m²/kg²."
        ),
        "pasos": [
            "Aplicamos F = G·(m₁·m₂)/r².",
            "Sustituimos: F = (6,67 × 10⁻¹¹)(5,97 × 10²⁴)(7,35 × 10²²)/(3,84 × 10⁸)².",
            "El producto de las masas es aproximadamente 4,39 × 10⁴⁷ kg² y r² ≈ 1,47 × 10¹⁷ m².",
            "F ≈ (6,67 × 10⁻¹¹ × 4,39 × 10⁴⁷)/1,47 × 10¹⁷ ≈ 1,98 × 10²⁰ N.",
        ],
        "respuesta": "La fuerza de atracción entre la Tierra y la Luna es aproximadamente 1,98 × 10²⁰ N.",
    },
    18: {
        "titulo": "Excentricidad de una órbita",
        "enunciado": (
            "Una órbita elíptica tiene un semieje mayor de 10 cm y una distancia "
            "focal de 2 cm. Calcula su excentricidad y las distancias en el perihelio "
            "y el afelio."
        ),
        "pasos": [
            "La excentricidad es e = c/a = 2/10 = 0,2.",
            "La distancia en el perihelio es a(1 − e) = 10(1 − 0,2) = 8 cm.",
            "La distancia en el afelio es a(1 + e) = 10(1 + 0,2) = 12 cm.",
        ],
        "respuesta": "La excentricidad es 0,2; el perihelio está a 8 cm y el afelio a 12 cm del foco.",
    },
    19: {
        "titulo": "Curva plana y ángulo de peralte",
        "enunciado": (
            "Un automóvil de 1000 kg toma una curva de 50 m de radio a 20 m/s. "
            "Calcula la fuerza centrípeta y el ángulo de peralte necesario para que "
            "no dependa del rozamiento. Usa g = 9,8 m/s²."
        ),
        "pasos": [
            "Fuerza centrípeta: Fc = m·v²/r = 1000 × 20²/50 = 1000 × 400/50 = 8000 N.",
            "Para una curva peraltada sin rozamiento: tan θ = v²/(r·g).",
            "Sustituimos: tan θ = 400/(50 × 9,8) = 400/490 ≈ 0,816.",
            "El ángulo es θ = arctan(0,816) ≈ 39,2°.",
        ],
        "respuesta": "La fuerza centrípeta es 8000 N y el peralte necesario es aproximadamente 39,2°.",
    },
    20: {
        "titulo": "Sistema 2x2 por sustitución",
        "enunciado": "Resuelve por sustitución: x + y = 10; 2x − y = 2.",
        "pasos": [
            "Despejamos y de la primera ecuación: y = 10 − x.",
            "Sustituimos en la segunda: 2x − (10 − x) = 2.",
            "Resolvemos: 2x − 10 + x = 2, entonces 3x = 12 y x = 4.",
            "Calculamos y: y = 10 − 4 = 6. Comprobamos: 4 + 6 = 10 y 2(4) − 6 = 2.",
        ],
        "respuesta": "La solución es x = 4, y = 6.",
    },
    21: {
        "titulo": "Suma de matrices y producto por escalar",
        "enunciado": (
            "Dadas A = [[2, 3], [1, 4]] y B = [[5, −1], [2, 3]], calcula A + B y 3A."
        ),
        "pasos": [
            "Sumamos elemento a elemento: A + B = [[2 + 5, 3 + (−1)], [1 + 2, 4 + 3]] = [[7, 2], [3, 7]].",
            "Multiplicamos cada elemento de A por 3: 3A = [[6, 9], [3, 12]].",
        ],
        "respuesta": "A + B = [[7, 2], [3, 7]] y 3A = [[6, 9], [3, 12]].",
    },
    22: {
        "titulo": "Vértice y gráfica de una parábola",
        "enunciado": (
            "Analiza la función f(x) = x² − 4x + 3: calcula el vértice, el eje de "
            "simetría, las intersecciones con los ejes y la concavidad."
        ),
        "pasos": [
            "Coeficientes: a = 1, b = −4, c = 3. Como a > 0, la parábola se abre hacia arriba.",
            "Vértice: xᵥ = −b/(2a) = 4/2 = 2; yᵥ = f(2) = 4 − 8 + 3 = −1. Vértice (2, −1).",
            "Eje de simetría: x = 2. Intersección con el eje y: (0, 3).",
            "Raíces: x² − 4x + 3 = 0, entonces (x − 1)(x − 3) = 0; x = 1 y x = 3.",
        ],
        "respuesta": "Vértice (2, −1); eje x = 2; raíces x = 1 y x = 3; corte con y en (0, 3); parábola hacia arriba.",
    },
    23: {
        "titulo": "Término y suma de una progresión aritmética",
        "enunciado": (
            "En una progresión aritmética el primer término es 3 y la diferencia es 2. "
            "Calcula el término 20 y la suma de los primeros 20 términos."
        ),
        "pasos": [
            "Término general: aₙ = a₁ + (n − 1)d.",
            "Para n = 20: a₂₀ = 3 + (20 − 1)(2) = 3 + 38 = 41.",
            "Suma: Sₙ = n(a₁ + aₙ)/2 = 20(3 + 41)/2 = 20 × 44/2 = 440.",
        ],
        "respuesta": "El término 20 es 41 y la suma de los primeros 20 términos es 440.",
    },
    24: {
        "titulo": "Probabilidad de elegir dos mujeres",
        "enunciado": (
            "En un grupo hay 5 mujeres y 3 hombres. Si se eligen 2 personas al azar, "
            "¿cuál es la probabilidad de que ambas sean mujeres?"
        ),
        "pasos": [
            "Casos posibles: C(8, 2) = 8!/(2!·6!) = 28.",
            "Casos favorables: C(5, 2) = 5!/(2!·3!) = 10.",
            "Probabilidad: P = 10/28 = 5/14 ≈ 0,357.",
        ],
        "respuesta": "La probabilidad es 5/14, aproximadamente 0,357 o 35,7 %.",
    },
}

EVALUACIONES = {
    17: {
        "titulo": "Atracción entre dos esferas",
        "enunciado": (
            "Dos esferas de 10 kg cada una están separadas por 0,5 m. Calcula la "
            "fuerza gravitacional entre ellas. Usa G = 6,67 × 10⁻¹¹ N·m²/kg²."
        ),
        "pasos": [
            "Aplicamos F = G·(m₁·m₂)/r².",
            "Sustituimos: F = (6,67 × 10⁻¹¹)(10)(10)/(0,5)².",
            "F = (6,67 × 10⁻¹¹ × 100)/0,25 = 6,67 × 10⁻⁹/0,25 = 2,67 × 10⁻⁸ N.",
        ],
        "respuesta": "La fuerza de atracción es aproximadamente 2,67 × 10⁻⁸ N.",
        "consigna": "Calcula la fuerza gravitacional entre la Tierra y un satélite de 500 kg que orbita a 6,77 × 10⁶ m del centro de la Tierra.",
    },
    18: {
        "titulo": "Órbita con excentricidad 0,5",
        "enunciado": (
            "Una órbita tiene un semieje mayor de 5 × 10⁸ km y una excentricidad de "
            "0,5. Calcula las distancias en el perihelio y en el afelio."
        ),
        "pasos": [
            "Perihelio: r_p = a(1 − e) = 5 × 10⁸ (1 − 0,5) = 2,5 × 10⁸ km.",
            "Afelio: r_a = a(1 + e) = 5 × 10⁸ (1 + 0,5) = 7,5 × 10⁸ km.",
        ],
        "respuesta": "El perihelio está a 2,5 × 10⁸ km y el afelio a 7,5 × 10⁸ km.",
        "consigna": "Una elipse tiene a = 8 cm y c = 1,6 cm. Calcula su excentricidad y las distancias en el perihelio y el afelio.",
    },
    19: {
        "titulo": "Velocidad segura en una curva peraltada",
        "enunciado": (
            "Una curva tiene 80 m de radio y un peralte de 15°. Calcula la velocidad "
            "máxima segura para un vehículo, sin considerar rozamiento. Usa "
            "g = 9,8 m/s²."
        ),
        "pasos": [
            "Partimos de tan θ = v²/(r·g).",
            "Despejamos v = √(r·g·tan θ).",
            "Sustituimos: v = √(80 × 9,8 × tan 15°) = √(80 × 9,8 × 0,268) ≈ √210,1.",
            "v ≈ 14,5 m/s.",
        ],
        "respuesta": "La velocidad máxima segura es aproximadamente 14,5 m/s (52 km/h).",
        "consigna": "Una curva de 60 m de radio tiene un peralte de 10°. Calcula la velocidad máxima segura sin rozamiento.",
    },
    20: {
        "titulo": "Sistema 2x2 con solución entera",
        "enunciado": "Resuelve por sustitución: 2x + 3y = 12; x − y = 1.",
        "pasos": [
            "Despejamos x de la segunda ecuación: x = y + 1.",
            "Sustituimos en la primera: 2(y + 1) + 3y = 12.",
            "Resolvemos: 2y + 2 + 3y = 12, entonces 5y = 10 y y = 2.",
            "Calculamos x: x = 2 + 1 = 3. Comprobamos: 2(3) + 3(2) = 12 y 3 − 2 = 1.",
        ],
        "respuesta": "La solución es x = 3, y = 2.",
        "consigna": "Resuelve por sustitución: 3x + 2y = 16; x + y = 6.",
    },
    21: {
        "titulo": "Combinación de matrices",
        "enunciado": (
            "Dadas A = [[1, 2], [3, 4]] y B = [[0, 5], [−1, 2]], calcula 2A − B."
        ),
        "pasos": [
            "Calculamos 2A = [[2, 4], [6, 8]].",
            "Restamos B elemento a elemento: 2A − B = [[2 − 0, 4 − 5], [6 − (−1), 8 − 2]].",
            "El resultado es [[2, −1], [7, 6]].",
        ],
        "respuesta": "2A − B = [[2, −1], [7, 6]].",
        "consigna": "Dadas A = [[3, −1], [2, 5]] y B = [[1, 4], [0, 2]], calcula A + B y 2A.",
    },
    22: {
        "titulo": "Máximo de una parábola",
        "enunciado": (
            "Analiza f(x) = −x² + 6x − 5: calcula el vértice, el eje de simetría, las "
            "intersecciones con los ejes y el valor máximo."
        ),
        "pasos": [
            "Coeficientes: a = −1, b = 6, c = −5. Como a < 0, la parábola se abre hacia abajo y tiene un máximo.",
            "Vértice: xᵥ = −b/(2a) = −6/(−2) = 3; yᵥ = f(3) = −9 + 18 − 5 = 4. Vértice (3, 4).",
            "Eje de simetría: x = 3. Intersección con y: (0, −5).",
            "Raíces: −x² + 6x − 5 = 0, entonces x² − 6x + 5 = 0; (x − 1)(x − 5) = 0; x = 1 y x = 5.",
        ],
        "respuesta": "Vértice (3, 4); eje x = 3; raíces 1 y 5; corte con y en (0, −5); valor máximo 4.",
        "consigna": "Analiza f(x) = x² − 6x + 8: calcula vértice, eje de simetría, raíces y gráfica.",
    },
    23: {
        "titulo": "Ahorro con progresión aritmética",
        "enunciado": (
            "Una persona ahorra 5 dólares el primer mes y aumenta 3 dólares cada mes. "
            "¿Cuánto ahorra en el mes 12 y cuánto acumula en esos 12 meses?"
        ),
        "pasos": [
            "Datos: a₁ = 5; d = 3; n = 12.",
            "Término 12: a₁₂ = 5 + (12 − 1)(3) = 5 + 33 = 38 dólares.",
            "Suma: S₁₂ = 12(5 + 38)/2 = 12 × 43/2 = 258 dólares.",
        ],
        "respuesta": "En el mes 12 ahorra 38 dólares y en total acumula 258 dólares.",
        "consigna": "Una progresión aritmética tiene a₁ = 10 y d = 4. Calcula el término 15 y la suma de los primeros 15 términos.",
    },
    24: {
        "titulo": "Probabilidad de extraer dos caramelos rojos",
        "enunciado": (
            "Una bolsa contiene 4 caramelos rojos y 6 azules. Si se extraen 2 caramelos "
            "al azar sin reemplazo, ¿cuál es la probabilidad de que ambos sean rojos?"
        ),
        "pasos": [
            "Casos posibles: C(10, 2) = 10!/(2!·8!) = 45.",
            "Casos favorables: C(4, 2) = 4!/(2!·2!) = 6.",
            "Probabilidad: P = 6/45 = 2/15 ≈ 0,133.",
        ],
        "respuesta": "La probabilidad es 2/15, aproximadamente 0,133 o 13,3 %.",
        "consigna": "Una bolsa tiene 5 caramelos rojos y 7 verdes. Si se extraen 3, calcula la probabilidad de obtener 2 rojos y 1 verde.",
    },
}
