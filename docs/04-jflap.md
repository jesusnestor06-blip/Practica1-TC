# Ejercicio 4. Autómatas Finitos en JFLAP

Este reporte documenta la construcción, minimización, determinización y validación en **JFLAP** de los ejercicios marcados con asterisco `(*)` correspondientes a las listas de problemas de la unidad (ejercicios `97*` a `262*`). Todos los archivos editables se encuentran alojados en la carpeta `automatas/`.

---

## Bloque A: Diseño de Autómatas Finitos Deterministas (Ejercicios 97* – 122*)

### Ejercicio 97*
* **Enunciado:** Palabras sobre $\Sigma_1 = \{0, 1, 2\}$ cuya longitud es un múltiplo de $3$.
* **Justificación de estados:** Se emplean 3 estados que contabilizan la longitud leída módulo 3 ($q_0$: residuo $0$, inicial y aceptación; $q_1$: residuo $1$; $q_2$: residuo $2$).
* **Tabla de transiciones:**

| Estado | `0` | `1` | `2` |
| :--- | :---: | :---: | :---: |
| $\rightarrow *q_0$ | $q_1$ | $q_1$ | $q_1$ |
| $q_1$ | $q_2$ | $q_2$ | $q_2$ |
| $q_2$ | $q_0$ | $q_0$ | $q_0$ |

* **Pruebas de validación:**
  * **Aceptadas (5):** `λ`, `012`, `222`, `010210`, `111222000`
  * **Rechazadas (5):** `0`, `12`, `0120`, `11111`, `0120120`
* **Archivo JFLAP y evidencia:** `automatas/ejercicio_097.jff` | `evidencias/jflap/ejercicio_097.png`

---

### Ejercicio 99*
* **Enunciado:** Palabras sobre $\Sigma_1 = \{0, 1, 2\}$ que terminan con la subcadena `001001`.
* **Justificación de estados:** 7 estados ($q_0$ a $q_6$) donde $q_k$ indica que los últimos $k$ símbolos leídos coinciden con el prefijo de longitud $k$ de `001001`, siendo $*q_6$ el estado de aceptación.
* **Tabla de transiciones:**

| Estado | `0` | `1` | `2` |
| :--- | :---: | :---: | :---: |
| $\rightarrow q_0$ | $q_1$ | $q_0$ | $q_0$ |
| $q_1$ | $q_2$ | $q_0$ | $q_0$ |
| $q_2$ | $q_2$ | $q_3$ | $q_0$ |
| $q_3$ | $q_4$ | $q_0$ | $q_0$ |
| $q_4$ | $q_5$ | $q_0$ | $q_0$ |
| $q_5$ | $q_2$ | $*q_6$ | $q_0$ |
| $*q_6$ | $q_1$ | $q_0$ | $q_0$ |

* **Pruebas de validación:**
  * **Aceptadas (5):** `001001`, `1001001`, `22001001`, `0001001`, `001001001`
  * **Rechazadas (5):** `λ`, `00100`, `0010010`, `0010012`, `121212`
* **Archivo JFLAP:** `automatas/ejercicio_099.jff`

---

### Ejercicio 102*
* **Enunciado:** Palabras sobre $\Sigma_3 = \{a, b\}$ que contienen la subcadena `abbbab`.
* **Justificación de estados:** 7 estados ($q_0$ a $q_6$) que rastrean el prefijo coincidente de `abbbab`; al alcanzar $*q_6$, el autómata permanece en aceptación ante cualquier símbolo posterior.
* **Tabla de transiciones:**

| Estado | `a` | `b` |
| :--- | :---: | :---: |
| $\rightarrow q_0$ | $q_1$ | $q_0$ |
| $q_1$ | $q_1$ | $q_2$ |
| $q_2$ | $q_1$ | $q_3$ |
| $q_3$ | $q_1$ | $q_4$ |
| $q_4$ | $q_5$ | $q_0$ |
| $q_5$ | $q_1$ | $*q_6$ |
| $*q_6$ | $*q_6$ | $*q_6$ |

* **Pruebas de validación:**
  * **Aceptadas (5):** `abbbab`, `aabbbab`, `abbbaba`, `babbbabb`, `ababbbab`
  * **Rechazadas (5):** `λ`, `abbab`, `abbbba`, `bbbbbb`, `ababab`
