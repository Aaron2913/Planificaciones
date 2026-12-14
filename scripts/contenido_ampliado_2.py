# -*- coding: utf-8 -*-
"""Contenido ampliado de las planificaciones 9 a 16."""

CONTEXTOS = {
    9: (
        "Empujar un carrito de compras, patear un balón o frenar un automóvil permite "
        "observar que la aceleración depende de la fuerza neta y de la masa. La "
        "segunda ley de Newton cuantifica esa relación y se aplica en el diseño de "
        "vehículos, deportes y máquinas."
    ),
    10: (
        "Los cometas y los satélites cambian su rapidez según su distancia al Sol o "
        "al planeta. La segunda ley de Kepler explica por qué un cuerpo se mueve más "
        "rápido en el perihelio y más lento en el afelio, un fenómeno observable en "
        "las órbitas del sistema solar."
    ),
    11: (
        "Un automóvil que acelera, un tren que frena o una bicicleta que baja una "
        "pendiente cambian su velocidad de manera constante. El MRUV describe esos "
        "cambios con ecuaciones y gráficas que permiten calcular velocidad, distancia "
        "y tiempo."
    ),
    12: (
        "Soltar una piedra, lanzar una pelota o medir la altura de un edificio son "
        "aplicaciones de la caída libre y del lanzamiento vertical. La gravedad "
        "produce una aceleración constante hacia abajo que permite predecir el "
        "movimiento de los cuerpos."
    ),
    13: (
        "Caminar, nadar, saltar o el despegue de un cohete son ejemplos de acción y "
        "reacción. Las fuerzas aparecen en pares que actúan sobre cuerpos diferentes, "
        "y comprenderlo permite explicar la propulsión y el movimiento en la vida "
        "cotidiana."
    ),
    14: (
        "Factorizar permite simplificar expresiones de áreas, costos y volúmenes. El "
        "factor común monomio es el mayor factor que divide a todos los términos y "
        "se utiliza para reescribir una expresión como el producto de un monomio por "
        "otro polinomio."
    ),
    15: (
        "La diferencia de cuadrados aparece al calcular áreas, simplificar "
        "expresiones y realizar cálculos mentales como 99² − 1. Reconocerla permite "
        "factorizar rápidamente binomios y comprobar la equivalencia con la expresión "
        "original."
    ),
    16: (
        "Para comparar distancias astronómicas, presupuestos nacionales o tamaños de "
        "células se suman y restan cantidades en notación científica. Antes de operar "
        "es necesario igualar los exponentes para que las potencias de diez "
        "representen la misma unidad de magnitud."
    ),
}

INDICADORES = {
    9: [
        "Relaciona fuerza neta, masa y aceleración en situaciones de empuje, frenado o deporte.",
        "Aplica F = m·a y despeja variables en problemas cotidianos, con unidades del SI.",
        "Explica cómo cambia la aceleración al variar la fuerza o la masa.",
    ],
    10: [
        "Reconoce el perihelio y el afelio y explica por qué un planeta cambia su rapidez orbital.",
        "Aplica la relación r₁·v₁ = r₂·v₂ en situaciones de cometas y satélites.",
        "Interpreta la segunda ley de Kepler en contextos astronómicos y verifica la coherencia del resultado.",
    ],
    11: [
        "Diferencia MRU y MRUV a partir de situaciones de aceleración y frenado.",
        "Aplica las ecuaciones del MRUV en problemas de transporte y deporte.",
        "Interpreta gráficas velocidad-tiempo y explica el significado de la pendiente.",
    ],
    12: [
        "Distingue caída libre y lanzamiento vertical en situaciones cotidianas y deportivas.",
        "Aplica las ecuaciones del movimiento vertical con g = 9,8 m/s² y una convención de signos clara.",
        "Interpreta el significado de la velocidad y la aceleración en el punto más alto.",
    ],
    13: [
        "Identifica pares de acción y reacción en situaciones de caminar, nadar, saltar o propulsión.",
        "Explica por qué las fuerzas de un par actúan sobre cuerpos diferentes y no se cancelan.",
        "Representa y argumenta pares de fuerzas en contextos cotidianos.",
    ],
    14: [
        "Identifica el máximo factor común numérico y literal en expresiones de áreas y costos.",
        "Factoriza por factor común monomio y comprueba la equivalencia.",
        "Explica el procedimiento y corrige errores de signos y exponentes.",
    ],
    15: [
        "Reconoce diferencias de cuadrados en expresiones algebraicas y geométricas.",
        "Factoriza aplicando (a + b)(a − b) y comprueba el resultado.",
        "Utiliza la diferencia de cuadrados para simplificar cálculos y expresiones.",
    ],
    16: [
        "Reconoce cuándo es necesario igualar exponentes para sumar o restar en notación científica.",
        "Resuelve sumas y restas con datos astronómicos o microscópicos.",
        "Expresa e interpreta el resultado en notación científica correcta.",
    ],
}

