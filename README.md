# Análisis de Churn Bancario

Proyecto de práctica orientado a aprendizaje y ejercicio de pandas y Python. No busca ser una solución de negocio ni un modelo predictivo; el objetivo es aplicar y consolidar herramientas de análisis exploratorio de datos (EDA) usando un dataset real de churn bancario.

## Dataset

`Churn_Modeling.csv` — 10.000 registros de clientes de un banco, con variables demográficas (edad, género, país), financieras (balance, salario estimado, historial crediticio) y de relación con el banco (antigüedad, cantidad de productos, si tiene tarjeta de crédito, si es miembro activo), además de la variable objetivo `Exited` (1 si el cliente se fue, 0 si se quedó).

## Estructura del análisis

### 1. Exploración y limpieza
- Verificación de duplicados y nulos en `CustomerId` (identificador único de cliente).
- Descarte de columnas sin poder explicativo: `RowNumber`, `CustomerId`, `Surname`.
- Revisión de tipos de dato para identificar variables que, aunque numéricas, representan categorías (`HasCrCard`, `IsActiveMember`).

### 2. Análisis univariado y bivariado
Comparación de la tasa de churn general contra distintos grupos:

| Variable | Detalle |
|---|---|
| Tasa de churn general | 20.37% |
| Geography | Alemania 32.4% vs Francia 16.1% y España 16.7% |
| Gender | Female 25.1% vs Male 16.5% |
| Age (promedio) | 44.8 años en clientes que se fueron vs 37.4 en los que se quedaron |
| Balance (promedio) | 91.1k en clientes que se fueron vs 72.7k en los que se quedaron |
| CreditScore (promedio) | 645 vs 652 — diferencia mínima, variable sin relevancia aparente |

### 3. Feature engineering
- **RangoEdad**: segmentación de `Age` en rangos (18-30, 30-45, 45-60) mediante `pd.cut()`. Resultado: el churn salta de 7.5% (18-30) a 15.7% (30-45) y a 51.1% (45-60), mostrando que el riesgo no crece de forma gradual sino con un quiebre marcado a partir de los 45 años.
- **BalanceCero**: bandera booleana para identificar clientes con balance en 0. Resultado: los clientes con balance en 0 tienen menor churn (13.8%) que los que sí tienen fondos depositados (24.1%), un hallazgo contraintuitivo que queda abierto para profundizar.

### 4. Cruce de variables (pivot_table)
Tabla cruzada de `Geography` x `Gender` sobre `Exited`:

| Geography | Female | Male |
|---|---|---|
| France | 20.3% | 12.7% |
| Germany | 37.5% | 27.8% |
| Spain | 21.2% | 13.1% |

El cruce muestra que los efectos de país y género son independientes entre sí: el patrón de mayor churn femenino se sostiene en los tres países, y Alemania se mantiene como el país de mayor riesgo dentro de ambos géneros. La combinación de mayor riesgo es mujer + Alemania (37.5%), y la de menor riesgo es hombre + Francia (12.7%).

## Herramientas utilizadas

Python, pandas — `groupby`, `pivot_table`, `pd.cut`, comparaciones booleanas, agregaciones con `mean`.

## Notas

Este proyecto fue desarrollado como ejercicio de aprendizaje: cada decisión de análisis (qué agrupar, qué comparar, qué transformar) fue pensada y resuelta de forma manual como parte del proceso de práctica, no generada automáticamente.
