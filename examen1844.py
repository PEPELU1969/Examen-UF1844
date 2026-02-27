# 1.- Escribe un programa que:
#   1. Pida al usuario su nombre completo.
#   2. Muestre:
#       ○ El nombre en mayúsculas.
#       ○ El nombre en minúsculas.
#       ○ El número total de caracteres (incluyendo espacios).
#       ○ El nombre sin espacios al inicio ni al final.

nombre = input("Introduce tu nombre completo: ")

print("Nombre en mayúsculas:", nombre.upper())
print("Nombre en minúsculas:", nombre.lower())
print("Número total de caracteres:", len(nombre))
print("Nombre sin espacios al inicio ni final:", nombre.strip())


#2.- Crea una lista con 5 números introducidos por el usuario.
#   1. Muestra:
#      ○ La lista completa.
#      ○ El número mayor.
#      ○ El número menor.
#      ○ La suma total de los números

numeros = []
for i in range(5):
    num = int(input(f"Introduce el número {i+1}: "))
    numeros.append(num)

print("La lista completa es:", numeros)
print("El número mayor es:", max(numeros))
print("El número menor es:", min(numeros))
print("La suma total de los números es:", sum(numeros))


#3.- Crea un programa que:
#   1. Solicite al usuario: Nombre, Edad y Ciudad.
#   2. Guarde los datos en un diccionario.
#   3. Muestre un mensaje como: "Juan tiene 25 años y vive en Madrid."

nombre = input("Introduce tu nombre: ")
edad = int(input("Introduce tu edad: "))
ciudad = input("Introduce tu ciudad: ")

persona = {
    "nombre": nombre,
    "edad": edad,
    "ciudad": ciudad
}

print(f"{persona['nombre']} tiene {persona['edad']} años y vive en {persona['ciudad']}.")


#4.- Define una función llamada area_rectangulo(base, altura) que devuelva el área.
#   1. Pide al usuario base y altura.
#   2. Muestra el resultado llamando a la función.
#   NOTA: Validar que los valores sean positivos.

def area_rectangulo(base, altura):
    return base * altura

base = float(input("Introduce la base del rectángulo: "))
altura = float(input("Introduce la altura: "))

if base > 0 and altura > 0:
    print("El área del rectángulo es:", area_rectangulo(base, altura))
else:
    print("Tiene que ser mayor de 0")


#5.- Sistema Básico de Gestión de Inventario
#   1. Desarrollar un programa que permita gestionar un inventario utilizando:
#       ● Diccionarios
#       ● Bucles
#       ● Condicionales
#   Crea un programa que gestione un inventario de una tienda.
#   El inventario debe almacenarse en un diccionario con la siguiente estructura:
#       inventario = {
#       "manzanas": 10,
#       "peras": 5,
#       "naranjas": 8 }
#   El programa debe mostrar el siguiente menú repetidamente hasta que el usuario decida salir:
#       1. Mostrar inventario
#       2. Añadir producto
#       3. Actualizar cantidad
#       4. Eliminar producto
#       5. Salir

inventario = {
    "manzanas": 10,
    "peras": 5,
    "naranjas": 8
}
while True:

    print("\nMenú de Inventario:")
    print("1. Mostrar inventario")
    print("2. Añadir producto")
    print("3. Actualizar cantidad")
    print("4. Eliminar producto")
    print("5. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        print("Inventario actual:")
        for producto, cantidad in inventario.items():
            print(f"{producto}: {cantidad}")

    elif opcion == "2":
        producto = input("Introduce el nombre del producto a añadir: ")
        cantidad = int(input("Introduce la cantidad: "))
        if producto in inventario:
            inventario[producto] += cantidad
        else:
            inventario[producto] = cantidad
        print(f"{cantidad} {producto} añadido al inventario.")

    elif opcion == "3":
        producto = input("Introduce el nombre del producto a actualizar: ")
        if producto in inventario:
            cantidad = int(input("Introduce la nueva cantidad: "))
            inventario[producto] = cantidad
            print(f"Cantidad de {producto} actualizada a {cantidad}.")
        else:
            print(f"{producto} no se encuentra en el inventario.")

    elif opcion == "4":
        producto = input("Introduce el nombre del producto a eliminar: ")
        if producto in inventario:
            del inventario[producto]
            print(f"{producto} eliminado del inventario.")
        else:
            print(f"{producto} no se encuentra en el inventario.")

    elif opcion == "5":
        print("Saliendo del programa...")
        break

    else:
        print("Opción no válida")