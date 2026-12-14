# -*- coding: utf-8 -*-
"""Contenido ampliado consolidado de las 24 planificaciones."""

from contenido_ampliado_1 import (
    CONTEXTOS as CONTEXTOS_1,
    EVALUACIONES as EVALUACIONES_1,
    EJEMPLOS_CLASE as EJEMPLOS_CLASE_1,
    INDICADORES as INDICADORES_1,
)
from contenido_ampliado_2 import (
    CONTEXTOS as CONTEXTOS_2,
    EVALUACIONES as EVALUACIONES_2,
    EJEMPLOS_CLASE as EJEMPLOS_CLASE_2,
    INDICADORES as INDICADORES_2,
)
from contenido_ampliado_3 import (
    CONTEXTOS as CONTEXTOS_3,
    EVALUACIONES as EVALUACIONES_3,
    EJEMPLOS_CLASE as EJEMPLOS_CLASE_3,
    INDICADORES as INDICADORES_3,
)

CONTEXTOS = {**CONTEXTOS_1, **CONTEXTOS_2, **CONTEXTOS_3}
INDICADORES = {**INDICADORES_1, **INDICADORES_2, **INDICADORES_3}
EJEMPLOS_CLASE = {**EJEMPLOS_CLASE_1, **EJEMPLOS_CLASE_2, **EJEMPLOS_CLASE_3}
EVALUACIONES = {**EVALUACIONES_1, **EVALUACIONES_2, **EVALUACIONES_3}

# Cada NEE ajusta los cuatro momentos de la clase, los recursos y los
# indicadores. La destreza, el criterio y el indicador oficial no se modifican.
NEE_AJUSTES_FASE = {
    "TDAH": {
        "experiencia": (
            "Presentar la situación en una tarjeta con una sola instrucción, un "
            "ejemplo y un tiempo breve; asignar un rol concreto dentro del grupo."
        ),
        "reflexion": (
            "Formular una pregunta a la vez, dar de 20 a 30 segundos para pensar y "
            "permitir responder oralmente o con una palabra clave."
        ),
        "conceptualizacion": (
            "Entregar un organizador gráfico con los pasos numerados, modelar el "
            "ejemplo y usar colores para resaltar datos y fórmulas."
        ),
        "aplicacion": (
            "Trabajar en bloques de dos ejercicios con una pausa activa breve; "
            "verificar el primer ejercicio antes de continuar."
        ),
        "recursos": (
            "Tarjeta de instrucciones, organizador gráfico, temporizador visible y "
            "señal de turno."
        ),
        "indicadores": (
            "Valorar los indicadores con tiempo adicional, registro de avances "
            "parciales y retroalimentación inmediata."
        ),
    },
    "DISCALCULIA": {
        "experiencia": (
            "Usar material concreto o una representación visual y leer los datos en "
            "voz alta antes de manipularlos."
        ),
        "reflexion": (
            "Apoyar la pregunta con un esquema o un ejemplo resuelto y permitir que "
            "el estudiante explique el procedimiento con sus palabras."
        ),
        "conceptualizacion": (
            "Entregar una ficha con fórmulas, unidades y un ejemplo resuelto; "
            "colorear datos, incógnita y operación."
        ),
        "aplicacion": (
            "Resolver un ejercicio por vez con una plantilla de pasos, calculadora y "
            "verificación conjunta del resultado."
        ),
        "recursos": (
            "Calculadora, ficha de fórmulas y unidades, plantilla de pasos y material "
            "concreto."
        ),
        "indicadores": (
            "Valorar los mismos indicadores con calculadora, plantilla y tiempo "
            "adicional, priorizando el procedimiento y la interpretación."
        ),
    },
    "DISLEXIA": {
        "experiencia": (
            "Leer la consigna en voz alta, presentar el material con letra amplia y "
            "acompañar con imágenes o esquemas."
        ),
        "reflexion": (
            "Permitir respuestas orales, dibujos o palabras clave; evitar la lectura "
            "pública y dar tiempo para organizar la idea."
        ),
        "conceptualizacion": (
            "Usar un texto breve con palabras clave resaltadas y un esquema; leer "
            "junto con el estudiante y verificar la comprensión."
        ),
        "aplicacion": (
            "Permitir dictado, respuesta oral o esquema; reducir la cantidad de texto "
            "escrito y dar tiempo adicional."
        ),
        "recursos": (
            "Texto ampliado, tarjetas con palabras clave, esquemas y apoyo de lectura."
        ),
        "indicadores": (
            "Valorar los indicadores con respuesta oral o gráfica, letra amplia y "
            "tiempo adicional, sin penalizar la ortografía."
        ),
    },
}

MOMENTOS_ADAPTACION = [
    ("Experiencia", "experiencia"),
    ("Reflexión", "reflexion"),
    ("Conceptualización", "conceptualizacion"),
    ("Aplicación", "aplicacion"),
    ("Recursos", "recursos"),
    ("Indicadores de logro", "indicadores"),
]

# Contexto breve para valorar los indicadores de logro de cada plan.
INDICADORES_CONTEXTO = {
    1: "transporte, ascensores y carga de objetos",
    2: "presupuestos, precios combinados y balances",
    3: "compras en papelería, cafetería y feria",
    4: "áreas, costos y simplificación de expresiones",
    5: "datos científicos, distancias y tamaños microscópicos",
    6: "recorridos de buses, bicicletas y caminantes",
    7: "ruedas, ventiladores y juegos mecánicos",
    8: "transporte, deporte y objetos en reposo",
    9: "empujes, frenados y deportes",
    10: "cometas, planetas y satélites",
    11: "vehículos que aceleran o frenan",
    12: "caída de objetos y lanzamientos deportivos",
    13: "caminar, nadar, saltar y propulsión",
    14: "áreas, costos y expresiones algebraicas",
    15: "áreas, cálculos mentales y simplificación",
    16: "distancias astronómicas y datos microscópicos",
    17: "órbitas, mareas y satélites",
    18: "órbitas planetarias y cometas",
    19: "curvas, carreteras y seguridad vial",
    20: "compras, mezclas y reparto de costos",
    21: "inventarios, ventas y calificaciones",
    22: "trayectorias, ingresos y diseño de arcos",
    23: "ahorro, asientos y cuotas",
    24: "sorteos, loterías y selección de equipos",
}