* **Archivo JFLAP y evidencia:** `automatas/ejercicio_102.jff` | `evidencias/jflap/ejercicio_102.png`

---

### Ejercicio 103*
* **Enunciado:** Palabras sobre $\Sigma_3 = \{a, b\}$ que contienen la subcadena `aabbba`.
* **Justificación de estados:** 7 estados ($q_0$ a $q_6$) para detectar la subcadena `aabbba`, con $*q_6$ como estado absorbente de aceptación.
* **Tabla de transiciones:**

| Estado | `a` | `b` |
| :--- | :---: | :---: |
| $\rightarrow q_0$ | $q_1$ | $q_0$ |
| $q_1$ | $q_2$ | $q_0$ |
| $q_2$ | $q_2$ | $q_3$ |
| $q_3$ | $q_1$ | $q_4$ |
| $q_4$ | $q_1$ | $q_5$ |
| $q_5$ | $*q_6$ | $q_0$ |
| $*q_6$ | $*q_6$ | $*q_6$ |

* **Pruebas de validación:**
  * **Aceptadas (5):** `aabbba`, `aaabbba`, `aabbbaa`, `baabbbab`, `abaaabbbab`
  * **Rechazadas (5):** `λ`, `aabba`, `aabbbb`, `abbbba`, `aaaaaa`
* **Archivo JFLAP:** `automatas/ejercicio_103.jff`

---

### Ejercicio 106*
* **Enunciado:** Palabras sobre $\Sigma_1 = \{0, 1, 2\}$ que incluyen la subcadena `1101001`.
* **Justificación de estados:** 8 estados ($q_0$ a $q_7$) que monitorean el avance de los 7 símbolos de `1101001`, reiniciando a $q_0$ ante cualquier `2` antes de alcanzar $*q_7$.
* **Tabla de transiciones:**

| Estado | `0` | `1` | `2` |
| :--- | :---: | :---: | :---: |
| $\rightarrow q_0$ | $q_0$ | $q_1$ | $q_0$ |
| $q_1$ | $q_0$ | $q_2$ | $q_0$ |
| $q_2$ | $q_3$ | $q_2$ | $q_0$ |
| $q_3$ | $q_0$ | $q_4$ | $q_0$ |
| $q_4$ | $q_5$ | $q_2$ | $q_0$ |
| $q_5$ | $q_6$ | $q_2$ | $q_0$ |
| $q_6$ | $q_0$ | $*q_7$ | $q_0$ |
| $*q_7$ | $*q_7$ | $*q_7$ | $*q_7$ |

* **Pruebas de validación:**
  * **Aceptadas (5):** `1101001`, `01101001`, `11010012`, `111010010`, `211010011`
  * **Rechazadas (5):** `λ`, `110100`, `1101201`, `101001`, `2222222`
* **Archivo JFLAP:** `automatas/ejercicio_106.jff`

---

### Ejercicio 107*
* **Enunciado:** Palabras sobre $\Sigma_1 = \{0, 1, 2\}$ que incluyen al menos una vez `0101` y al menos una vez `021`.
* **Justificación de estados:** 13 estados ($q_0$ a $q_{12}$) divididos en dos rutas de detección (`0101` primero vía $q_2 \dots q_4$, o `021` primero vía $q_5 \dots q_6$) que convergen en el estado final $*q_{12}$.
* **Pruebas de validación:**
  * **Aceptadas (5):** `0101021`, `0210101`, `01012021`, `02101012`, `101010210`
  * **Rechazadas (5):** `λ`, `0101`, `021`, `01021`, `021010`
* **Archivo JFLAP:** `automatas/ejercicio_107.jff`

---

### Ejercicio 109*
* **Enunciado:** Palabras sobre $\Sigma_2 = \{a, b, c, 0, 1\}$ que incluyen al menos una vez `abbcb` y al menos una vez `cbaabb` (permitiendo traslape).
* **Justificación de estados:** 13 estados ($q_0$ a $q_{11}$ más $*q_F$) que registran ambas subcadenas en cualquier orden y aprovechan el sufijo/prefijo traslapado `abb` (como en `cbaabbcb`).
* **Pruebas de validación:**
  * **Aceptadas (5):** `cbaabbcb`, `abbcbcbaabb`, `cbaabbabbcb`, `0cbaabbcb1`, `aabbcb0cbaabb`
  * **Rechazadas (5):** `λ`, `abbcb`, `cbaabb`, `cbaabbc`, `0101abc`
