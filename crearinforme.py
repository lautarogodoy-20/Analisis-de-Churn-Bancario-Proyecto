import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

db = pd.read_csv("Churn Modeling.csv")


db['CustomerId'].duplicated().sum()
db['CustomerId'].isnull().sum()
db['Exited'].mean()

churn_por_pais = db.groupby("Geography")['Exited'].mean()
plt.bar(churn_por_pais.index, churn_por_pais.values)
plt.show()

churn_por_genero = db.groupby("Gender")['Exited'].mean()
plt.bar(churn_por_genero.index, churn_por_genero.values)
plt.show()

churn_por_edad = db.groupby("Exited")['Age'].mean()
plt.bar(churn_por_edad.index, churn_por_edad.values)
plt.show()

churn_por_balance = db.groupby("Exited")['Balance'].mean()
plt.bar(churn_por_balance.index, churn_por_balance.values)
plt.show()

churn_por_historialcrediticio = db.groupby("Exited")['CreditScore'].mean()
plt.bar(churn_por_historialcrediticio.index, churn_por_historialcrediticio.values)
plt.show()

edades = [18, 30, 45, 60]
db['RangoEdad'] = pd.cut(db['Age'], (edades))

churn_por_rangoedad = db.groupby("RangoEdad")['Exited'].mean()
plt.bar(churn_por_rangoedad.index.astype(str), churn_por_rangoedad.values)
plt.show()

db['BalanceCero'] = db['Balance'] == 0

churn_por_balancero = db.groupby("BalanceCero")['Exited'].mean()
plt.bar(churn_por_balancero.index, churn_por_balancero.values)
plt.show()

tabla = db.pivot_table(index = "Geography", columns = "Gender", values = "Exited")
posiciones = np.arange(len(tabla.index))
plt.bar(posiciones - 0.2, tabla['Female'], width=0.4, label="Female")
plt.bar(posiciones + 0.2, tabla['Male'], width=0.4, label="Male")
plt.xticks(posiciones, tabla.index)
plt.legend()
plt.show()