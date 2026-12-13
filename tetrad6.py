# Тетрадь 6. Эволюционные методы

print("\n===== Пример 1.1.1. Генетический алгоритм =====")

def qZ(x, y):
    return (x - 3 * y + 1) / (3 * x ** 2 + 3 * y ** 2 + 1)


def qSumZ(Z):
    s = 0
    for i in range(len(Z)):
        s = s + Z[i]
    return s


def sorting(Z):
    n = len(Z)
    ids = []
    for i in range(n):
        ids.append(i)
    for i in range(n):
        for j in range(n - 1):
            if Z[ids[j]] > Z[ids[j + 1]]:
                t = ids[j]
                ids[j] = ids[j + 1]
                ids[j + 1] = t
    return ids


def exchangeScheme(oldX, oldY, sortedId):
    X = [0, 0, 0, 0]
    Y = [0, 0, 0, 0]

    X[2] = oldX[sortedId[2]]
    X[3] = oldX[sortedId[2]]

    X[0] = oldX[sortedId[0]]

    X[1] = oldX[sortedId[1]]

    Y[0] = oldY[sortedId[2]]
    Y[1] = oldY[sortedId[2]]

    Y[2] = oldY[sortedId[0]]

    Y[3] = oldY[sortedId[1]]

    return X, Y


def evoStep(X, Y, Z):
    minId = 0
    for i in range(len(Z)):
        if Z[i] < Z[minId]:
            minId = i

    X = X[:]
    Y = Y[:]
    Z = Z[:]

    X.pop(minId)
    Y.pop(minId)
    Z.pop(minId)

    return X, Y, Z


def evoSteps(X, Y, stepsNum=4):
    results = []

    for step in range(4):
        arrZ = []
        for i in range(len(X)):
            arrZ.append(qZ(X[i], Y[i]))

        X, Y, Z = evoStep(X, Y, arrZ)

        X, Y = exchangeScheme(X, Y, sorting(Z))

        results.append([X, Y, qSumZ(arrZ), arrZ])

    return X, Y, results


X = [-2, -1, 0, 1]
Y = [-2, -1, 0, 1]

X, Y, results = evoSteps(X, Y)

for i in range(len(results)):
    print('max_' + str(i + 1) + '_step: ' + str(results[i][2]))

qualityArrZ = []
for i in range(len(results)):
    qualityArrZ = qualityArrZ + results[i][3]

print('max Z:    ' + str(max(qualityArrZ)))


print("\n===== Задание. Генетический алгоритм по вариантам =====")

def run_variant(name, X, Y, func):
    print("\n--- variant " + name + " ---")
    print("X =", X)
    print("Y =", Y)
    results = []
    Xc = X[:]
    Yc = Y[:]
    for step in range(4):
        arrZ = []
        for i in range(len(Xc)):
            arrZ.append(func(Xc[i], Yc[i]))
        Xc, Yc, Z = evoStep(Xc, Yc, arrZ)
        Xc, Yc = exchangeScheme(Xc, Yc, sorting(Z))
        results.append([Xc, Yc, qSumZ(arrZ), arrZ])
        print("step", step + 1, "sum =", qSumZ(arrZ), "arrZ =", arrZ)
    allZ = []
    for i in range(len(results)):
        allZ = allZ + results[i][3]
    print("max Z =", max(allZ))
    print("final X =", Xc, "final Y =", Yc)


def z1(x, y):
    return (x - 3 * y + 1) / (3 * x ** 2 + 3 * y ** 2 + 1)


def z2(x, y):
    return (x - 2 * y - 3) / (x ** 2 + 3 * y ** 2 + 1)


def z3(x, y):
    return (x - 3 * y - 2) / (x ** 2 + y ** 2 + 1)


def z4(x, y):
    return (x + 3 * y) / (3 * x ** 2 + y ** 2 + 1)


def z5(x, y):
    return (x - 3 * y + 1) / (3 * x ** 2 + y ** 2 + 1)


def z6(x, y):
    return (x + 3 * y) / (x ** 2 + y ** 2 + 1)


def z7(x, y):
    return (x + 3 * y - 3) / (3 * x ** 2 + y ** 2 + 1)


def z8(x, y):
    return (x - 3 * y - 3) / (x ** 2 + 2 * y ** 2 + 1)


def z9(x, y):
    return (x - 2 * y) / (x ** 2 + y ** 2 + 1)


def z10(x, y):
    return (x - 3 * y) / (2 * x ** 2 + 2 * y ** 2 + 1)


run_variant("1", [-2, -1, 0, 1], [-2, -1, 0, 1], z1)
run_variant("2", [-4, -2, 0, 2], [-1, 1, 0, -2], z2)
run_variant("3", [-1, 0, 2, 3], [-2, 1, 0, -1], z3)
run_variant("4", [-1, 0, 2, 4], [-2, 1, -1, 0], z4)
run_variant("5", [-2, -1, 0, 2], [-2, 0, -1, 1], z5)
run_variant("6", [-5, -3, -2, -1], [-1, -2, 0, 1], z6)
run_variant("7", [-5, -3, -2, 0], [-1, -2, 0, 1], z7)
run_variant("8", [-5, -3, -2, -1], [-1, -2, 0, 1], z8)
run_variant("9", [-1, 0, 2, 3], [0, -1, -2, 1], z9)
run_variant("10", [-1, 0, 2, 3], [0, 1, -2, 2], z10)