EJEMPLOS_CLASE = {
    9: {
        "titulo": "Misma fuerza, distinta masa",
        "enunciado": (
            "Se aplica una fuerza neta de 36 N a un carrito de 12 kg. Calcula su "
            "aceleración y compárala con la de otro carrito de 24 kg sometido a la "
            "misma fuerza."
        ),
        "pasos": [
            "Datos: F = 36 N; m₁ = 12 kg; m₂ = 24 kg.",
            "Para el primer carrito: a₁ = F/m₁ = 36 N / 12 kg = 3 m/s².",
            "Para el segundo carrito: a₂ = F/m₂ = 36 N / 24 kg = 1,5 m/s².",
            "Al duplicar la masa y mantener la fuerza, la aceleración se reduce a la mitad.",
        ],
        "respuesta": "La aceleración es 3 m/s² para 12 kg y 1,5 m/s² para 24 kg.",
    },
    10: {
        "titulo": "Velocidad de un cometa en el afelio",
        "enunciado": (
            "Un cometa pasa por el perihelio a 0,5 UA con una velocidad de 60 km/s. "
            "Si su afelio está a 2,5 UA, calcula su velocidad en ese punto."
        ),
        "pasos": [
            "Por la segunda ley de Kepler, r₁ · v₁ = r₂ · v₂ en los puntos donde la velocidad es perpendicular al radio vector.",
            "Datos: r₁ = 0,5 UA; v₁ = 60 km/s; r₂ = 2,5 UA.",
            "Sustituimos: 0,5 × 60 = 2,5 × v₂, es decir, 30 = 2,5v₂.",
            "Despejamos: v₂ = 30/2,5 = 12 km/s.",
        ],
        "respuesta": "La velocidad del cometa en el afelio es 12 km/s.",
    },
    11: {
        "titulo": "Aceleración constante desde el reposo",
        "enunciado": (
            "Un automóvil parte del reposo con una aceleración constante de 2 m/s² "
            "durante 5 s. Calcula su velocidad final y la distancia recorrida."
        ),
        "pasos": [
            "Datos: v₀ = 0 m/s; a = 2 m/s²; t = 5 s.",
            "Velocidad: v = v₀ + a·t = 0 + 2(5) = 10 m/s.",
            "Distancia: x = v₀·t + ½·a·t² = 0 + ½(2)(5²) = 25 m.",
            "También se puede comprobar con v² = v₀² + 2aΔx: 100 = 0 + 2(2)(25).",
        ],
        "respuesta": "La velocidad final es 10 m/s y la distancia recorrida es 25 m.",
    },
    12: {
        "titulo": "Caída de una piedra",
        "enunciado": (
            "Se deja caer una piedra desde una altura de 44,1 m. Considera g = 9,8 m/s² "
            "y calcula el tiempo de caída y la velocidad con la que llega al suelo."
        ),
        "pasos": [
            "Datos: v₀ = 0 m/s; h = 44,1 m; g = 9,8 m/s².",
            "Altura: h = ½·g·t². Despejamos t = √(2h/g) = √(2 × 44,1 / 9,8) = √9 = 3 s.",
            "Velocidad: v = g·t = 9,8 × 3 = 29,4 m/s, dirigida hacia abajo.",
        ],
        "respuesta": "La piedra tarda 3 s en caer y llega al suelo a 29,4 m/s.",
    },
    13: {
        "titulo": "Dos patinadores que se empujan",
        "enunciado": (
            "Dos patinadores en reposo se empujan con una fuerza de 120 N. Uno tiene "
            "40 kg y el otro 60 kg. Calcula la aceleración de cada uno y explica el "
            "par acción-reacción."
        ),
        "pasos": [
            "La fuerza que ejerce el primero sobre el segundo y la que ejerce el segundo sobre el primero tienen igual magnitud (120 N) y sentidos opuestos.",
            "Aceleración del patinador de 40 kg: a₁ = 120/40 = 3 m/s².",
            "Aceleración del patinador de 60 kg: a₂ = 120/60 = 2 m/s².",
            "Las fuerzas no se cancelan porque actúan sobre cuerpos diferentes.",
        ],
        "respuesta": "El patinador de 40 kg acelera a 3 m/s² y el de 60 kg a 2 m/s², en sentidos opuestos.",
    },
    14: {
        "titulo": "Factor común en tres términos",
        "enunciado": "Factoriza por factor común monomio: 8x³y² − 12x²y + 4xy.",
        "pasos": [
            "El MCD de 8, 12 y 4 es 4. La menor potencia de x es x y la menor potencia de y es y.",
            "El factor común es 4xy.",
            "Dividimos cada término entre 4xy: 8x³y² ÷ 4xy = 2x²y; −12x²y ÷ 4xy = −3x; 4xy ÷ 4xy = 1.",
            "Comprobamos: 4xy(2x²y − 3x + 1) = 8x³y² − 12x²y + 4xy.",
        ],
        "respuesta": "8x³y² − 12x²y + 4xy = 4xy(2x²y − 3x + 1).",
    },
    15: {
        "titulo": "Diferencia de cuadrados con coeficientes",
        "enunciado": "Factoriza: 9x² − 16 y comprueba el resultado.",
        "pasos": [
            "Identificamos los cuadrados: 9x² = (3x)² y 16 = 4².",
            "Aplicamos a² − b² = (a + b)(a − b): 9x² − 16 = (3x + 4)(3x − 4).",
            "Comprobamos: (3x + 4)(3x − 4) = 9x² − 12x + 12x − 16 = 9x² − 16.",
        ],
        "respuesta": "9x² − 16 = (3x + 4)(3x − 4).",
    },
    16: {
        "titulo": "Suma y resta con exponentes distintos",
        "enunciado": (
            "Calcula 3,2 × 10⁵ + 4,7 × 10⁴ y 8,5 × 10⁻³ − 2,1 × 10⁻³. Expresa los "
            "resultados en notación científica."
        ),
        "pasos": [
            "En la suma, igualamos exponentes: 4,7 × 10⁴ = 0,47 × 10⁵.",
            "Sumamos los coeficientes: 3,2 × 10⁵ + 0,47 × 10⁵ = 3,67 × 10⁵.",
            "En la resta, los exponentes ya coinciden: 8,5 × 10⁻³ − 2,1 × 10⁻³ = 6,4 × 10⁻³.",
        ],
        "respuesta": "3,2 × 10⁵ + 4,7 × 10⁴ = 3,67 × 10⁵ y 8,5 × 10⁻³ − 2,1 × 10⁻³ = 6,4 × 10⁻³.",
    },
}

