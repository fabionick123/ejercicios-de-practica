import random as r

lista = []
try:
    cantidad = int(input("¿Cuantos nombres quieres introducir?: "))
except ValueError:
    print("el valor introducido es incorrecto")
for i in range(cantidad):
    añadir = input("Dime un nombre para que sea añadido a la lista aleatoria: ")
    lista.append(añadir)
comprobar = True
elegido = lista[r.randint(0, len(lista) - 1)]
vacio = ["_"] * len(elegido)
def ayudar(elegido, vacio):
    pal = elegido
    espaciosVacios = vacio
    indicesVacios = []
    for i in range(len(espaciosVacios)):
        if espaciosVacios[i] == "_":
            indicesVacios.append(i)

    indice = r.choice(indicesVacios)
    espaciosVacios[indice] = pal[indice]
    texto = ""
    for letra in espaciosVacios:
        texto = texto + letra + " "
    print(texto)

intentos = 3
while comprobar:
    preguntar = input(f"Adivina el nombre aleatorio, intentos restantes( {intentos} ) : ")
    if elegido == preguntar:
        print("enhorabuena has acertado")
        comprobar = False
    elif intentos > 1:
        print("has recibido una ayuda: ")
        ayudar(elegido, vacio)
        print("se te ha restado un intento")
        intentos -= 1
    elif intentos == 1:
        print("no adivinaste el nombre")
        comprobar = False

