import copy
import random as r

def dibujarMapa(m):
    y = len(m)-1
    for i in range(len(m)-1, -1, -1):
        print(f"{y}: {m[i]}")
        y-=1

    texto = ""
    for i in range(len(m[0])):
        texto += f"     {i}"
    print(texto)

def generarItems(m):
    mina = "💣"
    tesoro = "🍟"
    coordsMina = (r.randint(0,len(mapa[0])-1), r.randint(0,len(mapa)-1))
    coordsTesoro = coordsMina
    while coordsMina == coordsTesoro:
        coordsTesoro = (r.randint(0,len(mapa[0])-1), r.randint(0,len(mapa)-1))
    m[coordsMina[1]][coordsMina[0]] = mina
    m[coordsTesoro[1]][coordsTesoro[0]] = tesoro
    return coordsMina, coordsTesoro

def cavar(m, m2):
    print("Introduce las coordenadas donde quieres cavar:")
    coords = (int(input("X: ")), int(input("Y: ")))
    m[coords[1]][coords[0]] = "⛏️"
    m2[coords[1]][coords[0]] = "⛏️"
    return coords

def generarMapa(x,y):
    m = []
    for i in range(y):
        m.append([])
        for j in range(x):
            m[i].append("  ")
    return m

mapa = generarMapa(45,50)
mapaVacio = copy.deepcopy(mapa)

dibujarMapa(mapaVacio)
coordsMina, coordsTesoro = generarItems(mapa)

fin = False
print(f"coordsMina: {coordsMina}")
print(f"coordsTesoro: {coordsTesoro}")

while not fin:
    coordsCavar = cavar(mapaVacio, mapa)
    if coordsCavar == coordsTesoro:
        print("Has ganado!")
        dibujarMapa(mapa)
        fin = True
    elif coordsCavar == coordsMina:
        print("Has perdido!")
        dibujarMapa(mapa)
        fin = True
    else:
        dibujarMapa(mapaVacio)
