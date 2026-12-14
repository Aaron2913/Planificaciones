# Plan de clase N.º 03: Método de Cramer

> **UNIDAD EDUCATIVA “CRISTO REY”**  
> **UNIVERSIDAD TÉCNICA DE MANABÍ**  
> Pedagogía de las ciencias experimentales de la Matemática y Física  
> **Año lectivo:** 2026

## 1. Datos informativos

| Campo | Detalle |
|---|---|
| **Docente** | Lic. Allyson Campoverde Gaona |
| **Área** | Matemática |
| **Asignatura** | Matemática |
| **Grado / curso** | 3ero BGU |
| **Paralelo** | A, B |
| **Unidad** | Unidad #1: Matrices reales M2×2[R] |
| **Bloque curricular** | 1 |
| **Tema** | Método de Cramer |
| **Subtemas** | Método de Cramer.<br>Determinantes de orden 2 y 3. |
| **Objetivo específico** | Resolver sistemas de ecuaciones lineales mediante el método de Cramer, aplicando el cálculo de determinantes de orden 2 y 3 para desarrollar el razonamiento lógico, verificar la validez de los procedimientos y resolver problemas matemáticos. |

## 2. Planificación

### Destreza con criterio de desempeño

**M.5.1.18. Calcular determinantes de matrices reales cuadradas de orden 2 y 3 para resolver sistemas de ecuaciones.**

### Criterio de evaluación e indicador

CE.M.5.2. Emplea sistemas de ecuaciones 3x3 aplicando diferentes métodos, incluida la eliminación gaussiana; opera con matrices cuadradas y de orden mxn.

**Indicador para la evaluación del criterio:** Opera con matrices de hasta tercer orden, calcula el determinante, la matriz inversa y las aplica en sistemas de ecuaciones. (I.3.) I.M.5.2.2.

| Eje transversal | Períodos | Fecha |
|---|---|---|
| La protección del medio ambiente | Dos periodos de 40 minutos | Miércoles, 3 de junio de 2026 |

### Actividades

#### Experiencia

- La docente organiza a los estudiantes en equipos y presenta una situación de compras en una papelería.
- Primera compra: 1 cuaderno, 2 esferográficos y 1 marcador cuestan $10.
- Segunda compra: 2 cuadernos, 1 esferográfico y 3 marcadores cuestan $19.
- Tercera compra: 3 cuadernos, 2 esferográficos y 2 marcadores cuestan $22.
- Los equipos representan la situación mediante un sistema de tres ecuaciones lineales con tres incógnitas y proponen una estrategia de solución.

#### Reflexión

- ¿Qué conocimientos utilizaron para plantear el sistema de ecuaciones?
- ¿Qué estrategias propusieron para encontrar el precio de cada artículo?
- ¿Qué dificultades encontraron al resolver un sistema con tres incógnitas?
- ¿Consideran que existe un procedimiento más organizado y preciso para resolver este tipo de sistemas? ¿Por qué?

#### Conceptualización

**Contexto:** En una papelería, una cafetería o una feria se compran combinaciones de productos con precios desconocidos. El método de Cramer permite obtener cada precio usando determinantes, de manera ordenada y comprobable, cuando el determinante principal es diferente de cero.

**Desarrollo conceptual:**

- Los estudiantes leen el contenido “Resolución de sistemas de ecuaciones lineales mediante determinantes” del Texto de Matemática de 3.º BGU (págs. 23 y 24).
- La docente explica cómo se calcula un determinante de orden 2 y uno de orden 3, usando la regla de Sarrus para el caso 3×3.
- Se presenta la fórmula de Cramer: x = Dx/D, y = Dy/D, z = Dz/D, siempre que D sea diferente de cero.
- La docente resuelve un ejemplo completo en la pizarra y aclara las dudas.
- Los estudiantes sistematizan el procedimiento y el ejemplo en sus cuadernos.

**Ejercicio resuelto en clase:** Sistema 3x3 resuelto por determinantes

*Resuelve por Cramer: x + y + z = 6; 2x − y + z = 3; x + 2y − z = 2.*

