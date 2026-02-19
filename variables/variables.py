a = 2 # Asignamos el valor 2 a la variable a
b = 3 # Asignamos el valor 3 a la variable b
c = a + b # Sumamos los valores de a y b, y asignamos el resultado a la variable c

print(c)



nombre = "Juan" # Asignamos el valor "Juan" a la variable nombre

print(nombre)



suma = 10 + 5 # Realizamos la suma de 10 y 5, y asignamos el resultado a la variable suma

print(suma)



contador = 0 # Asignamos el valor 0 a la variable contador, que se utilizará para contar algo
contador += 1 # Incrementamos el valor de contador en 1, lo que es equivalente a contador = contador + 1

print(contador) 



nombre2 = "María"
bienvenida = "Hola, " + nombre2 + "¿Cómo estás?" #concatena la cadena "Hola, ", el valor de nombre2 y la cadena "¿Cómo estás?" para crear un mensaje de bienvenida
print(bienvenida)



nombre3 = "Carlos"
bienvenida2 = f"Hola, {nombre3} ¿Cómo estás?" # Utiliza una f-string para crear un mensaje de bienvenida, donde el valor de nombre3 se inserta directamente en la cadena utilizando llaves {}
print(bienvenida2)



nombre4 = "Ana"
del nombre4 # Esto eliminará la variable nombre4, y si intentamos usarla después, obtendremos un error de NameError
bienvenida3 = "Hola, {} ¿Cómo estás?".format(nombre4)



nombre5 = "Luis"
bienvenida4 = "Hola, {0} ¿Cómo estás?".format(nombre5) # Utiliza el método format() para crear un mensaje de bienvenida, donde el valor de nombre5 se inserta en la posición indicada por {0}
print("juan" in bienvenida4) # Verifica si la cadena "juan" está presente en la variable bienvenida4, lo que devolverá False ya que bienvenida4 contiene "Hola, Luis ¿Cómo estás?"
print("Luis" in bienvenida4) # Verifica si la cadena "Luis" está presente
# en la variable bienvenida4, lo que devolverá True ya que bienvenida4 contiene "Hola, Luis ¿Cómo estás?"

print("Hola" not in bienvenida4) # Verifica si la cadena "Hola" no está presente en la variable bienvenida4, lo que devolverá False ya que bienvenida4 contiene "Hola, Luis ¿Cómo estás?"
print("Adiós" not in bienvenida4) # Verifica si la cadena "Adiós" no está presente en la variable bienvenida4, lo que devolverá True ya que bienvenida4 no contiene "Adiós"



nombreCompleto = "Juan Pérez" # Asignamos el valor "Juan Pérez" a la variable nombreCompleto utilizando camelCase, que es una convención común en Python para nombrar variables

nombre_completo = "María Gómez" # Asignamos el valor "María Gómez" a la variable nombre_completo utilizando snake_case, que es otra convención común en Python para nombrar variables

