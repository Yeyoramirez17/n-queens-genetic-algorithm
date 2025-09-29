# Algoritmo Evolutivo aplicado al Problema de las N-Reinas

Este proyecto implementa un **Algoritmo Evolutivo (AE)** para resolver el problema de las **N-Reinas**, donde el objetivo es colocar N reinas en un tablero de ajedrez N×N de forma que ninguna se ataque entre sí.

La implementación usa:

* Representación como **permutaciones**.
* **Fitness** que minimiza los conflictos en diagonales.
* **Selección por torneo**.
* **Cruce OX (Order Crossover)**.
* **Mutación por intercambio (swap)**.
* Estrategia **(μ + λ)** para la sustitución de generaciones.

---

## ⚙️ Proceso de un Algoritmo Evolutivo aplicado a N-Reinas

### 1. Inicialización

Se genera una **población inicial** de tamaño μ, donde cada individuo es una permutación aleatoria de `[0..N-1]`.
Esta representación garantiza que no haya conflictos en filas ni columnas.

Ejemplo para N=4:

```
[1, 3, 0, 2]
```

Significa:

* Columna 0 → fila 1
* Columna 1 → fila 3
* Columna 2 → fila 0
* Columna 3 → fila 2

### 2. Evaluación

Cada individuo se evalúa con la **función de fitness**, que mide cuántos conflictos diagonales existen.
Una solución válida tiene `fitness = 0`.

Ejemplo:

```
fitness([1, 3, 0, 2]) = 0   # solución válida
fitness([0, 1, 2, 3]) = -6  # muchas colisiones en diagonales
```

### 3. Selección

Se utiliza **selección por torneo**:

* Se eligen al azar `k` individuos.
* Se compara su fitness.
* Gana el de mayor fitness.

Esto da mayor probabilidad a los buenos individuos, sin excluir a los demás.

### 4. Cruce (Crossover)

Se aplica el **Order Crossover (OX)**:

* Se selecciona un segmento de un padre.
* Se preserva el orden relativo de los valores del otro padre.
* Resultado: un hijo que sigue siendo permutación.

Ejemplo:

```
p1 = [1, 3, 0, 2]
p2 = [2, 0, 3, 1]
child = [1, 3, 2, 0]
```

### 5. Mutación

Se introduce diversidad con **mutación por swap**:

* Se seleccionan dos posiciones al azar.
* Se intercambian.

Ejemplo:

```
[1, 3, 0, 2] → swap(1, 2) → [1, 0, 3, 2]
```

### 6. Sustitución

Se usa la estrategia **(μ + λ)**:

* Se generan λ hijos.
* Se combinan padres + hijos.
* Se seleccionan los **μ mejores** para la nueva generación.

De esta forma, los padres pueden sobrevivir si aún son competitivos.

### 7. Repetir el proceso

Se repiten los pasos 2 a 6 hasta que:

* Se encuentre una solución (`fitness = 0`), o
* Se alcance un número máximo de generaciones.

---

### Generalización: N Reinas en un Tablero M x M (`mn-queens.py`)

La versión `mn-queens.py` adapta el algoritmo para el caso general donde el número de reinas (N) puede ser diferente a las dimensiones del tablero (M). Esto requiere cambios fundamentales en la lógica del algoritmo:

*   **Representación del Cromosoma:** Se abandona la permutación. Ahora, un cromosoma es una lista de `N` enteros, donde cada entero representa la columna de una reina en una fila específica. Esto es más flexible y permite que `N` y `M` sean distintos.

*   **Función de Fitness:** Debido a que la nueva representación no previene que varias reinas se coloquen en la misma columna, la función de fitness se actualiza para detectar y penalizar explícitamente tanto los conflictos de columna como los diagonales.

*   **Operadores Genéticos (Cruce y Mutación):** Ya no se necesitan los operadores especializados para permutaciones (como OX Crossover o Swap Mutation). Se utilizan operadores más genéricos y estándar, como el cruce de un solo punto y la mutación que cambia el valor de un gen (la columna de una reina) por uno nuevo y aleatorio.