* **Archivo JFLAP:** `automatas/ejercicio_109.jff`

---

### Ejercicio 111*
* **Enunciado:** Palabras sobre $\Sigma_1 = \{0, 1, 2\}$ que contienen exactamente tres veces la subcadena `01002`.
* **Justificación de estados:** 21 estados ($q_0$ a $q_{20}$) organizados en 4 bloques de conteo ($0, 1, 2$ y $3$ ocurrencias aceptadas en $\{q_{15} \dots q_{19}\}$) más el estado trampa $q_{20}$ para una cuarta ocurrencia.
* **Pruebas de validación:**
  * **Aceptadas (5):** `010020100201002`, `10100201002010020`, `01002101002201002`, `00100201002010021`, `20100201002010022`
  * **Rechazadas (5):** `λ`, `01002`, `0100201002`, `01002010020100201002`, `010010100201002`
* **Archivo JFLAP:** `automatas/ejercicio_111.jff`

---

### Ejercicio 112*
* **Enunciado:** Palabras sobre $\Sigma_1 = \{0, 1, 2\}$ que contienen exactamente dos veces la subcadena `010`, sin traslape.
* **Justificación de estados:** 10 estados ($q_0$ a $q_9$) donde al completar el primer `010` se transiciona a $q_3$ sin reutilizar el último `0`; los estados $\{q_6, q_7, q_8\}$ aceptan exactamente 2 ocurrencias disjuntas y $q_9$ rechaza una tercera.
* **Pruebas de validación:**
  * **Aceptadas (5):** `010010`, `01010`, `201020102`, `0101010` (contiene dos `010` disjuntos), `10100101`
  * **Rechazadas (5):** `λ`, `010`, `010010010`, `010101010`, `111222`
* **Archivo JFLAP:** `automatas/ejercicio_112.jff`

---

### Ejercicio 113*
* **Enunciado:** Palabras sobre $\Sigma_1 = \{0, 1, 2\}$ que contienen exactamente dos veces la subcadena `010`, permitiendo traslape.
* **Justificación de estados:** 9 estados ($q_0$ a $q_8$) que reutilizan el último `0` del primer `010` ($q_3$) como inicio del segundo, aceptando cadenas como `01010` en $\{q_5, q_6, q_7\}$ y rechazando en $q_8$ al detectar una tercera aparición.
* **Pruebas de validación:**
  * **Aceptadas (5):** `01010`, `010010`, `2010102`, `10102010`, `0010101`
  * **Rechazadas (5):** `λ`, `010`, `0101010`, `010010010`, `222000`
* **Archivo JFLAP:** `automatas/ejercicio_113.jff`

---

### Ejercicio 116* (Nota teórica — Lenguaje no regular)
* **Enunciado:** $L = \{w \in \Sigma_2^* : w = a^n b^m c^{n+1}, \; m, n \in \mathbb{N}\}$.
* **Justificación teórica:** Este lenguaje **no es regular** (por el Lema del Bombeo), ya que exige almacenar un conteo arbitrario $n$ de símbolos `a` para compararlo con los $n+1$ símbolos `c` al final. Un autómata finito carece de memoria ilimitada, por lo que no admite representación como AFD/AFN en JFLAP (requiere un Autómata con Pila).

---

### Ejercicio 118*
* **Enunciado:** $L = \{w \in \Sigma_3^* : w = a x a b y a, \; x, y \in \Sigma_3^*\}$.
* **Justificación de estados:** 6 estados ($q_0$ a $q_4$ más el estado error $q_E$) que exigen iniciar con `a` ($q_0 \to q_1$), detectar la subcadena `ab` ($q_1 \to q_2 \to q_3$) y finalizar con el símbolo `a` ($*q_4$).
* **Tabla de transiciones:**

