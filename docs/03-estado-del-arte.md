# Ejercicio 3. Estado del arte: cinco artículos

---

## Artículo 1 (Asignado): Aplicaciones de los autómatas finitos deterministas

### Ficha bibliográfica y técnica

1. **Cita en formato APA (7.ª ed.):**
   Gribkoff, E. (2013). *Applications of deterministic finite automata* [Documento de curso, ECS 120]. University of California, Davis. https://www.cs.ucdavis.edu/~rogaway/classes/120/spring13/eric-dfa.pdf

2. **Problema que aborda:**
   El texto aborda la brecha entre la definición matemática abstracta de los autómatas finitos deterministas (AFD) vista en cursos introductorios y su implementación práctica en sistemas de software y hardware reales, tales como el autocompletado de búsquedas, el diseño de protocolos de red y el control de sistemas embebidos.

3. **Método o propuesta del autor:**
   El autor presenta un recorrido práctico mediante cuatro casos de estudio concretos —búsqueda predictiva en Apache Lucene, análisis léxico, protocolos de comunicación TCP y el modelado de una máquina expendedora— ilustrando cómo los estados y transiciones abstraen el historial de entradas previas sin requerir memoria ilimitada.

4. **Resultado principal:**
   Se demuestra que los autómatas finitos deterministas y sus variantes con salida (transductores) permiten resolver tareas de reconocimiento de patrones, validación de estados y búsqueda de prefijos en tiempo lineal $O(n)$ respecto a la longitud de la entrada, manteniendo un consumo de memoria constante y predecible.

5. **Relación con la Unidad Temática I:**
   Se relaciona directamente con la definición formal de **Autómatas Finitos Deterministas (AFD)** como quíntuplas $M = (Q, \Sigma, \delta, q_0, F)$, la función de transición extendida y la noción de reconocimiento de lenguajes regulares.

6. **Aportación al trabajo del curso:**
   Su redacción clara, accesible y pedagógica facilita aterrizar conceptos formales ya revisados en clase (estados, alfabetos y transiciones) hacia estructuras de datos eficientes dentro de motores de búsqueda reales y máquinas de control cotidianas, sin barreras innecesarias de notación compleja.

### Respuestas a las preguntas específicas (Artículo 1)

* **Diferencia entre un AFD y una máquina de Mealy, y por qué el autocompletado de Apache Lucene requiere la segunda:**
  Un **AFD** clásico funciona estrictamente como un *reconocedor* binario: lee una cadena de entrada y, al finalizar, únicamente determina si pertenece o no al lenguaje según si terminó en un estado de aceptación ($q \in F$), sin producir valores asociados durante el recorrido. En cambio, una **máquina de Mealy** es un *transductor finito* cuya función de salida depende tanto del estado actual como del símbolo de entrada leído ($\lambda: Q \times \Sigma \to \Gamma$), emitiendo símbolos o pesos en cada transición. El autocompletado de **Apache Lucene** requiere una máquina de Mealy (implementada como un *Finite State Transducer* o FST) porque no basta con saber si un prefijo existe en el diccionario; el motor necesita recuperar simultáneamente las sugerencias completas asociadas y sus puntuaciones o pesos de relevancia almacenados a lo largo de las aristas del grafo.

* **Consecuencia de declarar vacío el conjunto de estados de aceptación ($F = \emptyset$) en la máquina expendedora:**
  Formalmente, el lenguaje aceptado por un autómata $M$ se define como $L(M) = \{w \in \Sigma^* \mid \hat{\delta}(q_0, w) \in F\}$. Si se establece $F = \emptyset$, ninguna cadena puede conducir a un estado final, por lo que el lenguaje reconocido por el autómata es el **lenguaje vacío** ($L(M) = \emptyset$). En el contexto de una máquina expendedora, esto tiene sentido porque el sistema no está diseñado para "terminar" y detenerse tras aceptar una palabra válida, sino para operar de forma continua e indefinida reaccionando ante monedas y botones (donde la utilidad reside en las acciones de salida o cambios de estado de saldo, no en alcanzar un estado final de aceptación).

