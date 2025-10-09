#Dibujar una matriz cuadrada con el tamaño definido por el usuario y que pinte de unos la diagonal inversa
lista = []
tamaño = int(input("De que tamaño quieres tu matriz?: "))
for i in range(tamaño):
    lista.append([])
    for j in range(tamaño):
        if lista[i] + lista[j] == 4:
            lista[i] = 1
            print()
def ImprimirMatriz(matriz):
    for elemento in matriz :
        print(elemento)
