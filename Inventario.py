#Entrada de datos (variables en Python):

    #Crea un archivo inventario.py.
    #Declara variables para nombre (string), precio (float) y cantidad (int).
    #Solicita al usuario estos datos con la función input().
    #Asegúrate de que el precio y la cantidad se conviertan correctamente a sus tipos numéricos usando float() e int().
    #Si el usuario ingresa un valor inválido, muestra un mensaje y vuelve a pedirlo.

#Declaracion de variables
nombre = ""
precio = float
cantidad = int  
val = 5

#Entrada de datos
#Ingresar nombre
nombre = input("Ingrese el nombre del producto: ")

#Ingresa el precio y verifica que si esta en el rango sino vuelve a intentarlo
while (val > 0):
    precio = float(input("Ingrese el precio del producto: "))

    if (precio < 0):
        print (f"Error. {precio} Es un numero negativo, inserta un numero positivo")

    else:
        break

#Ingresa la cantidad y verifica que si esta en el rango sino vuelve a intentarlo
while (val > 0):
    cantidad = int(input("Ingrese la cantidad del producto: "))

    if (cantidad < 0):
        print (f"Error. {cantidad} Es un numero negativo, inserta un numero positivo")

    else:
        break

#Operación matemática (costo total):

    #Crea una variable llamada costo_total.
    #Almacena en ella el resultado de multiplicar el precio por la cantidad (precio * cantidad).
    #Asegúrate de que la operación se realice después de validar los datos de entrada.


#Operacion matematica

costo_total = (precio * cantidad)

#Mostrar resultados en consola:

    #Usa la función print() para mostrar un mensaje con:
        #Nombre del producto
        #Precio unitario
        #Cantidad
        #Costo total calculado
    #El formato del mensaje debe ser claro, por ejemplo: "Producto: Lápiz | Precio: 500 | Cantidad: 3 | Total: 1500"

#Mostrar resultado

print(f"El nombre del producto es: {nombre}")
print(f"Precio unitario es de: {precio}")
print(f"La cantidad de producto es de: {cantidad}")
print(f"El costo total calculado es: {costo_total}")