EVALUACIONES = {
    9: {
        "titulo": "Automóvil que acelera",
        "enunciado": (
            "Un automóvil de 1500 kg pasa del reposo a 20 m/s en 8 s. Calcula su "
            "aceleración y la fuerza neta que actúa sobre él."
        ),
        "pasos": [
            "Aceleración: a = (v − v₀)/t = (20 − 0)/8 = 2,5 m/s².",
            "Segunda ley de Newton: F = m·a = 1500 × 2,5 = 3750 N.",
        ],
        "respuesta": "La aceleración es 2,5 m/s² y la fuerza neta es 3750 N.",
        "consigna": "Una pelota de 0,5 kg recibe una fuerza neta de 20 N. Calcula su aceleración.",
    },
    10: {
        "titulo": "Velocidad de la Tierra en el afelio",
        "enunciado": (
            "La Tierra pasa por el perihelio a 147,1 × 10⁶ km con una velocidad de "
            "30,3 km/s. Si en el afelio se encuentra a 152,1 × 10⁶ km, calcula su "
            "velocidad en ese punto."
        ),
        "pasos": [
            "Aplicamos r₁·v₁ = r₂·v₂.",
            "Sustituimos: (147,1 × 10⁶)(30,3) = (152,1 × 10⁶)·v₂.",
            "Despejamos: v₂ = (147,1 × 30,3)/152,1 ≈ 29,3 km/s.",
        ],
        "respuesta": "La velocidad de la Tierra en el afelio es aproximadamente 29,3 km/s.",
        "consigna": "Un cometa pasa por el perihelio a 1 UA con 40 km/s y su afelio está a 4 UA. Calcula su velocidad en el afelio.",
    },
    11: {
        "titulo": "Motocicleta que acelera",
        "enunciado": (
            "Una motocicleta que viaja a 5 m/s acelera uniformemente a 3 m/s² durante "
            "4 s. Calcula su velocidad final y la distancia recorrida."
        ),
        "pasos": [
            "Datos: v₀ = 5 m/s; a = 3 m/s²; t = 4 s.",
            "Velocidad: v = v₀ + a·t = 5 + 3(4) = 17 m/s.",
            "Distancia: x = v₀·t + ½·a·t² = 5(4) + ½(3)(16) = 20 + 24 = 44 m.",
        ],
        "respuesta": "La velocidad final es 17 m/s y la distancia recorrida es 44 m.",
        "consigna": "Un automóvil viaja a 10 m/s y acelera a 2 m/s² durante 6 s. Calcula su velocidad final y la distancia recorrida.",
    },
    12: {
        "titulo": "Pelota lanzada hacia arriba",
        "enunciado": (
            "Una pelota se lanza verticalmente hacia arriba con una velocidad de "
            "15 m/s. Considera g = 9,8 m/s² y calcula el tiempo de subida, la altura "
            "máxima y el tiempo total de vuelo."
        ),
        "pasos": [
            "En el punto más alto la velocidad es cero: v = v₀ − g·t = 0.",
            "Tiempo de subida: t = v₀/g = 15/9,8 ≈ 1,53 s.",
            "Altura máxima: h = v₀²/(2g) = 15²/(2 × 9,8) = 225/19,6 ≈ 11,48 m.",
            "El tiempo total de vuelo es el doble del tiempo de subida: ≈ 3,06 s.",
        ],
        "respuesta": "Sube en 1,53 s, alcanza 11,48 m y regresa al mismo nivel en 3,06 s.",
        "consigna": "Se deja caer un objeto desde 80 m. Calcula el tiempo de caída y la velocidad con la que llega al suelo.",
    },
    13: {
        "titulo": "Patada a un balón",
        "enunciado": (
            "Un futbolista patea un balón de 0,45 kg con una fuerza de 200 N. Calcula "
            "la aceleración del balón y describe el par acción-reacción."
        ),
        "pasos": [
            "Aceleración del balón: a = F/m = 200/0,45 ≈ 444,4 m/s².",
            "El pie ejerce 200 N sobre el balón; el balón ejerce 200 N sobre el pie, en sentido opuesto.",
            "Las fuerzas actúan sobre cuerpos diferentes: una sobre el balón y otra sobre el pie, por eso no se cancelan.",
        ],
        "respuesta": "El balón acelera aproximadamente 444,4 m/s² y el pie recibe una fuerza de 200 N en sentido opuesto.",
        "consigna": "Explica, con la tercera ley de Newton, cómo se impulsa un cohete al expulsar gases hacia abajo.",
    },
    14: {
        "titulo": "Factor común con potencias",
        "enunciado": "Factoriza: 18a⁴b³ − 24a³b² + 6a²b.",
        "pasos": [
            "El MCD de 18, 24 y 6 es 6. La menor potencia de a es a² y la menor de b es b.",
            "El factor común es 6a²b.",
            "Dividimos: 18a⁴b³ ÷ 6a²b = 3a²b²; −24a³b² ÷ 6a²b = −4ab; 6a²b ÷ 6a²b = 1.",
            "Comprobamos: 6a²b(3a²b² − 4ab + 1) = 18a⁴b³ − 24a³b² + 6a²b.",
        ],
        "respuesta": "18a⁴b³ − 24a³b² + 6a²b = 6a²b(3a²b² − 4ab + 1).",
        "consigna": "Factoriza: 15m⁴n² + 20m³n³ − 5m²n².",
    },
    15: {
        "titulo": "Diferencia de cuadrados con potencias mayores",
        "enunciado": "Factoriza: 64x⁶ − 9y².",
        "pasos": [
            "Reconocemos los cuadrados: 64x⁶ = (8x³)² y 9y² = (3y)².",
            "Aplicamos a² − b² = (a + b)(a − b): 64x⁶ − 9y² = (8x³ + 3y)(8x³ − 3y).",
            "Comprobamos: (8x³ + 3y)(8x³ − 3y) = 64x⁶ − 24x³y + 24x³y − 9y² = 64x⁶ − 9y².",
        ],
        "respuesta": "64x⁶ − 9y² = (8x³ + 3y)(8x³ − 3y).",
        "consigna": "Factoriza: 49a⁴ − 25b⁶.",
    },
    16: {
        "titulo": "Diferencia de distancias",
        "enunciado": (
            "La distancia de la Tierra al Sol es 1,5 × 10⁸ km y la distancia de la "
            "Tierra a la Luna es 3,8 × 10⁵ km. Calcula la diferencia entre ambas "
            "distancias en notación científica."
        ),
        "pasos": [
            "Igualamos exponentes: 3,8 × 10⁵ km = 0,0038 × 10⁸ km.",
            "Restamos: 1,5 × 10⁸ − 0,0038 × 10⁸ = 1,4962 × 10⁸ km.",
        ],
        "respuesta": "La diferencia es 1,4962 × 10⁸ km, aproximadamente 1,5 × 10⁸ km.",
        "consigna": "Calcula 7,5 × 10⁶ − 3,2 × 10⁵ y expresa el resultado en notación científica.",
    },
}
