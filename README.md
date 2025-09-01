### Actividad Práctica: "Calculadora de Impuestos y Propina" 💰

**IMPORTANTE:** Por favor lee cuidadosamente las instrucciones y rúbrica de evaluación.

**Objetivo:** Desarrolla un programa en Python que calcule el costo total de una comida en un restaurante, considerando impuestos y propina. El programa debe estar organizado en dos funciones principales.

**Instrucciones:**

1.  **Función `calcular_impuesto`**:
    * Debe tomar un parámetro: el `costo_comida`.
    * Dentro de la función, utiliza una condición (`if`) para aplicar un impuesto del **15%** si el costo de la comida es mayor a $50.00.
    * Si el costo es $50.00 o menor, el impuesto es del **10%**.
    * La función debe devolver el **monto del impuesto** (no el total).

2.  **Función `calcular_propina`**:
    * Debe tomar un parámetro: el `costo_comida`.
    * Utiliza una condición (`if`) para determinar el porcentaje de la propina:
        * Si el `costo_comida` es mayor a $50.00, la propina es del **20%**.
        * Si el `costo_comida` es $50.00 o menor, la propina es del **15%**.
    * La función debe devolver el **monto de la propina**.

3.  **Programa Principal**:
    * Pide al usuario que ingrese el costo de la comida usando `input()`. Asegúrate de convertir la entrada a un número (`float`).
    * Llama a ambas funciones (`calcular_impuesto` y `calcular_propina`) pasando el costo de la comida como argumento.
    * Calcula el `costo_total` sumando el `costo_comida`, el `monto_impuesto` y el `monto_propina`.
    * Imprime el desglose del costo de forma clara, mostrando el costo original, el impuesto, la propina y el costo total.
    * Tu programa debe llamarse `A0XXXXXXX_actividad_funciones.py`, donde A0XXXXXXX es tu matrícula, ya que deberás subir tu programa.

***

### Rúbrica de Evaluación (Valor: 10 puntos) ✅

| Criterio de Evaluación | Puntos Posibles | Puntos Obtenidos |
| :--- | :--- | :--- |
| **Definición de funciones** (`def`) | 2 | |
| El programa define correctamente las dos funciones solicitadas: `calcular_impuesto` y `calcular_propina`. | | |
| **Lógica condicional** (`if`) | 2 | |
| Cada función implementa la lógica condicional (`if`) correctamente para aplicar los porcentajes de impuestos y propina según el costo de la comida. | | |
| **Interacción con el usuario** (`input`) | 2 | |
| El programa pide la entrada del usuario para el costo de la comida y la procesa adecuadamente. | | |
| **Cálculos e impresión** | 2 | |
| El programa calcula el costo total correctamente y muestra el desglose del total de forma clara y legible. | | |
| **Comentarios de código** (`#`) | 1 | |
| Las funciones están comentadas para explicar su propósito y lo que devuelven. | | |
| **Manejo de excepciones** | 1 | |
| Se usa la sentencia `try...except` para validar errores al ingresar el costo de la comida. | | |
| **Total** | **10** | |
