# Ejercicio 2. Investigación: ¿Qué es la Teoría de la Computación?

## 1. Definición de la Teoría de la Computación y preguntas fundamentales

La **Teoría de la Computación** es la rama fundamental de las ciencias de la computación y las matemáticas discretas encargada de estudiar la naturaleza formal del cómputo, los modelos abstractos que representan máquinas capaces de procesar información y las capacidades y limitaciones intrínsecas de los algoritmos para resolver problemas matemáticos y lógicos (Sipser, 2013). A diferencia de la ingeniería de software o la arquitectura de computadoras —que se enfocan en el diseño práctico de sistemas físicos o aplicaciones—, esta disciplina busca establecer leyes matemáticas universales que gobiernan cualquier proceso de cálculo, independientemente de la tecnología física empleada para ejecutarlo.

Al contrastar la perspectiva de dos autores de referencia en el área se observan enfoques complementarios:

* **Michael Sipser (2013)** define la Teoría de la Computación a partir de la interrogante central: *"¿Cuáles son las capacidades y limitaciones fundamentales de las computadoras?"* (p. 1). Su enfoque parte de la abstracción matemática de los modelos de cómputo (autómatas, gramáticas y máquinas de Turing) para clasificar los problemas según su solubilidad algorítmica y el costo computacional necesario para resolverlos.
* **John E. Hopcroft, Rajeev Motwani y Jeffrey D. Ullman (2007)** conciben la disciplina como el estudio de los modelos matemáticos abstractos de máquinas de cómputo (autómatas) y de los lenguajes formales que estas reconocen o generan, estableciendo cómo dichas estructuras proporcionan la base formal para el diseño de compiladores, protocolos de verificación, procesamiento de texto y análisis de sistemas complejos (pp. 1–2).

**Comparación:** Mientras que Hopcroft et al. (2007) enfatizan la dualidad estructural entre *máquinas abstractas* y *lenguajes formales* como herramienta de modelado y especificación de sistemas, Sipser (2013) pone el acento en la *clasificación epistemológica y cuantitativa de los problemas* (qué puede calcularse y con cuántos recursos). Ambos enfoques convergen en la necesidad de abstraer el hardware real mediante formalismos matemáticos rigurosos.

A partir de estas definiciones, la Teoría de la Computación se plantea cuatro preguntas fundamentales:
1. ¿Qué significa formalmente que una función sea *calculable* mediante un procedimiento mecánico o algoritmo?
2. ¿Existen problemas matemáticos bien definidos que ninguna computadora, sin importar su velocidad o memoria, pueda resolver jamás?
3. Entre los problemas que sí tienen solución algorítmica, ¿cuáles pueden resolverse de manera *eficiente* (en tiempo y memoria razonables) y cuáles resultan intratables en la práctica?
4. ¿Cómo se relacionan el poder expresivo de un lenguaje formal y la complejidad de la memoria necesaria en la máquina que lo reconoce?

---

## 2. Orígenes históricos: el programa de Hilbert, el *Entscheidungsproblem* y las paradojas lógicas

La Teoría de la Computación no nació con la invención de las computadoras electrónicas en la década de 1940, sino en el seno de la **crisis de los fundamentos de las matemáticas** durante el primer tercio del siglo XX (Davis, 2000).

### Las paradojas de la lógica matemática
A finales del siglo XIX, el matemático Georg Cantor desarrolló la teoría de conjuntos y Gottlob Frege intentó fundamentar toda la aritmética sobre la lógica pura. Sin embargo, en 1901, **Bertrand Russell** descubrió una contradicción devastadora en la teoría ingenua de conjuntos, conocida como la **Paradoja de Russell**: si se define el conjunto $R = \{x \mid x \notin x\}$ (el conjunto de todos los conjuntos que no se contienen a sí mismos), preguntar si $R \in R$ conduce a una contradicción lógica inevitable ($R \in R \iff R \notin R$). Esta y otras antinomias (como la paradoja de Burali-Forti) demostraron que el razonamiento matemático intuitivo podía albergar inconsistencias internas graves (Lewis y Papadimitriou, 1998).

