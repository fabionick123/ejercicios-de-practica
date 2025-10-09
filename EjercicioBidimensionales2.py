#Llenar una matriz cuadrada 4x4 de números aleatorios del 0 al 9 y mostrar la suma de sus filas y sus columnos
import random as r

lista = []
def generarMatrizAleatoria():
    for i in range(4):
        lista.append([])

        for j in range(4):
            numeroAleatorio = r.randint(0, 9)
            lista[i].append(numeroAleatorio)
def imprimirMatriz(matriz):
    for elemento in matriz:
        print(elemento)
generarMatrizAleatoria()
imprimirMatriz(lista)