| Estado | `a` | `b` |
| :--- | :---: | :---: |
| $\rightarrow q_0$ | $q_1$ | $q_E$ |
| $q_1$ | $q_1$ | $q_2$ |
| $q_2$ | $q_3$ | $q_1$ |
| $q_3$ | $*q_4$ | $q_3$ |
| $*q_4$ | $*q_4$ | $q_3$ |
| $q_E$ | $q_E$ | $q_E$ |

* **Pruebas de validación:**
  * **Aceptadas (5):** `aaba`, `aabba`, `abababa`, `aaabaaa`, `aabbaba`
  * **Rechazadas (5):** `λ`, `aba`, `bababa`, `aababb`, `aaaa`
* **Archivo JFLAP:** `automatas/ejercicio_118.jff`

---

### Ejercicio 120*
* **Enunciado:** Palabras sobre $\Sigma_1 = \{0, 1, 2\}$ tales que el primer carácter y el último son distintos.
* **Justificación de estados:** 10 estados ($q_0$ inicial más 3 ramas de 3 estados según el símbolo inicial `0`, `1` o `2`), aceptando en aquellos estados cuyo último símbolo leído difiere del inicial.
* **Pruebas de validación:**
  * **Aceptadas (5):** `01`, `02`, `10`, `210`, `0011221`
  * **Rechazadas (5):** `λ`, `0`, `11`, `202`, `10201`
* **Archivo JFLAP:** `automatas/ejercicio_120.jff`

---

### Ejercicio 121*
* **Enunciado:** Palabras sobre $\Sigma_1 = \{0, 1, 2\}$ de longitud $3n$ ($n \ge 0$) compuestas por bloques de 3 caracteres donde cada bloque contiene al menos un `0`.
* **Justificación de estados:** 7 estados ($*q_0$ inicial/aceptación, $q_1 \dots q_5$ para controlar las posiciones 1, 2 y 3 del bloque actual según si ya apareció un `0`, y $q_6$ como trampa de rechazo).
* **Pruebas de validación:**
  * **Aceptadas (5):** `λ`, `012`, `120`, `201011`, `000110202`
  * **Rechazadas (5):** `0`, `01`, `121`, `012122`, `0120`
* **Archivo JFLAP:** `automatas/ejercicio_121.jff`

---

### Ejercicio 122*
* **Enunciado:** Palabras sobre $\Sigma_1 = \{0, 1, 2\}$ en las que cualquier bloque de 3 símbolos consecutivos contiene al menos un `0`.
* **Justificación de estados:** 4 estados ($*q_0, *q_1, *q_2$ cuentan cuántos símbolos distintos de `0` se han leído consecutivamente; $q_3$ es estado trampa al alcanzar 3 símbolos seguidos en $\{1, 2\}$).
* **Tabla de transiciones:**

| Estado | `0` | `1` | `2` |
| :--- | :---: | :---: | :---: |
| $\rightarrow *q_0$ | $*q_0$ | $*q_1$ | $*q_1$ |
| $*q_1$ | $*q_0$ | $*q_2$ | $*q_2$ |
| $*q_2$ | $*q_0$ | $q_3$ | $q_3$ |
| $q_3$ | $q_3$ | $q_3$ | $q_3$ |

* **Pruebas de validación:**
  * **Aceptadas (5):** `λ`, `12`, `012012`, `10201`, `000110220`
  * **Rechazadas (5):** `111`, `212`, `0121`, `1220`, `001120`
* **Archivo JFLAP y evidencia:** `automatas/ejercicio_122.jff` | `evidencias/jflap/ejercicio_122.png`

---

## Bloque B: Simplificación y Minimización de AFD (Ejercicios 151* – 157*)

### Ejercicio 151*
* **Enunciado:** Hallar el diagrama de transiciones del autómata dado y simplificarlo.
* **Procedimiento:** Todos los estados $\{A \dots J\}$ son accesibles desde $A$. Mediante partición de equivalencia se fusionan $A \equiv D$ y $I \equiv J$, reduciendo el autómata de 10 a 8 estados.
* **Pruebas de validación:**
  * **Aceptadas (5):** `0`, `1`, `010`, `101`, `0010`
  * **Rechazadas (5):** `λ`, `00`, `11`, `01`, `10`