### El Programa de Hilbert y el *Entscheidungsproblem*
Para rescatar a las matemáticas de cualquier posible contradicción, en la década de 1920 el matemático alemán **David Hilbert** propuso un ambicioso proyecto conocido como el **Programa de Hilbert** (Davis, 2000). Su objetivo era axiomatizar todas las matemáticas en un sistema formal finito y demostrar mediante métodos puramente finitistas tres propiedades esenciales:
1. **Consistencia:** Que el sistema formal nunca pudiera derivar una contradicción (es decir, no fuera posible demostrar tanto una proposición $P$ como su negación $\neg P$).
2. **Completitud:** Que toda proposición matemática verdadera formulada en el lenguaje del sistema pudiera ser demostrada a partir de sus axiomas.
3. **Decidibilidad (*Entscheidungsproblem*):** Formulado explícitamente por Hilbert y Wilhelm Ackermann en 1928, el *problema de decisión* preguntaba si existía un procedimiento mecánico, finito y efectivo (lo que hoy llamamos un **algoritmo**) capaz de recibir cualquier fórmula de la lógica de primer orden y determinar, en un número finito de pasos, si dicha fórmula es universalmente válida o no (Sipser, 2013).

### El derrumbe del programa y el nacimiento de la computabilidad
En 1931, el lógico austriaco **Kurt Gödel** publicó sus célebres **Teoremas de Incompletitud**, demostrando que cualquier sistema formal suficientemente expresivo como para contener la aritmética básica es necesariamente incompleto (existen verdades matemáticas indemostrables dentro del sistema) y no puede demostrar su propia consistencia (Davis, 2000).

Cinco años después, en 1936, **Alonzo Church** y **Alan M. Turing** respondieron de manera independiente y negativa al *Entscheidungsproblem*. Para demostrar que *no existe* ningún algoritmo capaz de decidir la validez lógica general, ambos tuvieron primero que definir con total precisión matemática qué significa un "procedimiento mecánico efectivo". Al hacerlo, Turing creó su modelo abstracto de máquina automática (la **Máquina de Turing**), inaugurando formalmente las ciencias de la computación teórica (Sipser, 2013).

---

## 3. Las tres ramas principales de la Teoría de la Computación

La Teoría de la Computación moderna se estructura en tres grandes áreas interconectadas, ordenadas de menor a mayor restricción sobre los recursos de cómputo (Sipser, 2013; Hopcroft et al., 2007):

1. **Teoría de Autómatas y Lenguajes Formales:**
   * **Objeto de estudio:** Analiza los modelos matemáticos de máquinas con recursos restringidos (como autómatas finitos sin memoria auxiliar o autómatas con pila) y las estructuras sintácticas (gramáticas y expresiones regulares) que describen conjuntos de cadenas.
   * **Pregunta central que responde:** *¿Qué patrones estructurales o lenguajes pueden ser reconocidos o generados por una máquina con determinadas restricciones de memoria y control?*

2. **Teoría de la Computabilidad (o Recursión):**
   * **Objeto de estudio:** Estudia los límites absolutos de los algoritmos utilizando modelos de cómputo universales (como la Máquina de Turing) sin imponer restricciones de tiempo ni de cantidad de memoria, siempre que sean finitos. Clasifica los problemas en **decidibles** (resolubles algorítmicamente) e **indecidibles** (como el Problema de la Detención o *Halting Problem*).
   * **Pregunta central que responde:** *¿Qué problemas pueden ser resueltos mediante un algoritmo y qué problemas son intrínsecamente irresolubles por cualquier computadora?*

3. **Teoría de la Complejidad Computacional:**
   * **Objeto de estudio:** Se centra en los problemas que sí son decidibles, clasificándolos en clases de complejidad (como $\text{P}$, $\text{NP}$, $\text{NP-Completo}$ o $\text{PSPACE}$) según la cantidad mínima de tiempo (pasos de ejecución) y espacio (celdas de memoria) que requiere un algoritmo en función del tamaño $n$ de la entrada.
   * **Pregunta central que responde:** *¿Qué hace que ciertos problemas resolubles sean computacionalmente fáciles (tratables en tiempo polinomial) y otros resulten intratables en la práctica?*

---

## 4. La Tesis de Church-Turing

### Qué afirma
La **Tesis de Church-Turing** establece que la noción intuitiva y humana de *función efectivamente calculable mediante un algoritmo* coincide exactamente con la clase de funciones que pueden ser calculadas por una **Máquina de Turing** (Sipser, 2013; Lewis y Papadimitriou, 1998). En términos prácticos, afirma que cualquier procedimiento mecánico paso a paso que pueda ser ejecutado por un ser humano con lápiz y papel (siguiendo reglas deterministas y sin límite de tiempo ni papel) o por cualquier computadora digital existente o futura puede ser simulado por una Máquina de Turing.