- Calculamos el determinante principal con la regla de Sarrus: D = 1[(−1)(−1) − (1)(2)] − 1[(2)(−1) − (1)(1)] + 1[(2)(2) − (−1)(1)] = −1 + 3 + 5 = 7.
- Calculamos Dx = 6[(−1)(−1) − (1)(2)] − 1[(3)(−1) − (1)(2)] + 1[(3)(2) − (−1)(2)] = −6 + 5 + 8 = 7.
- Calculamos Dy = 1[(3)(−1) − (1)(2)] − 6[(2)(−1) − (1)(1)] + 1[(2)(2) − (3)(1)] = −5 + 18 + 1 = 14.
- Calculamos Dz = 1[(−1)(2) − (3)(2)] − 1[(2)(2) − (3)(1)] + 6[(2)(2) − (−1)(1)] = −8 − 1 + 30 = 21.
- Aplicamos las fórmulas: x = Dx/D = 7/7 = 1; y = Dy/D = 14/7 = 2; z = Dz/D = 21/7 = 3.

**Respuesta:** La solución es x = 1, y = 2, z = 3.

#### Aplicación

- Los estudiantes resuelven de manera individual el ejercicio 9 de la página 25 del Texto de Matemática de 3.º BGU.
- En parejas, contrastan los procedimientos, verifican los resultados y justifican la validez de la solución obtenida.
- La docente retroalimenta y corrige los errores de signos y de cálculo de determinantes.

### Recursos

- Texto de Matemática de 3.º BGU.
- Pizarra y marcadores.
- Cuaderno y lápiz.
- Tarjetas con situaciones cotidianas.
- Calculadora.

### Indicadores de logro

**Contexto:** Se valoran en situaciones de compras en papelería, cafetería y feria, así como en las producciones y explicaciones que realiza el estudiante durante la clase.

- Plantea sistemas de ecuaciones a partir de compras o mezclas con precios desconocidos.
- Calcula determinantes de orden 2 y 3 y aplica la regla de Cramer en contextos cotidianos.
- Comprueba e interpreta los valores obtenidos, verificando que satisfagan el sistema.

### Actividad de evaluación

**Cinco tarjetas de situaciones cotidianas para aplicar el método de Cramer.**

**Ejercicio de evaluación resuelto:** Precios de una cafetería por Cramer

*Resuelve por Cramer: x + y + z = 6; 3x − y + z = 8; x + 2y − z = 1.*

- Calculamos el determinante principal: D = 1[(−1)(−1) − (1)(2)] − 1[(3)(−1) − (1)(1)] + 1[(3)(2) − (−1)(1)] = −1 + 4 + 7 = 10.
- Calculamos Dx = 6[(−1)(−1) − (1)(2)] − 1[(8)(−1) − (1)(1)] + 1[(8)(2) − (−1)(1)] = −6 + 9 + 17 = 20.
- Calculamos Dy = 1[(8)(−1) − (1)(1)] − 6[(3)(−1) − (1)(1)] + 1[(3)(1) − (8)(1)] = −9 + 24 − 5 = 10.
- Calculamos Dz = 1[(−1)(1) − (8)(2)] − 1[(3)(1) − (8)(1)] + 6[(3)(2) − (−1)(1)] = −17 + 5 + 42 = 30.
- Aplicamos Cramer: x = 20/10 = 2; y = 10/10 = 1; z = 30/10 = 3.

**Respuesta:** La solución es x = 2, y = 1, z = 3.

**Consigna para el estudiante:** Resuelve por Cramer: x + y + z = 9; 2x − y + z = 8; x + 2y − z = 3.

**Pasos de la actividad de evaluación:**

- Cada equipo selecciona una de las cinco tarjetas: compras en la papelería, entradas al cine, campaña de reforestación, compras en el mercado o cafetería escolar.
- Identificar los datos y las incógnitas presentes en la situación.
- Plantear el sistema de ecuaciones lineales que representa la situación.
- Construir las matrices correspondientes y calcular el determinante principal y los determinantes asociados a cada incógnita.
- Aplicar el método de Cramer para determinar el valor de las incógnitas.
- Comprobar los resultados mediante sustitución y explicar su significado en el contexto.

**Técnica:** Resolución de problemas contextualizados.  
**Instrumento:** Cuestionario con cinco preguntas, dos puntos por pregunta.

#### Rúbrica / lista de cotejo

| Criterio | Logrado (2) | En proceso (1) | No logrado (0) |
|---|:---:|:---:|:---:|
| Identifica los datos y las incógnitas de la situación problemática. | ☐ | ☐ | ☐ |
| Plantea correctamente el sistema de ecuaciones lineales. | ☐ | ☐ | ☐ |
| Calcula con orden el determinante principal y los determinantes asociados. | ☐ | ☐ | ☐ |
| Aplica el método de Cramer y obtiene la solución del sistema. | ☐ | ☐ | ☐ |
| Comprueba los resultados y explica su significado en el contexto. | ☐ | ☐ | ☐ |

