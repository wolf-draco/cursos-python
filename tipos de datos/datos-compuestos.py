#todos los tipos de datos compuestos pueden contener diferentes tipos de datos, como cadenas, números, booleanos, etc. Ademas de tener que separar los elementos con comas, cada tipo de dato compuesto tiene su propia sintaxis para definirlo y acceder a sus elementos.

lista = ["Juan", "Rojas", True, 1.72] # Lista con diferentes tipos de datos

#la lista es mutable, se pueden modificar sus elementos y se usan corchetes [] para definirla

print(lista) # Imprime la lista completa
print(lista[0]) # Imprime el primer elemento de la lista
print(lista[1]) # Imprime el segundo elemento de la lista
print(lista[2]) # Imprime el tercer elemento de la lista
print(lista[3]) # Imprime el cuarto elemento de la lista



tupla = ("Python", "Java", "C++") # Tupla con diferentes tipos de datos 

#la tupla es inmutable, no se pueden modificar sus elementos y se usan paréntesis () para definirla

print(tupla) # Imprime la tupla completa
print(tupla[0]) # Imprime el primer elemento de la tupla
print(tupla[1]) # Imprime el segundo elemento de la tupla
print(tupla[2]) # Imprime el tercer elemento de la tupla



lista[0] = "Maria" # Modifica el primer elemento de la lista

tupla[0] = "JavaScript" # Esto generará un error porque las tuplas son inmutables



conjunto = {"Python", "Java", "C++"} # Conjunto con diferentes tipos de datos

#el conjunto es una colección no ordenada de elementos únicos y se usan llaves {} para definirlo y tampoco se pueden modificar sus elementos

print(conjunto) # Imprime el conjunto completo
print("Python" in conjunto) # Verifica si "Python" está en el conjunto
print("JavaScript" not in conjunto) # Verifica si "JavaScript" no está en el conjunto

#no se puede mostrar un elemento específico del conjunto porque no tiene un orden definido, pero se puede verificar si un elemento está presente o no en el conjunto.

print(conjunto[0]) # Esto generará un error porque los conjuntos no tienen un orden definido

#se puede reescribir el conjunto completo, pero no se pueden modificar elementos individuales
conjunto = {"JavaScript", "Ruby", "Go"} # Reescribe el conjunto completo

#no puede haber elementos duplicados en un conjunto, si se intenta agregar un elemento que ya existe, no se agregará y no generará un error

conjunto = {"Python", "Java", "C++", "Python"} # Intenta agregar un elemento duplicado al conjunto
print(conjunto) # Imprime el conjunto completo, no se agregará el elemento duplicado "Python"

dictionario = {"nombre": "Juan", "apellido": "Rojas", "edad": 30} # Diccionario con diferentes tipos de datos

#el diccionario es una colección de pares clave-valor, donde cada clave es única y se usan llaves {} para definirlo.

#carece de un orden específico, por lo que no se puede garantizar el orden de los elementos al imprimir el diccionario o al iterar sobre él. Sin embargo, a partir de Python 3.7, los diccionarios mantienen el orden de inserción de los elementos, lo que significa que los elementos se imprimirán en el orden en que fueron agregados al diccionario.

print(dictionario) # Imprime el diccionario completo
print(dictionario["nombre"]) # Imprime el valor asociado a la clave "nombre"
print(dictionario["apellido"]) # Imprime el valor asociado a la clave "apellido"
print(dictionario["edad"]) # Imprime el valor asociado a la clave "edad"

dictionario["nombre"] = "Maria" # Modifica el valor asociado a la clave "nombre"
print(dictionario) # Imprime el diccionario completo con el valor modificado  

#tambien se puede escribir en multiples líneas para mejorar la legibilidad, especialmente cuando el diccionario tiene muchas claves y valores

dictionario = {
    "nombre": "Juan", 
    "apellido": "Rojas", 
    "edad": 30
} # Diccionario con diferentes tipos de datos escrito en múltiples líneas

print(dictionario) # Imprime el diccionario completo


#el nombre que se le da al valor es usado como una clave para acceder a ese valor, por lo que cada clave debe ser única dentro del diccionario. Si se intenta agregar una clave que ya existe, el valor asociado a esa clave se actualizará con el nuevo valor, en lugar de crear una nueva entrada en el diccionario.

diccionario = {
    "nombre": "Juan",
    "apellido": "Rojas",
    "edad": 30,
    "nombre": "Maria" # Intenta agregar una clave duplicada al diccionario
}

print(diccionario) # Imprime el diccionario completo, el valor asociado a la clave "nombre" se actualizará a "Maria"