### Modelos matemáticos que se demostraron equivalentes
Durante la década de 1930 y años posteriores, diversos investigadores propusieron formalismos independientes para capturar la idea de cálculo mecánico. Matemáticamente se demostró que todos ellos tienen exactamente el mismo poder computacional (son *Turing-equivalentes*):
* **El Cálculo Lambda ($\lambda$-cálculo):** Desarrollado por Alonzo Church (1936), basado en la definición y aplicación recursiva de funciones anónimas.
* **La Máquina de Turing:** Propuesta por Alan Turing (1936), basada en una cinta infinita dividida en celdas, un cabezal de lectura/escritura y un control finito de estados.
* **Las Funciones $\mu$-recursivas (recursivas generales):** Formalizadas por Kurt Gödel y Stephen Kleene, construidas a partir de funciones iniciales mediante composición, recursión primitiva y el operador de minimización ($\mu$).
* **Los Sistemas de Producción de Post y Algoritmos de Markov:** Basados en reglas de reescritura de cadenas de símbolos (Lewis y Papadimitriou, 1998).

### ¿Por qué se denomina *tesis* y no *teorema*?
Se denomina **tesis** (o hipótesis) y no **teorema** porque no es susceptible de una demostración matemática formal (Sipser, 2013). Un teorema requiere que ambos lados de la equivalencia estén definidos como objetos matemáticos rigurosos; sin embargo, la Tesis de Church-Turing conecta un **concepto informal e intuitivo** ("lo que un humano o máquina entiende por algoritmo efectivo") con un **concepto matemático formal** ("lo computable por una Máquina de Turing"). Aunque no puede probarse deductivamente, cuenta con una sólida evidencia empírica y matemática: cada modelo de cómputo razonable propuesto en casi un siglo ha resultado ser equivalente o más débil que la Máquina de Turing.

---

## 5. Alfabeto, cadena y lenguaje: definiciones formales y operaciones

### Definiciones formales
* **Alfabeto ($\Sigma$):** Es un conjunto finito y no vacío de elementos indivisibles denominados **símbolos** o caracteres (Hopcroft et al., 2007). Ejemplos: $\Sigma_1 = \{0, 1\}$ (alfabeto binario), $\Sigma_2 = \{a, b, c\}$.
* **Cadena o palabra ($w$):** Es una secuencia finita de símbolos elegidos de un alfabeto $\Sigma$, escritos uno tras otro sin separadores (Sipser, 2013). La **longitud** de una cadena $w$, denotada $|w|$, es el número de posiciones de símbolos que contiene. Existe una única cadena de longitud cero denominada **cadena vacía**, denotada por $\lambda$ (o $\varepsilon$), tal que $|\lambda| = 0$.
* **Lenguaje ($L$):** Dado un alfabeto $\Sigma$, un lenguaje formal $L$ es cualquier conjunto (finito o infinito) de cadenas formadas sobre $\Sigma$; es decir, $L \subseteq \Sigma^*$ (Kelley, 1995).

### Operaciones sobre cadenas
Sean $x, y \in \Sigma^*$ dos cadenas cualesquiera:
1. **Concatenación ($xy$ o $x \cdot y$):** Consiste en añadir la cadena $y$ inmediatamente a continuación de la cadena $x$. Si $x = a_1a_2\dots a_m$ y $y = b_1b_2\dots b_n$, entonces $xy = a_1a_2\dots a_mb_1b_2\dots b_n$, con longitud $|xy| = |x| + |y|$. La cadena vacía actúa como elemento neutro: $x\lambda = \lambda x = x$ (Hopcroft et al., 2007).
2. **Potencia de una cadena ($w^n$):** Para todo entero $n \ge 0$, se define recursivamente como $w^0 = \lambda$ y $w^n = w^{n-1}w$ para $n \ge 1$. Representa la concatenación de $w$ consigo misma $n$ veces.
3. **Reflexión o inversa ($w^R$):** Es la cadena obtenida al escribir los símbolos de $w$ en orden inverso. Formalmente: $\lambda^R = \lambda$, y si $w = ua$ (con $a \in \Sigma$), entonces $w^R = au^R$ (Kelley, 1995).