## 3. Adaptaciones curriculares

| NEE / Tipo | Adaptación curricular |
|---|---|
| Trastorno de Déficit de Atención con Hiperactividad (TDAH) | Grado 2 (no significativa) |

**Definición:** Trastorno neurológico que se manifiesta por dificultades para mantener la atención, seguir reglas, planificar y organizar actividades, junto con movimiento constante e impulsividad. Su intensidad puede disminuir con el tiempo y con apoyos adecuados.

**Características:**

- Deja tareas inconclusas y no cumple con sus deberes.
- No atiende detalles y comete errores en su trabajo.
- Parece no escuchar cuando se le habla.
- Presenta dificultades para organizarse y mantener la concentración.
- Se distrae con estímulos externos y olvida instrucciones.

**Apoyos:**

- Verificar que el estudiante comprenda la tarea antes de comenzar.
- Dar una instrucción a la vez, breve y acompañada de un ejemplo.
- Ubicarlo cerca del docente, lejos de puertas y ventanas.
- Usar señales visuales, tarjetas de colores y control próximo.
- Reconocer los logros parciales y mantener una comunicación cercana.

### Adaptación aplicada a esta planificación

**La destreza no se modifica.** Se mantienen la destreza con criterio de desempeño, el criterio de evaluación y el indicador oficial. Los apoyos se aplican en los momentos de la clase y en los recursos, de acuerdo con la NEE.

| Momento | Ajuste |
|---|---|
| **Experiencia** | Presentar la situación en una tarjeta con una sola instrucción, un ejemplo y un tiempo breve; asignar un rol concreto dentro del grupo. |
| **Reflexión** | Formular una pregunta a la vez, dar de 20 a 30 segundos para pensar y permitir responder oralmente o con una palabra clave. |
| **Conceptualización** | Entregar un organizador gráfico con los pasos numerados, modelar el ejemplo y usar colores para resaltar datos y fórmulas. |
| **Aplicación** | Trabajar en bloques de dos ejercicios con una pausa activa breve; verificar el primer ejercicio antes de continuar. |
| **Recursos** | Tarjeta de instrucciones, organizador gráfico, temporizador visible y señal de turno. |
| **Indicadores de logro** | Valorar los indicadores con tiempo adicional, registro de avances parciales y retroalimentación inmediata. |

**Ajustes específicos de esta clase:**

- Presentar la situación en una tarjeta con letra amplia y pasos numerados.
- Asignar roles breves dentro del equipo y rotarlos durante la actividad.
- Usar una plantilla con los determinantes ya organizados para reducir la carga visual.
- Dar tiempo adicional y acompañamiento cercano durante los cálculos.

## Bibliografía

- Ministerio de Educación del Ecuador. (2021). Matemática 3: Texto del estudiante. Tercero de Bachillerato General Unificado. Editorial Don Bosco.
https://app.box.com/s/6shdd9nlbe1bnrj6i3532xg4et3jp3r9
- Ministerio de Educación del Ecuador. (2025). Currículo priorizado de Bachillerato con énfasis en competencias comunicacionales, matemáticas, digitales y socioemocionales. https://educacion.gob.ec/wp-content/uploads/downloads/2025/08/Curriculo-Priorizado-Bachillerato.pdf
- Ministerio de Educación del Ecuador. (2013). Guía de adaptaciones curriculares para la educación inclusiva. https://educacion.gob.ec/wp-content/uploads/downloads/2019/05/Guia-de-adaptaciones-curriculares-para-educacion-inclusiva.pdf
- Ministerio de Educación del Ecuador. (2023). Orientaciones para el inicio del año escolar para el régimen Costa-Galápagos 2023–2024. https://recursos.educacion.gob.ec/wp-content/uploads/2023/05/orientaciones-inicio-escolar-costa-galapagos.pdf

## Firmas

| ELABORADO | REVISADO | APROBADO |
|---|---|---|
| Allyson Campoverde Gaona | Tutor(a) de Prácticas: PHD. Montenegro León Sandra Elizabeth | Docente Supervisor(a): Ing. Katia Flores |
| Firma: | Firma: | Firma: |