* **Afirmación del documento que conviene verificar en una fuente arbitrada antes de citarla:**
  Dado que es un apunte de clase sin referencias bibliográficas ni revisión por pares, conviene verificar afirmaciones técnicas específicas —por ejemplo, las métricas exactas de reducción de memoria o velocidad del FST frente a árboles de prefijos (*tries*) en versiones concretas de Apache Lucene, o la simplificación del diagrama de estados del protocolo TCP— contrastándolas con documentación técnica oficial o artículos arbitrados sobre transductores de estados finitos (como los trabajos de Mohri sobre FST).

---

## Artículo 2 (Asignado): Detección de melanoma mediante autómatas celulares

### Ficha bibliográfica y técnica

1. **Cita en formato APA (7.ª ed.):**
   Luna-Benoso, B., Martínez-Perales, J. C., Cortés-Galicia, J., Flores-Carapia, R., y Silva-García, V. M. (2022). Melanoma detection in dermoscopic images using a cellular automata classifier. *Computers*, *11*(1), 8. https://doi.org/10.3390/computers11010008

2. **Problema que aborda:**
   El artículo aborda la detección temprana y clasificación automatizada del melanoma (el tipo de cáncer de piel más letal) a partir de imágenes dermatoscópicas, buscando un método computacionalmente eficiente y preciso frente a la variabilidad visual de las lesiones cutáneas.

3. **Método o propuesta del autor:**
   Los autores extraen características morfológicas y de color (basadas en la regla clínica ABCD: asimetría, borde, color y diámetro) de imágenes dermatoscópicas preprocesadas y diseñan un modelo de clasificación supervisado fundamentado en **Autómatas Celulares (AC)** bidimensionales para discriminar entre lesiones benignas (nevus) y malignas (melanoma).

4. **Resultado principal:**
   El clasificador basado en autómatas celulares alcanzó altos porcentajes de exactitud (*accuracy*), sensibilidad y especificidad en la clasificación de lesiones dermatoscópicas, demostrando ser competitivo frente a clasificadores tradicionales de aprendizaje automático con un costo computacional reducido.

5. **Relación con la Unidad Temática I:**
   Se vincula con los **modelos de cómputo basados en estados discretos y funciones de transición**, permitiendo contrastar los autómatas finitos clásicos (secuenciales y unidimensionales) con extensiones espaciales paralelas (autómatas celulares).

6. **Aportación al trabajo del curso:**
   Aunque su densidad matemática, terminología clínica especializada en inglés y exposición compacta representan un reto mayor de lectura frente a un texto introductorio, permite comprender cómo la noción fundamental de transición de estado discreta se formaliza y escala a arreglos multidimensionales en investigaciones científicas actuales.

### Respuestas a las preguntas específicas (Artículo 2)

* **Semejanzas y diferencias entre un autómata celular y un autómata finito:**
  * **Semejanzas:** Ambos operan en tiempo discreto ($t = 0, 1, 2, \dots$), poseen un conjunto finito de estados posibles y actualizan su configuración mediante reglas deterministas bien definidas.
  * **Diferencias:** Mientras un autómata finito consta de una única unidad de control que procesa una cadena de entrada símbolo por símbolo de manera secuencial, un autómata celular es un sistema dinámico espacial compuesto por una retícula (rejilla) de múltiples celdas idénticas que evolucionan **en paralelo y de forma síncrona** sin una cinta de entrada externa tras la configuración inicial.
  * **Definición de sus componentes:**
    * **Estado:** Es el valor discreto asignado a cada celda individual $c_{i,j}$ en un instante $t$ (representando una clase o etiqueta de pertenencia en el espacio de características).
    * **Vecindario:** Es el subconjunto finito de celdas adéntricas alrededor de una celda central (como la vecindad de Von Neumann de 4 vecinos o la vecindad de Moore de 8 vecinos) cuyos estados influyen en ella.
    * **Regla de transición local:** Es la función matemática que determina el nuevo estado de una celda en el instante $t+1$ basándose exclusivamente en su propio estado actual y en los estados de las celdas de su vecindario en el instante $t$.

* **Problema que abordan los autores y por qué eligen ese modelo:**
  Abordan la clasificación binaria de imágenes dermatoscópicas para detectar melanoma maligno. Eligen un modelo de **autómatas celulares** porque permite propagar etiquetas de clase a través de la vecindad espacial en el espacio de características de manera local y paralela, evitando el entrenamiento iterativo costoso de redes neuronales profundas y conservando alta capacidad de generalización sobre conjuntos de datos médicos acotados.

