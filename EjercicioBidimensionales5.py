import random as r
"""Programa un juego de búsqueda de un tesoro. Contaremos con una matriz de 4x5, tendremos un tesoro y una mina. El juego termina cuando
pisas la mina (pierdes) o cuando encuentras el tesoro (ganas). El menú de juego tendrá el siguiente aspecto:
1)¡Busca el tesoro!
3|
2|
1|
0|
  ----------
   0 1 2 3 4


"""

matriz = []

for i in range(3):
    matriz.append([])
    for j in range(4):
        matriz[i].append(1)

def introducirBomba(matriz):
    bombaX = r.randint(0,len(matriz[i])-1)
    bombaY = r.randint(0,len(matriz)-1)
    matriz[bombaY][bombaX] = 5
    return bombaX,bombaY
def introducirTesoro(matriz):
    tesoroX = r.randint(0,len(matriz[i])-1)
    tesoroY = r.randint(0,len(matriz)-1)
    matriz[tesoroY][tesoroX] = 4
    return tesoroX,tesoroY
def imprimirMatriz(matriz):
    for indice in matriz:
        print(indice)
tesoroX,tesoroY = introducirTesoro(matriz)
bombaX,bombaY = introducirBomba(matriz)
while tesoroX == bombaX or tesoroY == bombaY:
    tesoroX = r.randint(0, len(matriz) - 1)
    tesoroY = r.randint(0, len(matriz[0]) - 1)
introducirPosicionX = int(input("Introduce en que posicion de fila quieres entrar : "))
introducirPosicionY = int(input("Introduce en que posicion de columna quieres entrar : "))
def elegirSitio(matriz1,matriz2):
    print("Introduce las cordenadas donde quieres cavar: ")
    cordsSitio = (int(input("X: ")), int(input("Y: ")))
    matriz1[cordsSitio[1]][cordsSitio[0]] = "X"
    matriz2[cordsSitio[1]][cordsSitio[0]] = "X"
    return cordsSitio
