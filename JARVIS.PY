import random

print("==========================================")
print("       BIENVENIDO, SOY JARVIS")
print("==========================================")
print("Buenos dias, señor.")
print("Hoy sere su mayordomo de cocina.")
print("Preparare un desayuno especialmente para usted.")
print("------------------------------------------")

# MENU DE INGREDIENTES
opciones = [
    "Huevo",
    "Jamon",
    "Tocino",
    "Queso",
    "Cebolla",
    "Tomate",
    "Champinones",
    "Salchicha",
    "Aguacate"
]

print("\nJARVIS: Estos son los ingredientes disponibles:")

for i in range(len(opciones)):
    print(f"{i + 1}. {opciones[i]}")

# ELECCION DE INGREDIENTES
ingredientes = []

cantidad = int(input("\n¿Cuantos ingredientes desea elegir? "))

for i in range(cantidad):
    eleccion = int(input(f"Elija su ingrediente numero {i + 1}: "))

    if 1 <= eleccion <= len(opciones):
        ingrediente = opciones[eleccion - 1]

        if ingrediente not in ingredientes:
            ingredientes.append(ingrediente)
        else:
            print("Ya selecciono ese ingrediente, señor.")
    else:
        print("Opcion no valida, señor.")

print("------------------------------------------")

# PREGUNTAR POR ALERGIAS
print("JARVIS: Ahora necesito conocer sus alergias.")

alergias = input(
    "¿Es alergico a algun alimento? (si/no): "
).lower()

ingredientes_prohibidos = []

if alergias == "si":

    cantidad_alergias = int(
        input("¿Cuantos alimentos le causan alergia?: ")
    )

    for i in range(cantidad_alergias):

        alergia = input(
            f"Escriba su alergia numero {i + 1}: "
        ).lower().strip()

        ingredientes_prohibidos.append(alergia)

    # ELIMINAR INGREDIENTES ALERGENOS
    ingredientes = [
        ingrediente for ingrediente in ingredientes
        if ingrediente.lower() not in ingredientes_prohibidos
    ]

    print("JARVIS: He excluido los ingredientes indicados.")

print("------------------------------------------")

# PREGUNTAR GUSTOS
print("JARVIS: Ahora conocere sus preferencias.")

preguntas = {
    "Cebolla": "¿Le gusta la cebolla?",
    "Tomate": "¿Le gusta el tomate?",
    "Picante": "¿Le gusta el picante?",
    "Queso": "¿Le gusta el queso?",
    "Champinones": "¿Le gustan los champinones?"
}

gustos = []

for alimento, pregunta in preguntas.items():

    if alimento.lower() in ingredientes_prohibidos:
        continue

    respuesta = input(pregunta + " (si/no): ").lower()

    if respuesta == "no":
        gustos.append(alimento)

    elif respuesta == "si":
        if alimento == "Picante":
            ingredientes.append("Picante")
        elif alimento in opciones and alimento not in ingredientes:
            ingredientes.append(alimento)

# ELIMINAR ALIMENTOS QUE NO LE GUSTAN
ingredientes = [
    ingrediente for ingrediente in ingredientes
    if ingrediente not in gustos
]

# ELIMINAR POSIBLES ALERGENOS NUEVAMENTE
ingredientes = [
    ingrediente for ingrediente in ingredientes
    if ingrediente.lower() not in ingredientes_prohibidos
]

print("------------------------------------------")

# SELECCION DE BEBIDA
print("JARVIS: Ahora seleccionaremos su bebida.")

bebidas = [
    "Jugo de naranja",
    "Jugo de mango",
    "Licuado de fresa",
    "Limonada",
    "Jugo de pina"
]

for i in range(len(bebidas)):
    print(f"{i + 1}. {bebidas[i]}")

eleccion_bebida = int(input("Elija su bebida: "))

if 1 <= eleccion_bebida <= len(bebidas):
    bebida = bebidas[eleccion_bebida - 1]
else:
    bebida = "Agua natural"
    print("Opcion no valida. Le ofreceremos agua natural.")

print("------------------------------------------")

# SELECCION DE POSTRE
print("JARVIS: ¿Que postre desea, señor?")

postres = [
    "Hotcakes",
    "Ensalada de frutas",
    "Pan dulce",
    "Yogur con granola"
]

for i in range(len(postres)):
    print(f"{i + 1}. {postres[i]}")

eleccion_postre = int(input("Elija su postre: "))

if 1 <= eleccion_postre <= len(postres):
    postre = postres[eleccion_postre - 1]
else:
    postre = "Sin postre"
    print("No se ha seleccionado un postre.")

# RESULTADO FINAL
print("\n==========================================")
print("       SU DESAYUNO ESTA LISTO")
print("==========================================")

print("\nJARVIS: He preparado el siguiente platillo:")

if len(ingredientes) > 0:

    # UNIR INGREDIENTES PARA FORMAR EL PLATILLO
    if len(ingredientes) == 1:
        platillo = ingredientes[0]

    elif len(ingredientes) == 2:
        platillo = " con ".join(ingredientes)

    else:
        platillo = ", ".join(ingredientes[:-1])
        platillo += " y " + ingredientes[-1]

    print("\nSu comida sera:", platillo)

else:
    print("No hay ingredientes disponibles para preparar su comida.")

print("\nSu bebida sera:", bebida)
print("Su postre sera:", postre)

print("\nAlergias registradas:")

if len(ingredientes_prohibidos) > 0:
    for alergia in ingredientes_prohibidos:
        print("-", alergia)
else:
    print("No reporto alergias.")

print("------------------------------------------")
print("JARVIS: Su desayuno ha sido personalizado.")
print("Espero que disfrute su comida, señor.")
print("Ha sido un placer atenderle.")
print("Atentamente: JARVIS, su mayordomo.")
print("==========================================")