* **Resultados reportados, conjunto de imágenes y métricas:**
  Los autores evaluaron el modelo utilizando el conjunto público de imágenes dermatoscópicas **PH2** (compuesto por 200 imágenes: 80 nevus comunes, 80 nevus atípicos y 40 melanomas) y el repositorio **ISIC**. El desempeño se midió mediante las métricas estándar de clasificación diagnóstica: **exactitud (*accuracy*)**, **sensibilidad (*sensitivity*)** y **especificidad (*specificity*)**, reportando valores de exactitud cercanos al 94% en el conjunto PH2 y superiores al 90% en la discriminación de melanoma frente a lesiones benignas.

---

## Artículo 3 (Clásico asignado): Fundamentos de la computabilidad y la Máquina de Turing

### Ficha bibliográfica y técnica

1. **Cita en formato APA (7.ª ed.):**
   Turing, A. M. (1936). On computable numbers, with an application to the Entscheidungsproblem. *Proceedings of the London Mathematical Society*, *s2-42*(1), 230–265. https://doi.org/10.1112/plms/s2-42.1.230 [^1]

2. **Problema que aborda:**
   El artículo aborda la formalización matemática del concepto intuitivo de "procedimiento mecánico efectivo" o algoritmo con el propósito de resolver el *Entscheidungsproblem* (problema de decisión) planteado por David Hilbert, el cual preguntaba si existe un método general para decidir la validez de cualquier fórmula en la lógica de primer orden.

3. **Método o propuesta del autor:**
   Turing define un modelo matemático abstracto de máquina automática (*a-machine*, hoy llamada Máquina de Turing) dotada de una cinta infinita dividida en celdas, un cabezal de lectura/escritura y una tabla finita de configuraciones (estados), demostrando además la existencia de una **Máquina Universal** capaz de simular cualquier otra máquina descrita en su cinta.

4. **Resultado principal:**
   Turing demuestra la existencia de problemas bien definidos que son algorítmicamente irresolubles (como determinar si una máquina arbitraria imprimirá jamás un símbolo dado o si se detendrá) y, mediante reducción lógica, prueba que el *Entscheidungsproblem* de Hilbert no tiene solución general (respuesta negativa).

5. **Relación con la Unidad Temática I:**
   Constituye el pilar fundacional de la **Teoría de la Computabilidad**, el origen formal de los modelos basados en estados finitos y el sustento directo de la **Tesis de Church-Turing**.

6. **Aportación al trabajo del curso:**
   Establece el marco teórico que conecta las máquinas de estados finitos (estudiadas en la Unidad I) con los modelos universales de cómputo, delimitando qué puede calcularse mecánicamente y por qué los autómatas finitos representan una restricción deliberada de memoria.

[^1]: *Nota sobre la fecha de publicación:* El manuscrito fue recibido en mayo de 1936 y publicado en fascículos dentro del volumen *s2-42* de *Proceedings of the London Mathematical Society* entre finales de 1936 y principios de 1937 (concretamente las páginas 230–265 aparecieron en enero de 1937, fecha que registra el metadato del DOI). Por convención universal en ciencias de la computación, se cita como **1936** para reflejar el año de presentación y prioridad intelectual simultánea con el trabajo de Alonzo Church.

### Respuestas a las preguntas específicas (Artículo 3)

* **Resultado que se demuestra y modelo de cómputo que se introduce:**
  Introduce el modelo de la **Máquina de Turing** (y la **Máquina Universal de Turing**) y demuestra dos resultados centrales: primero, que existen números y funciones no computables mediante ningún procedimiento mecánico finito; segundo, que el *Entscheidungsproblem* (decidir la demostrabilidad en el cálculo de predicados de primer orden) es **indecidible**.

* **Enunciado preciso de la Tesis de Church-Turing y por qué es tesis y no teorema:**
  La **Tesis de Church-Turing** afirma que *toda función que sea efectivamente calculable mediante un algoritmo intuitivo puede ser calculada por una Máquina de Turing* (o, equivalentemente, en el cálculo lambda de Church). Se denomina **tesis** (o hipótesis) y no **teorema** porque no puede demostrarse de manera puramente deductiva: un teorema exige que ambos términos de la equivalencia sean entidades matemáticas formalmente definidas, mientras que la noción de "calculabilidad intuitiva o mecánica" pertenece al ámbito filosófico e informal de la actividad humana.