### Operaciones sobre lenguajes
Sean $L_1, L_2 \subseteq \Sigma^*$ dos lenguajes sobre el mismo alfabeto:
1. **Unión ($L_1 \cup L_2$):** Conjunto de cadenas que pertenecen a $L_1$, a $L_2$, o a ambos:
   $$L_1 \cup L_2 = \{w \mid w \in L_1 \lor w \in L_2\}$$
2. **Intersección ($L_1 \cap L_2$):** Conjunto de cadenas que pertenecen simultáneamente a ambos lenguajes:
   $$L_1 \cap L_2 = \{w \mid w \in L_1 \land w \in L_2\}$$
3. **Diferencia ($L_1 \setminus L_2$ o $L_1 - L_2$):** Conjunto de cadenas que están en $L_1$ pero no en $L_2$:
   $$L_1 \setminus L_2 = \{w \mid w \in L_1 \land w \notin L_2\}$$
4. **Concatenación de lenguajes ($L_1 L_2$):** Conjunto de todas las cadenas formadas al concatenar una cadena de $L_1$ seguida de una cadena de $L_2$:
   $$L_1 L_2 = \{xy \mid x \in L_1 \land y \in L_2\}$$
5. **Potencia de un lenguaje ($L^n$):** Se define recursivamente como $L^0 = \{\lambda\}$ y $L^n = L^{n-1}L$ para $n \ge 1$.
6. **Cerradura de Kleene ($L^*$ o $\Sigma^*$):** Es la unión infinita de todas las potencias del lenguaje (o alfabeto) incluyendo la potencia cero:
   $$L^* = \bigcup_{i=0}^{\infty} L^i = L^0 \cup L^1 \cup L^2 \cup \dots$$
7. **Cerradura positiva ($L^+$ o $\Sigma^+$):** Es la unión infinita de todas las potencias estrictamente positivas ($i \ge 1$):
   $$L^+ = \bigcup_{i=1}^{\infty} L^i = L^1 \cup L^2 \cup L^3 \cup \dots = L^* L$$

### ¿Por qué $\Sigma^0 = \{\lambda\}$ y qué distingue a $\Sigma^*$ de $\Sigma^+$?
* **Justificación de $\Sigma^0 = \{\lambda\}$:** Por definición, $\Sigma^k$ representa el conjunto de todas las cadenas de longitud exactamente $k$ formadas con símbolos de $\Sigma$ (Hopcroft et al., 2007). Cuando $k = 0$, se busca el conjunto de cadenas sobre $\Sigma$ cuya longitud sea $0$. Dado que existe una única secuencia con cero símbolos —la cadena vacía $\lambda$—, dicho conjunto no es el conjunto vacío ($\emptyset$), sino el conjunto unitario que contiene a $\lambda$, es decir, $\Sigma^0 = \{\lambda\}$. Además, esta definición garantiza la identidad algebraica fundamental $\Sigma^m \Sigma^n = \Sigma^{m+n}$ cuando $m = 0$, pues $\{\lambda\}\Sigma^n = \Sigma^n$.
* **Distinción entre $\Sigma^*$ y $\Sigma^+$:** La cerradura de Kleene $\Sigma^*$ representa el conjunto universal de **todas** las cadenas posibles sobre $\Sigma$, incluyendo la cadena vacía ($\lambda \in \Sigma^*$). En cambio, la cerradura positiva $\Sigma^+$ representa el conjunto de todas las cadenas **no vacías** de longitud $\ge 1$. La relación exacta entre ambas es:
  $$\Sigma^* = \Sigma^+ \cup \{\lambda\} \quad \text{y} \quad \Sigma^+ = \Sigma^* \setminus \{\lambda\}$$
  *(Nota: Para un lenguaje arbitrario $L$, si $\lambda \in L$, entonces $L^+ = L^*$; si $\lambda \notin L$, entonces $L^+ = L^* \setminus \{\lambda\}$).*

---

## 6. La Jerarquía de Chomsky

En 1956, el lingüista y científico cognitivo **Noam Chomsky** propuso una clasificación taxonómica de las gramáticas formales en cuatro niveles inclusivos (donde todo lenguaje de Tipo 3 es también de Tipo 2, todo Tipo 2 es Tipo 1, y todo Tipo 1 es Tipo 0), estableciendo una correspondencia directa entre el tipo de reglas de producción de una gramática y el modelo de autómata capaz de reconocer el lenguaje generado (Sipser, 2013; Hopcroft et al., 2007):