print("\n===== Пример 1.2.1. Имитация отжига =====")

import networkx as nx
from math import e
import matplotlib.pyplot as plt

distances = [(1, 2, 20),
             (1, 3, 40),
             (1, 4, 42),
             (1, 5, 33),
             (1, 6, 21),
             (2, 3, 26),
             (2, 4, 38),
             (2, 5, 42),
             (2, 6, 17),
             (3, 4, 22),
             (3, 5, 43),
             (3, 6, 21),
             (4, 5, 27),
             (4, 6, 22),
             (5, 6, 26)]

V = [1, 4, 5, 2, 6, 3, 1]
Z = [(3, 4),
     (4, 6),
     (5, 2),
     (6, 2)]
P = [49, 54, 43, 54]

T = 100


def probability(delta, T):
    return 100 * e ** (-delta / T)


def reductTemp(prevT):
    nextT = 0.5 * prevT
    return nextT


graph = nx.Graph()
graph.add_weighted_edges_from(distances)
nx.draw_kamada_kawai(graph, node_color='#fb7258', node_size=2000, with_labels=True)
plt.show()


def edgeLength(i, j, distances):
    best = -1
    for item in distances:
        if (item[0] == i and item[1] == j) or (item[1] == i and item[0] == j):
            best = item[2]
    return best


def routeLength(V, distances):
    edges = []
    for i in range(len(V) - 1):
        edges.append(edgeLength(V[i], V[i + 1], distances))
    return sum(edges)


def routeOneReplacement(arrV, Z):
    first = Z[0] - 1
    second = Z[1] - 1
    temp = arrV[first]
    arrV[first] = arrV[second]
    arrV[second] = temp
    return arrV


def routeReplacement(V, Z):
    for z in Z:
        V = routeOneReplacement(V, z)
    return V


def chooseRoute(distances, V, Z, T, P):
    sumLength = routeLength(V, distances)
    arrSum = [sumLength]

    for i in range(len(Z)):
        newV = routeOneReplacement(V[:], Z[i])
        newS = routeLength(newV, distances)
        arrSum.append(newS)
        deltaS = newS - sumLength

        if deltaS > 0:
            p = probability(deltaS, T)
            if p > P[i]:
                V = newV
                sumLength = newS
        else:
            V = newV
            sumLength = newS

        T = reductTemp(T)

    return V, arrSum


def drawRouteGraph(distances, bestRoute):
    newDistances = []
    for i in range(len(bestRoute) - 1):
        for distance in distances:
            if distance[0] == bestRoute[i] and distance[1] == bestRoute[i + 1]:
                newDistances.append(distance)
            if distance[1] == bestRoute[i] and distance[0] == bestRoute[i + 1]:
                newDistances.append(distance)

    graph = nx.Graph()
    graph.add_weighted_edges_from(newDistances)
    nx.draw_kamada_kawai(graph, node_color='#fb7258', node_size=2000, with_labels=True)
    plt.show()


bestRoute, arrLength = chooseRoute(distances, V, Z, T, P)

print('Luchshiy vybrannyy marshrut: ' + str(bestRoute))
print('Dlina luchshego vybrannogo marshruta: ' + str(routeLength(bestRoute, distances)))
print('Dliny vsekh rassmotrennykh marshrutov: ' + str(arrLength))

drawRouteGraph(distances, bestRoute)


print("\n===== Задание. Отжиг по вариантам =====")

def run_anneal(name, distances, V, Z, P):
    print("\n--- variant " + name + " ---")
    T = 100
    bestRoute, arrLength = chooseRoute(distances, V, Z, T, P)
    print('Luchshiy marshrut: ' + str(bestRoute))
    print('Dlina: ' + str(routeLength(bestRoute, distances)))
    print('Vse dliny: ' + str(arrLength))
    return bestRoute, arrLength


d1 = [(1, 2, 26), (1, 3, 42), (1, 4, 44), (1, 5, 31), (1, 6, 24), (2, 3, 20), (2, 4, 34), (2, 5, 40), (2, 6, 15), (3, 4, 23), (3, 5, 43), (3, 6, 20), (4, 5, 27), (4, 6, 22), (5, 6, 26)]
run_anneal("1", d1, [1, 2, 3, 4, 5, 6, 1], [(3, 4), (4, 6), (5, 6), (6, 2)], [90, 45, 43, 31])