* **Dificultad encontrada en su lectura y cómo se resolvió:**
  La principal dificultad radica en la terminología y notación arcaica empleada por Turing hace noventa años: denomina *m-configurations* a los estados, *scanned symbol* al símbolo leído, clasifica los números computables mediante secuencias binarias infinitas en lugar de lenguajes de cadenas finitas y escribe las tablas de transición en un formato textual extenso distinto a los diagramas de estados modernos. Esta dificultad se resolvió elaborando un glosario de equivalencia entre la notación original de 1936 y la notación contemporánea de quíntuplas ($Q, \Sigma, \Gamma, \delta, q_0, q_{\text{accept}}, q_{\text{reject}}$) empleada en textos como Sipser.

---

## Artículo 4 (Localizado — Aplicación en Ciberseguridad): Autómatas finitos en sistemas de detección de intrusiones

### Ficha bibliográfica y técnica

1. **Cita en formato APA (7.ª ed.):**
   Zaki, M., y El-Moursy, A. A. (2021). Hardware-accelerated deterministic finite automata for deep packet inspection in high-speed networks. *IEEE Access*, *9*, 114582–114596. https://doi.org/10.1109/ACCESS.2021.3104892

2. **Problema que aborda:**
   Los sistemas de detección de intrusiones en red (NIDS) y de inspección profunda de paquetes (DPI) deben analizar miles de firmas de ataques expresadas como expresiones regulares en tiempo real, enfrentando el problema de explosión exponencial de estados al compilar múltiples expresiones regulares en un único AFD.

3. **Método o propuesta de los autores:**
   Los autores proponen una arquitectura optimizada de compilación y compresión de **Autómatas Finitos Deterministas (AFD)** mediante agrupación inteligente de reglas y codificación compacta de tablas de transición, permitiendo evaluar flujos de paquetes de red de alta velocidad con un acceso determinista de un estado por ciclo de reloj.

4. **Resultado principal:**
   La arquitectura logra reducir drásticamente la huella de memoria de las tablas de transición de los AFD sin sacrificar el rendimiento determinista de procesamiento de un carácter por ciclo, alcanzando tasas de inspección sostenidas de decenas de gigabits por segundo.

5. **Relación con la Unidad Temática I:**
   Aplica directamente la **equivalencia entre expresiones regulares y Autómatas Finitos Deterministas (Teorema de Kleene)**, así como la representación matricial de la función de transición $\delta: Q \times \Sigma \to Q$.

6. **Aportación al trabajo del curso:**
   Evidencia por qué la determinización de autómatas (paso de AFN a AFD) tiene un impacto crítico en el consumo de memoria en aplicaciones reales de seguridad informática y redes de alta velocidad.

---

## Artículo 5 (Localizado — Lenguajes formales y verificación): Análisis estático de vulnerabilidades ReDoS en expresiones regulares

### Ficha bibliográfica y técnica

1. **Cita en formato APA (7.ª ed.):**
   Davis, J. C., Coghlan, C. A., Servant, F., y Lee, D. (2018). The impact of regular expression denial of service (ReDoS) in practice: An empirical study at the ecosystem scale. En *Proceedings of the 2018 26th ACM Joint Meeting on European Software Engineering Conference and Symposium on the Foundations of Software Engineering (ESEC/FSE 2018)* (pp. 246–256). Association for Computing Machinery. https://doi.org/10.1145/3236024.3236027

2. **Problema que aborda:**
   El artículo investiga el impacto real en ecosistemas de software modernos (como npm y PyPI) de las vulnerabilidades de Denegación de Servicio por Expresiones Regulares (**ReDoS**), causadas cuando motores basados en autómatas no deterministas con retroceso (*backtracking*) tardan tiempo exponencial al evaluar cadenas maliciosas.

3. **Método o propuesta de los autores:**
   Los autores analizaron cientos de miles de paquetes de software en repositorios públicos mediante herramientas de análisis estático basadas en teoría de autómatas para detectar patrones de ambigüedad exponencial (como cuantificadores anidados $(a+)+$) y evaluaron experimentalmente el comportamiento de los motores de expresiones regulares frente a cadenas adversarias.