| Tipo | Nombre del lenguaje | Gramática que lo genera y forma de sus producciones ($\alpha \to \beta$) | Máquina abstracta que lo reconoce |
| :--- | :--- | :--- | :--- |
| **Tipo 0** | **Lenguajes Recursivamente Enumerables** (o irrestrictos) | **Gramática sin restricciones (irrestricta):** $\alpha \to \beta$, donde $\alpha \in (V \cup \Sigma)^+$, $\beta \in (V \cup \Sigma)^*$ y $\alpha$ contiene al menos una variable. | **Máquina de Turing (MT)** (determinista o no determinista). |
| **Tipo 1** | **Lenguajes Sensibles al Contexto** | **Gramática sensible al contexto:** $\alpha A \beta \to \alpha \gamma \beta$, donde $A \in V$, $\alpha, \beta \in (V \cup \Sigma)^*$, $\gamma \in (V \cup \Sigma)^+$ (se cumple $|\text{lado izq.}| \le |\text{lado der.}|$, salvo $S \to \lambda$ si $S$ no aparece en lados derechos). | **Autómata Linealmente Acotado (ALA)** (Máquina de Turing no determinista con cinta acotada linealmente al tamaño de la entrada). |
| **Tipo 2** | **Lenguajes Independientes del Contexto** (o libres de contexto) | **Gramática independiente del contexto (GIC):** $A \to \gamma$, donde $A \in V$ (una sola variable) y $\gamma \in (V \cup \Sigma)^*$. | **Autómata con Pila (AP / PDA)** no determinista. |
| **Tipo 3** | **Lenguajes Regulares** | **Gramática regular (lineal por la derecha o por la izquierda):** $A \to aB$ o $A \to a$ (lineal derecha), donde $A, B \in V$ y $a \in \Sigma$ (más $S \to \lambda$ si corresponde). | **Autómata Finito (AFD / AFN)** y Expresiones Regulares. |

*(Nota: $V$ denota el conjunto finito de símbolos no terminales o variables, $\Sigma$ el alfabeto de símbolos terminales y $S \in V$ el símbolo inicial).*

---

## 7. Autómatas finitos y expresiones regulares

### Definición formal del Autómata Finito Determinista (AFD)
Un **Autómata Finito Determinista (AFD)** se define formalmente como una quíntupla (Sipser, 2013):
$$M = (Q, \Sigma, \delta, q_0, F)$$
donde:
* $Q$ es un conjunto finito y no vacío de **estados**.
* $\Sigma$ es un conjunto finito de símbolos denominado **alfabeto de entrada**.
* $\delta: Q \times \Sigma \to Q$ es la **función de transición**, que asigna a cada par (estado actual, símbolo leído) un único estado siguiente.
* $q_0 \in Q$ es el **estado inicial**.
* $F \subseteq Q$ es el conjunto de **estados de aceptación** (o estados finales).

### Definición formal del Autómata Finito No Determinista (AFN)
Un **Autómata Finito No Determinista (AFN)** se define formalmente mediante una quíntupla análoga (Hopcroft et al., 2007):
$$N = (Q, \Sigma, \delta, q_0, F)$$
donde $Q$, $\Sigma$, $q_0$ y $F$ tienen exactamente el mismo significado que en el AFD, pero la función de transición se define como:
$$\delta: Q \times (\Sigma \cup \{\lambda\}) \to \mathcal{P}(Q)$$
donde $\mathcal{P}(Q)$ es el **conjunto potencia** de $Q$ (el conjunto de todos los subconjuntos de $Q$). Esto permite que, desde un mismo estado y ante un mismo símbolo (o incluso sin consumir entrada mediante transiciones $\lambda$), el autómata pueda bifurcarse hacia cero, uno o múltiples estados simultáneamente.

### Equivalencia entre AFD y AFN
Aunque el no determinismo otorga mayor flexibilidad y concisión en el diseño, **los AFD y los AFN son equivalentes en poder computacional**: todo lenguaje aceptado por un AFN es aceptado por algún AFD, y viceversa (Rabin y Scott, 1959; Sipser, 2013).
* **De AFD a AFN:** Es trivial, ya que todo AFD es un caso particular de AFN donde cada transición apunta a un conjunto unitario $\{\delta(q, a)\}$ y no existen transiciones $\lambda$.
* **De AFN a AFD (Construcción de subconjuntos):** Dado un AFN $N = (Q_N, \Sigma, \delta_N, q_0, F_N)$, es posible construir un AFD equivalente $D = (Q_D, \Sigma, \delta_D, q_{0D}, F_D)$ cuyos estados correspondan a subconjuntos de estados de $N$, es decir, $Q_D = \mathcal{P}(Q_N)$ (con a lo sumo $2^{|Q_N|}$ estados), donde un estado $S \in Q_D$ es de aceptación si $S \cap F_N \neq \emptyset$. Asimismo, mediante el **Teorema de Kleene**, los lenguajes reconocidos por autómatas finitos coinciden exactamente con los lenguajes denotados por **expresiones regulares** (Kleene, 1956).