* **Archivo JFLAP y evidencia:** `automatas/ejercicio_151.jff` | `evidencias/jflap/ejercicio_151.png`

---

### Ejercicio 152*
* **Enunciado:** Hallar el diagrama de transiciones y simplificar el autómata sobre $\{0, 1, 2\}$.
* **Procedimiento:** Todos los estados son accesibles; los estados finales $D$ y $F$ son indistinguibles ($D \equiv F \Rightarrow DF$), reduciendo el AFD a 5 estados.
* **Pruebas de validación:**
  * **Aceptadas (5):** `1`, `01`, `02`, `20`, `100`
  * **Rechazadas (5):** `λ`, `0`, `2`, `00`, `11`
* **Archivo JFLAP:** `automatas/ejercicio_152.jff`

---

### Ejercicio 153*
* **Enunciado:** Hallar el diagrama y simplificar eliminando estados inaccesibles y equivalentes.
* **Procedimiento:** Todos los estados son accesibles; los estados finales $D$ y $G$ resultan equivalentes ($D \equiv G \Rightarrow DG$), reduciendo el autómata a 6 estados.
* **Pruebas de validación:**
  * **Aceptadas (5):** `00`, `10`, `11`, `010`, `000`
  * **Rechazadas (5):** `λ`, `0`, `1`, `01`, `111`
* **Archivo JFLAP:** `automatas/ejercicio_153.jff`

---

### Ejercicio 154*
* **Enunciado:** Simplificar el autómata eliminando estados inaccesibles.
* **Procedimiento:** Al recorrer el grafo de alcanzabilidad desde $A$, el estado $*J$ no recibe ninguna transición entrante desde estados alcanzables, por lo que se elimina, conservando los 10 estados accesibles $\{A, B, C, D, E, F, G, H, I, K\}$.
* **Pruebas de validación:**
  * **Aceptadas (5):** `01`, `0000`, `1100`, `01100`, `0100`
  * **Rechazadas (5):** `λ`, `0`, `1`, `00`, `11`
* **Archivo JFLAP:** `automatas/ejercicio_154.jff`

---

### Ejercicio 156*
* **Enunciado:** Hallar la tabla de transiciones del autómata y simplificarlo.
* **Procedimiento:** Los estados $B$ y $D$ comparten exactamente las mismas transiciones ($B \equiv D \Rightarrow BD$), simplificando el diagrama a 4 estados.
* **Pruebas de validación:**
  * **Aceptadas (5):** `01`, `001`, `101`, `011`, `0101`
  * **Rechazadas (5):** `λ`, `0`, `1`, `10`, `010`
* **Archivo JFLAP:** `automatas/ejercicio_156.jff`

---

### Ejercicio 157*
* **Enunciado:** Hallar la tabla de transiciones del autómata del diagrama y simplificarlo.
* **Procedimiento:** Los estados $B, C, D$ forman un ciclo cerrado bajo `0` y todos transicionan a $E$ con `1`, por lo que $B \equiv C \equiv D \Rightarrow BCD$, reduciendo el AFD a 4 estados.
* **Pruebas de validación:**
  * **Aceptadas (5):** `1`, `10`, `010`, `0010`, `1110`
  * **Rechazadas (5):** `λ`, `0`, `01`, `11`, `011`
* **Archivo JFLAP:** `automatas/ejercicio_157.jff`

---

## Bloque C: Autómatas Finitos No Deterministas y Determinización (Ejercicios 189* – 262*)

### Ejercicio 189*
* **Enunciado:** AFN sobre $\Sigma = \{0, 1\}$ que identifica palabras que contienen `00101` o `00110`.
* **Justificación de estados:** 8 estados ($q_0$ a $q_7$) con prefijo común `001` ($q_0 \to q_1 \to q_2 \to q_3$) que se bifurca hacia $*q_5$ (`00101`) y $*q_7$ (`00110`).
* **Pruebas de validación:**
  * **Aceptadas (5):** `00101`, `00110`, `1001011`, `0001100`, `11001010`
  * **Rechazadas (5):** `λ`, `001`, `00100`, `00111`, `101010`
* **Archivo JFLAP y evidencia:** `automatas/ejercicio_189.jff` | `evidencias/jflap/ejercicio_189.png`