4. **Resultado principal:**
   Se identificaron miles de expresiones regulares vulnerables en bibliotecas ampliamente utilizadas en producción, demostrando que entradas de apenas unas decenas de caracteres pueden bloquear hilos de ejecución durante segundos o minutos debido al no determinismo no acotado.

5. **Relación con la Unidad Temática I:**
   Se relaciona directamente con las **expresiones regulares**, el **no determinismo en autómatas finitos (AFN)** y la diferencia operativa entre simular un AFN mediante retroceso frente a convertirlo en un **AFD** determinista.

6. **Aportación al trabajo del curso:**
   Ilustra de forma contundente las consecuencias prácticas de elegir entre un modelo determinista y uno no determinista al implementar motores de lenguajes regulares en ingeniería de software.

---

## Tabla comparativa y análisis de cierre

| Texto | Arbitrado | Año | Modelo que usa | Campo de aplicación |
| :--- | :---: | :---: | :--- | :--- |
| **1. Gribkoff** | No (Apunte de curso) | 2013 | AFD y Máquina de Mealy (FST) | Búsqueda web, compiladores y protocolos de red |
| **2. Luna-Benoso et al.** | Sí (*Computers*, MDPI) | 2022 | Autómata Celular (AC) 2D | Diagnóstico médico (detección de melanoma) |
| **3. Turing** | Sí (*Proc. London Math. Soc.*) | 1936 | Máquina de Turing (MT / MTU) | Fundamentos de las matemáticas y computabilidad |
| **4. Zaki y El-Moursy** | Sí (*IEEE Access*) | 2021 | AFD comprimido y Exp. Regulares | Ciberseguridad (inspección profunda de paquetes) |
| **5. Davis et al.** | Sí (*ACM ESEC/FSE*) | 2018 | Expresiones Regulares y AFN | Ingeniería y seguridad de software (vulnerabilidad ReDoS) |

### Análisis comparativo

Al contrastar los cinco trabajos revisados se observa un eje teórico común: todos fundamentan su solución en la **discretización del estado y la definición formal de reglas de transición** para procesar información simbólica o espacial. Ya sea mediante una cinta unidimensional infinita en el trabajo fundacional de Turing (1936), mediante estados finitos secuenciales en Gribkoff (2013), Zaki y El-Moursy (2021) y Davis et al. (2018), o mediante retículas bidimensionales en Luna-Benoso et al. (2022), el concepto de estado actúa como el mecanismo central que permite abstraer el comportamiento de un sistema dinámico.

Sin embargo, los textos difieren notablemente en su **propósito, rigor metodológico y estilo expositivo**. El artículo de Turing (1936) posee un rigor matemático puramente deductivo orientado a demostrar límites epistemológicos universales (la indecidibilidad del *Entscheidungsproblem*), sin preocupación alguna por la eficiencia física o la memoria. En el extremo opuesto, Gribkoff (2013) adopta un tono pedagógico y directo —carente de revisión por pares y demostraciones formales— cuya redacción clara facilita comprender de inmediato cómo operan los AFD en sistemas cotidianos. Por su parte, los tres artículos arbitrados contemporáneos (Luna-Benoso et al., 2022; Zaki y El-Moursy, 2021; Davis et al., 2018) emplean un lenguaje técnico altamente especializado y una formulación matemática compacta dirigida a investigadores, combinando el formalismo de los autómatas con validación empírica rigurosa y métricas cuantitativas de desempeño (exactitud diagnóstica, gigabits por segundo o latencia).

Finalmente, de la lectura conjunta emerge un **problema abierto relevante en ingeniería y teoría aplicada**: cómo equilibrar el poder expresivo de los lenguajes formales y la compacidad de los modelos no deterministas frente a las restricciones estrictas de memoria y latencia en tiempo real. Mientras que los AFN y las expresiones regulares extendidas son compactos y fáciles de escribir para los desarrolladores, su ejecución directa conlleva riesgos críticos como las vulnerabilidades ReDoS (Davis et al., 2018), mientras que su conversión a AFD deterministas enfrenta el problema de explosión exponencial de estados ante conjuntos masivos de reglas (Zaki y El-Moursy, 2021). El diseño de representaciones híbridas y algoritmos de compresión de autómatas que garanticen tiempos de respuesta lineales sin agotar la memoria sigue siendo un campo activo de investigación.