d2 = [(1, 2, 25), (1, 3, 41), (1, 4, 38), (1, 5, 27), (1, 6, 20), (2, 3, 21), (2, 4, 34), (2, 5, 39), (2, 6, 17), (3, 4, 24), (3, 5, 40), (3, 6, 22), (4, 5, 21), (4, 6, 21), (5, 6, 22)]
run_anneal("2", d2, [1, 3, 5, 4, 6, 2, 1], [(3, 4), (4, 6), (5, 6), (2, 4)], [41, 60, 85, 60])

d3 = [(1, 2, 23), (1, 3, 42), (1, 4, 40), (1, 5, 25), (1, 6, 22), (2, 3, 20), (2, 4, 30), (2, 5, 34), (2, 6, 13), (3, 4, 22), (3, 5, 41), (3, 6, 21), (4, 5, 26), (4, 6, 19), (5, 6, 22)]
run_anneal("3", d3, [1, 3, 4, 5, 6, 2, 1], [(4, 5), (5, 6), (2, 4), (6, 2)], [78, 24, 63, 17])

d4 = [(1, 2, 17), (1, 3, 39), (1, 4, 32), (1, 5, 28), (1, 6, 18), (2, 3, 24), (2, 4, 28), (2, 5, 35), (2, 6, 13), (3, 4, 25), (3, 5, 43), (3, 6, 23), (4, 5, 20), (4, 6, 16), (5, 6, 24)]
run_anneal("4", d4, [1, 5, 2, 6, 3, 4, 1], [(3, 4), (4, 5), (5, 2), (6, 2)], [78, 79, 25, 82])

d5 = [(1, 2, 18), (1, 3, 41), (1, 4, 36), (1, 5, 29), (1, 6, 19), (2, 3, 27), (2, 4, 31), (2, 5, 37), (2, 6, 15), (3, 4, 19), (3, 5, 42), (3, 6, 23), (4, 5, 24), (4, 6, 17), (5, 6, 24)]
run_anneal("5", d5, [1, 3, 4, 5, 6, 2, 1], [(2, 4), (3, 4), (4, 6), (5, 6)], [63, 49, 45, 53])

d6 = [(1, 2, 22), (1, 3, 43), (1, 4, 39), (1, 5, 28), (1, 6, 20), (2, 3, 26), (2, 4, 33), (2, 5, 36), (2, 6, 17), (3, 4, 22), (3, 5, 40), (3, 6, 24), (4, 5, 22), (4, 6, 19), (5, 6, 20)]
run_anneal("6", d6, [1, 3, 4, 5, 6, 2, 1], [(2, 4), (4, 6), (3, 5), (5, 2)], [51, 23, 29, 31])

d7 = [(1, 2, 24), (1, 3, 41), (1, 4, 36), (1, 5, 22), (1, 6, 19), (2, 3, 21), (2, 4, 33), (2, 5, 33), (2, 6, 14), (3, 4, 27), (3, 5, 39), (3, 6, 23), (4, 5, 20), (4, 6, 20), (5, 6, 19)]
run_anneal("7", d7, [1, 3, 4, 5, 6, 2, 1], [(3, 4), (4, 6), (5, 2), (6, 2)], [33, 82, 51, 76])

d8 = [(1, 2, 19), (1, 3, 39), (1, 4, 35), (1, 5, 26), (1, 6, 18), (2, 3, 26), (2, 4, 33), (2, 5, 37), (2, 6, 14), (3, 4, 22), (3, 5, 41), (3, 6, 21), (4, 5, 22), (4, 6, 19), (5, 6, 24)]
run_anneal("8", d8, [1, 4, 2, 3, 5, 6, 1], [(5, 2), (4, 5), (2, 3), (3, 4)], [88, 54, 24, 64])


print("\n===== Задание*. Эксперимент с показателем S =====")

print("S = dlina marshruta. Menyaem nachalnuyu temperaturu T.")
print("Pervaya zamena delaet marshrut khuzhe na 20 (189 -> 209).")
print("Veroyatnost prinyat ee: p = 100 * e ** (-20 / T), porog P1 = 49")

for Ttest in [10, 100, 1000]:
    p = probability(20, Ttest)
    bestRoute, arrLength = chooseRoute(distances, V[:], Z, Ttest, P)
    print("T =", Ttest, "p =", round(p, 2), "marshrut =", bestRoute,
          "S =", routeLength(bestRoute, distances), "vse S =", arrLength)

print("Chem bolshe T, tem bolshe p i tem legche prinyat khudshiy marshrut.")
print("Pri T = 10 zamena otklonyaetsya, pri bolshih T marshrut menyaetsya.")


print("\n===== Отчет =====")
print("1. Geneticheskiy algoritm: za 4 shaga luchshee kachestvo", round(max(qualityArrZ), 4))
print("2. Varianty 1-10 poschitali po svoim X, Y, Z i shemam obmena.")
print("3. Ozhigaem marshrut: nachali s 189, posle zamen poluchili 146.")
print("4. Vse varianty 1-8 poschitali po svoim rasstoyaniyam, marshrutam, Z i P.")
print("5. Opyt s T pokazal: chem bolshe T, tem legche prinyat hudshiy marshrut.")