### Tres problemas reales donde se aplican las expresiones regulares
1. **Análisis léxico (*Tokenización*) en compiladores e intérpretes:** Los analizadores léxicos (como *Lex* o *Flex*) utilizan expresiones regulares para especificar la estructura sintáctica de palabras reservadas, identificadores, literales numéricos y operadores de un lenguaje de programación, compilando dichas expresiones en AFD de alto rendimiento que segmentan el código fuente en *tokens* en tiempo lineal $O(n)$ (Aho et al., 2006).
2. **Validación y saneamiento de entradas en sistemas web y bases de datos:** Las aplicaciones modernas emplean expresiones regulares para verificar formatos estructurados (como direcciones de correo electrónico según RFC 5322, claves CURP/RFC, direcciones IPv4/IPv6 o fechas ISO-8601) antes de procesar transacciones, mitigando errores de integridad de datos y vectores básicos de inyección de código (Friedl, 2006).
3. **Detección de intrusiones (IDS) e inspección profunda de paquetes (DPI) en ciberseguridad:** Sistemas de seguridad de red como *Snort* o *Suricata* definen firmas de malware, patrones de tráfico anómalo y reglas de filtrado de amenazas mediante expresiones regulares compiladas en autómatas finitos deterministas para inspeccionar flujos de paquetes en tiempo real a velocidades de gigabits por segundo (Hopcroft et al., 2007).

---

## Referencias

* Aho, A. V., Lam, M. S., Sethi, R., y Ullman, J. D. (2006). *Compilers: Principles, techniques, and tools* (2.ª ed.). Addison-Wesley.
* Davis, M. (2000). *The universal computer: The road from Leibniz to Turing*. W. W. Norton & Company.
* Friedl, J. E. F. (2006). *Mastering regular expressions* (3.ª ed.). O'Reilly Media.
* Hopcroft, J. E., Motwani, R., y Ullman, J. D. (2007). *Introduction to automata theory, languages, and computation* (3.ª ed.). Pearson Education.
* Kelley, D. (1995). *Automata and formal languages: An introduction*. Prentice Hall.
* Lewis, H. R., y Papadimitriou, C. H. (1998). *Elements of the theory of computation* (2.ª ed.). Prentice Hall.
* Sipser, M. (2013). *Introduction to the theory of computation* (3.ª ed.). Cengage Learning.
Amazon Web Services. (s. f.). *¿Qué es un repositorio?* AWS. https://aws.amazon.com/es/what-is/repo/
* Atlassian. (s. f.). *Fusión de Git (git merge)*. Atlassian Git Tutorial. https://www.atlassian.com/es/git/tutorials/using-branches/git-merge
* Desarrolladores Web. (s. f.). *GitHub: Todo lo que debes saber sobre esta plataforma*. https://desarrolladoresweb.org/github/github-todo-lo-que-debes-saber-sobre-guia-completa-y-detallada/
* Git. (s. f.). *gitignore - Specifies intentionally untracked files to ignore*. Git Documentation. https://git-scm.com/docs/gitignore
* GitHub. (s. f.). *Acerca de las solicitudes de incorporación de cambios (pull requests)*. Documentación de GitHub. https://docs.github.com/es/pull-requests/get-started/about-pull-requests
* KeepCoding. (s. f.). *¿Qué es un commit en Git?* https://keepcoding.io/desarrollo-web/que-es-un-commit-en-git/
* KeepCoding. (s. f.). *¿Qué son las ramas en Git?* https://keepcoding.io/desarrollo-web/que-son-las-ramas-en-git/
* Kinsta. (s. f.). *Git vs. GitHub: ¿Cuál es la diferencia y cómo empezar?* https://kinsta.com/es/blog/git-vs-github/
* Microsoft. (s. f.). *¿Qué es el control de versiones?* Microsoft Learn. https://learn.microsoft.com/es-es/devops/develop/git/what-is-version-control