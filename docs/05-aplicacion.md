# Ejercicio 5. Aplicación con interfaz gráfica

## 1. Arquitectura de la solución

Para garantizar la separación entre la lógica matemática y la interfaz de usuario, el desarrollo se dividió en tres componentes independientes:

* **`src/lenguajes.py`:** Módulo de funciones puras sin dependencias gráficas que implementa el cálculo de prefijos, sufijos, subcadenas únicas, cerradura de Kleene ($\Sigma^*$) y cerradura positiva ($\Sigma^+$), además de las validaciones de entrada y el límite de seguridad de $200{,}000$ cadenas.
* **`src/app.py`:** Interfaz gráfica desarrollada con **Flet** (`0.86.5`) que consume las funciones de `lenguajes.py`, permite visualizar los conjuntos resultantes y ofrece exportación directa a archivos de texto (`.txt`) dentro del directorio ignorado `salidas/`.
* **`tests/test_lenguajes.py`:** Suite de 8 pruebas unitarias automatizadas con **pytest** (`8.3.4`) ejecutada en los tres intérpretes de Python (`3.11`, `3.12` y `3.13`).

---

## 2. Respuestas a las preguntas teóricas

### Operación 1: Subcadenas, prefijos y sufijos

1. **¿Cuántos prefijos tiene una cadena de longitud $n$?**
   Una cadena $w$ de longitud $|w| = n$ tiene exactamente **$n + 1$ prefijos** (correspondientes a las longitudes $0, 1, 2, \dots, n$). De estos, $n$ son prefijos propios (todos excepto la cadena completa $w$).

2. **¿Cuántas subcadenas distintas puede tener como máximo una cadena de longitud $n$?**
   Como máximo, una cadena de longitud $n$ (cuando todos sus símbolos son distintos entre sí) puede tener:
   $$\frac{n(n + 1)}{2} + 1 \text{ subcadenas distintas}$$
   El término $\frac{n(n+1)}{2} = \sum_{k=1}^{n} (n - k + 1)$ contabiliza todas las subcadenas no vacías posibles según sus posiciones inicial y final $(i, j)$ con $0 \le i < j \le n$, y se suma $+1$ por la cadena vacía $\lambda$. Si la cadena contiene símbolos repetidos, el número de subcadenas *distintas* es estrictamente menor que esta cota superior.

3. **¿Se incluye la cadena vacía ($\lambda$) entre los prefijos y sufijos? Justificación:**
   **Sí, se incluye en ambos conjuntos** (así como en el de subcadenas). Formalmente, una cadena $u$ es prefijo de $w$ si existe $v \in \Sigma^*$ tal que $w = uv$, y es sufijo de $w$ si existe $x \in \Sigma^*$ tal que $w = x u$. Dado que $\lambda$ es el elemento neutro de la concatenación ($w = \lambda w = w \lambda$), se cumple por definición que $\lambda$ es tanto prefijo como sufijo de cualquier cadena $w \in \Sigma^*$.

---

### Operación 2: Cerradura de Kleene ($\Sigma^*$) y cerradura positiva ($\Sigma^+$)

1. **Crecimiento exponencial y justificación del límite de $200{,}000$ cadenas:**
   Para un alfabeto finito de tamaño $|\Sigma| = m$ y una longitud máxima $k$, la cantidad de cadenas generadas está dada por una serie geométrica:
   * En $\Sigma^*$ (longitudes $0$ a $k$): $\sum_{i=0}^{k} m^i = \frac{m^{k+1} - 1}{m - 1}$ (para $m > 1$), o $k + 1$ si $m = 1$.
   * En $\Sigma^+$ (longitudes $1$ a $k$): $\sum_{i=1}^{k} m^i = \frac{m(m^k - 1)}{m - 1}$ (para $m > 1$), o $k$ si $m = 1$.

   Debido al crecimiento exponencial $O(m^k)$, valores moderados como $|\Sigma| = 10$ y $k = 6$ producen $1{,}111{,}111$ cadenas, lo cual saturaría la memoria RAM y congelaría el renderizado de la interfaz gráfica. Por ello, antes de construir el producto cartesiano, el sistema calcula analíticamente el tamaño resultante y rechaza con un mensaje explícito cualquier solicitud que supere el umbral de **$200{,}000$ cadenas**.

2. **Diferencia en el caso límite $k = 0$:**
   Para una longitud máxima $k = 0$, la cerradura de Kleene contiene únicamente la cadena vacía ($\Sigma^0 = \{\lambda\}$), mientras que la cerradura positiva resulta en el conjunto vacío ($\Sigma^+_{\le 0} = \emptyset$), ya que exige cadenas de longitud al menos $1$.

---

## 3. Evidencias de pruebas y ejecución

* **Pruebas automatizadas (`pytest`) en Python 3.11, 3.12 y 3.13:** `evidencias/app/pytest_3_entornos.png` (8 pruebas superadas en los tres intérpretes).
* **Interfaz gráfica en Flet (cálculo de operaciones y exportación `.txt`):** `evidencias/app/interfaz_resultados.png`.
* **Validación de límite de $200{,}000$ cadenas en Flet:** `evidencias/app/interfaz_limite.png`.