---

### Ejercicio 190*
* **Enunciado:** AFN sobre $\Sigma = \{0, 1\}$ que identifica palabras que contienen `11010` y `10100`.
* **Justificación de estados:** 12 estados ($q_0$ a $q_{11}$) que evalúan de forma no determinista la aparición de `11010` seguida de `10100` o viceversa, aceptando en $*q_{11}$.
* **Pruebas de validación:**
  * **Aceptadas (5):** `01101010100`, `1101010100`, `1010011010`, `11010010100`, `010100110101`
  * **Rechazadas (5):** `λ`, `11010`, `10100`, `11010100`, `000111`
* **Archivo JFLAP:** `automatas/ejercicio_190.jff`

---

### Ejercicio 192*
* **Enunciado:** Determinización del AFN dado a AFD equivalente mediante construcción por subconjuntos.
* **Justificación de estados:** 4 subconjuntos alcanzables ($A=\{A\}$, $B=\{B\}$, $*BC=\{B,C\}$, $AB=\{A,B\}$), siendo $*BC$ el único estado de aceptación al contener a $C$.
* **Pruebas de validación:**
  * **Aceptadas (5):** `1`, `001`, `101`, `0001`, `1001`
  * **Rechazadas (5):** `λ`, `0`, `00`, `0111`, `10`
* **Archivo JFLAP:** `automatas/ejercicio_192.jff`

---

### Ejercicio 193*
* **Enunciado:** Determinización del AFN dado a AFD equivalente mediante construcción por subconjuntos.
* **Justificación de estados:** 5 subconjuntos alcanzables ($A$, $BC$, $*BCD$, $*ACD$, $C$), aceptando aquellos que contienen al estado final $D$ del AFN original.
* **Pruebas de validación:**
  * **Aceptadas (5):** `00`, `01`, `000`, `011`, `0100`
  * **Rechazadas (5):** `λ`, `0`, `1`, `01101`, `001`
* **Archivo JFLAP:** `automatas/ejercicio_193.jff`

---

### Ejercicio 260*
* **Enunciado:** Encontrar el AFD equivalente al AFN de la figura mediante construcción por subconjuntos.
* **Justificación de estados:** 5 estados ($A=\{q_0\}$, $B=\{q_0,q_1\}$, $C=\{q_0,q_3\}$, $*D=\{q_0,q_1,q_2\}$, $E=\{q_0,q_3,q_4\}$), aceptando las cadenas terminadas en `00` ($*D$).
* **Pruebas de validación:**
  * **Aceptadas (5):** `00`, `100`, `000`, `1100`, `0100`
  * **Rechazadas (5):** `λ`, `0`, `1`, `01`, `111`
* **Archivo JFLAP y evidencia:** `automatas/ejercicio_260.jff` | `evidencias/jflap/ejercicio_260.png`

---

### Ejercicio 261*
* **Enunciado:** Determinar el AFD equivalente para el AFN de la figura dada.
* **Justificación de estados:** 5 subconjuntos ($A=\{q_0\}$, $B=\{q_1,q_2\}$, $C=\{q_3\}$, $BC=\{q_1,q_2,q_3\}$, $*D=\{q_4\}$).
* **Pruebas de validación:**
  * **Aceptadas (5):** `11`, `011`, `0011`, `01011`, `00011`
  * **Rechazadas (5):** `λ`, `0`, `1`, `01`, `110`
* **Archivo JFLAP:** `automatas/ejercicio_261.jff`

---

### Ejercicio 262*
* **Enunciado:** Diseñar un AFN que acepte $L = \{ab, ba\}$ y obtener su AFD equivalente.
* **Justificación de estados:** 6 estados ($A$ inicial, $B$ tras `a`, $C$ tras `b`, $*D$ tras `ab`, $*E$ tras `ba` y estado pozo $T$ para cualquier longitud distinta de 2).
* **Pruebas de validación:**
  * **Aceptadas (5):** `ab`, `ba` *(el lenguaje es finito y consta únicamente de estas 2 cadenas)*
  * **Rechazadas (5):** `λ`, `a`, `b`, `aa`, `aba`
* **Archivo JFLAP:** `automatas/ejercicio_262.jff`