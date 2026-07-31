import pandas as pd

db = pd.read_csv("Churn Modeling.csv")

#Imprime en consola la cantidad de duplicados en la columna de customer id
print("--"*40)
print("")
print("La cantidad de duplicados en CustomerId es: ",db['CustomerId'].duplicated().sum()) # aca se hace uso del "".duplicated" que sirve para ver la cantidad de duplicados pero si no le aclaras en que columna te tira de todas.
print("La cantidad de Nulos en CustomerId es: ",db['CustomerId'].isnull().sum())
print("")
print("--"*40)

# Eliminamos las columnas que no van a aportar al calculo del churn
print("--"*40)
print("")

print("El promedio de Exited es: ",db['Exited'].mean())
print("."*40) # aca hice uso del ".mean" para sacar un promedio en una columna especifica.
print("El promedio por ciudad es: ")
print(db.groupby("Geography")['Exited'].mean())
print("."*40)
print("El promedio por genero es: ")
print(db.groupby("Gender")['Exited'].mean())
print("."*40)
print("El promedio por edad es:")
print(db.groupby("Exited")['Age'].mean())
print("."*40)
print("El promedio por balance es:")
print(db.groupby("Exited")['Balance'].mean())
print("."*40)
print("El promedio por historial crediticio es: ")
print(db.groupby("Exited")['CreditScore'].mean())
print("."*40)


#Aca vamos a crear una columna mas en la tabla para agrupar los churn por edad
edades = [18, 30, 45, 60]
db['RangoEdad'] = pd.cut(db['Age'], (edades)) # Esta linea lo que hace es guardarme en la memoria una copia del csv pero con una columna extra que tiene los datos que yo le pase, esto es pq pandas no pasa todo a la base de datos si no que te deja experimentar.

#Ahora vamos a hacer un promedio con la nueva columna
print("El promedio por rango de edad es: ")
print(db.groupby("RangoEdad")['Exited'].mean())
print("."*40)
print("El promedio de balance cero es: ")
db['BalanceCero'] = db['Balance'] == 0
print(db.groupby("BalanceCero")['Exited'].mean())
print("."*40)
print("Nuevo pivot de tablas")
print(db.pivot_table(index = "Geography", columns = "Gender", values = "Exited"))
print("."*40)
print("--"*40)