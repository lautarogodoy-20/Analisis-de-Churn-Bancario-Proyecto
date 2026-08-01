# Visualización — Análisis de Churn Bancario

Segunda etapa del proyecto de churn, enfocada en practicar visualización de datos con matplotlib. Reutiliza el mismo dataset (`Churn_Modeling.csv`) y los mismos cálculos ya hechos en la etapa anterior, ahora representados en gráficos en vez de tablas de consola.

## Objetivo

Práctica y aprendizaje de matplotlib como primera librería de visualización, sin buscar aportar un análisis nuevo — cada gráfico corresponde a un resultado ya calculado y documentado en el README principal del proyecto.

## Gráficos incluidos

- Tasa de churn por `Geography`
- Tasa de churn por `Gender`
- Edad promedio según `Exited`
- Balance promedio según `Exited`
- CreditScore promedio según `Exited`
- Tasa de churn por `RangoEdad`
- Tasa de churn por `BalanceCero`
- Tasa de churn cruzada por `Geography` y `Gender` (barras agrupadas)

## Herramientas nuevas practicadas

- `matplotlib.pyplot` — `plt.bar()`, `plt.show()`
- Conversión de intervalos a texto (`.astype(str)`) para poder graficar una columna de rangos (`RangoEdad`)
- Barras agrupadas: posiciones numéricas con `numpy` (`np.arange`), desplazamiento de barras, `width`, `plt.xticks()` y `plt.legend()` para comparar dos categorías a la vez en un mismo gráfico

## Notas

Al igual que la etapa anterior, este es un ejercicio de aprendizaje: el objetivo es practicar la librería, no producir un dashboard final. Cada gráfico fue armado y depurado manualmente como parte del proceso de aprendizaje.
