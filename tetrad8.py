# Тетрадь 8. Кластеризация: k-средних и иерархическая

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans


print("\n===== Пример. K-средних на сгенерированных данных =====")

# 300 tochek, 4 kuchki, po 2 priznaka
points, true_labels = make_blobs(n_samples=300, centers=4, cluster_std=0.60, random_state=0)
print("razmer dannyh:", points.shape)
print("pervye tochki:")
print(points[:5])

plt.figure()
plt.scatter(points[:, 0], points[:, 1], s=50)
plt.title("ishodnye dannye")
plt.show()

model = KMeans(n_clusters=4, random_state=0)
model.fit(points)

labels = model.predict(points)
print("nomera klasterov pervyh tochek:", labels[:20])
print("centry klasterov:")
print(model.cluster_centers_)

plt.figure()
plt.scatter(points[:, 0], points[:, 1], c=labels, s=50)
plt.scatter(model.cluster_centers_[:, 0], model.cluster_centers_[:, 1],
            c="red", s=200, marker="x")
plt.title("k-srednih, 4 klastera")
plt.show()


print("\n===== Пример 1.1.1. K-средних на цифрах =====")

from sklearn.datasets import load_digits

digits = load_digits()
print("razmer dannyh:", digits.data.shape)

model = KMeans(n_clusters=10, random_state=0)
model.fit(digits.data)

print("centry klasterov:", model.cluster_centers_.shape)

# posmotrim, kak vyglyadyat centry
figure, axes = plt.subplots(2, 5, figsize=(8, 3))
for i in range(10):
    picture = model.cluster_centers_[i].reshape(8, 8)
    axes[i // 5][i % 5].imshow(picture)
    axes[i // 5][i % 5].set_title("klaster " + str(i))
    axes[i // 5][i % 5].axis("off")
plt.show()

# na kakie klastery model delit cifry
labels = model.predict(digits.data)
print("pervye 30 nomerov klasterov:", labels[:30])
print("pravilnye cifry:            ", digits.target[:30])


print("\n===== Задание. K-средних на своих данных =====")

X = np.array([[5, 3],
              [10, 15],
              [15, 12],
              [24, 10],
              [30, 45],
              [85, 70],
              [71, 80],
              [60, 78],
              [55, 52],
              [80, 91]])

print("dannye:")
print(X)

for k in [2, 3, 4, 5]:
    model = KMeans(n_clusters=k, random_state=0, n_init=10)
    model.fit(X)
    labels = model.predict(X)
    print("\nklasterov:", k)
    print("  nomera klasterov:", labels)
    print("  centry:")
    for center in model.cluster_centers_:
        print("   ", np.round(center, 2))

    plt.figure()
    plt.scatter(X[:, 0], X[:, 1], c=labels, s=80)
    plt.scatter(model.cluster_centers_[:, 0], model.cluster_centers_[:, 1],
                c="red", s=200, marker="x")
    plt.title("k-srednih, klasterov " + str(k))
    plt.show()

print("\nvidno, chto 3 klastera podhodyat luchshe vsego:")
print("tochki delitsya na levye nizhnie, srednie i pravye verhnie")


print("\n===== Задание. K-средних на ирисах =====")

from sklearn.datasets import load_iris

iris = load_iris()
print("razmer dannyh:", iris.data.shape)
print("nastoyashie sorta:", iris.target)

for k in [2, 3, 4]:
    model = KMeans(n_clusters=k, random_state=0, n_init=10)
    model.fit(iris.data)
    labels = model.predict(iris.data)
    print("\nklasterov:", k, "pervye 30 nomerov:", labels[:30])
    print("nastoyashie pervye 30:      ", iris.target[:30])
    print("skolko tochek v kazhdom klasere:", np.bincount(labels))

print("\npri 3 klasterah razbienie pochti sovpadaet s sortami irisov")


print("\n===== Пример 1.1.2. Дендрограмма =====")

from scipy.cluster.hierarchy import dendrogram, linkage
from sklearn.cluster import AgglomerativeClustering

X2 = np.array([[7, 8],
               [12, 20],
               [17, 19],
               [26, 15],
               [32, 37],
               [87, 75],
               [73, 85],
               [62, 80],
               [73, 60],
               [87, 96]])

print("dannye:")
print(X2)

plt.figure()
plt.scatter(X2[:, 0], X2[:, 1], s=80)
plt.title("ishodnye tochki")
plt.show()

# "single" - rasstoyanie mezhdu samymi blizkimi tochkami klasterov
distance = linkage(X2, "single")
print("tablica obektov:")
print(np.round(distance, 2))

plt.figure(figsize=(10, 5))
dendrogram(distance)
plt.title("dendrogramma")
plt.show()

model = AgglomerativeClustering(n_clusters=2, metric="euclidean", linkage="single")
labels = model.fit_predict(X2)
print("nomera klasterov:", labels)

plt.figure()
plt.scatter(X2[:, 0], X2[:, 1], c=labels, s=80)
plt.title("ierarhicheskaya klasterizaciya, 2 klastera")
plt.show()

# teper sposob ward
model2 = AgglomerativeClustering(n_clusters=2, linkage="ward")
labels2 = model2.fit_predict(X2)
print("klastery sposobom ward:", labels2)
print("oba sposoba delit dannye na levuyu i pravuyu gruppu")


print("\n===== Пример. Иерархическая кластеризация клиентов магазина =====")

import pandas as pd

mall_url = "https://raw.githubusercontent.com/lucko515/clustering-python/master/Customer%20in%20Mall%20clusterng/Mall_Customers.csv"
try:
    clients = pd.read_csv(mall_url)
    print("dannye zagruzheny iz interneta")
except Exception:
    print("net interneta, delaem pohozhiy nabor sami")
    rng = np.random.RandomState(0)
    incomes = rng.randint(15, 137, 200)
    spending = rng.randint(1, 100, 200)
    clients = pd.DataFrame({"Annual Income (k$)": incomes, "Spending Score (1-100)": spending})

print(clients.head())
print("razmer dannyh:", clients.shape)

# bberem tolko dva stolbca: dohod i raskhody
data = clients.iloc[:, -2:].values
print("dva priznaka:")
print(data[:5])

plt.figure()
plt.scatter(data[:, 0], data[:, 1], s=40)
plt.xlabel("godovoy dohod")
plt.ylabel("ocenka rashodov")
plt.title("klienty")
plt.show()

distance = linkage(data, "ward")

plt.figure(figsize=(15, 6))
dendrogram(distance)
plt.title("dendrogramma klientov")
plt.xlabel("klienty")
plt.ylabel("rasstoyanie")
plt.show()

model = AgglomerativeClustering(n_clusters=5, linkage="ward")
labels = model.fit_predict(data)
print("nomera klasterov pervyh 30 klientov:", labels[:30])
print("skolko v kazhdom klasere:", np.bincount(labels))

plt.figure()
plt.scatter(data[:, 0], data[:, 1], c=labels, s=40)
plt.title("5 klasterov klientov")
plt.show()


print("\n===== Задание. Иерархическая кластеризация ирисов =====")

# berem dva priznaka: dlina i shirina lepestka
iris_two = iris.data[:, 2:4]
print("dva priznaka (lepestok), pervye 5 strok:")
print(iris_two[:5])

distance = linkage(iris_two, "ward")

plt.figure(figsize=(15, 6))
dendrogram(distance)
plt.title("dendrogramma irisov")
plt.show()

model = AgglomerativeClustering(n_clusters=3, linkage="ward")
labels = model.fit_predict(iris_two)

print("nomera klasterov pervye 30:", labels[:30])
print("nastoyashie sorta pervye 30:", iris.target[:30])
print("skolko v kazhdom klasere:", np.bincount(labels))

plt.figure()
plt.scatter(iris_two[:, 0], iris_two[:, 1], c=labels, s=60)
plt.xlabel("dlina lepestka")
plt.ylabel("shirina lepestka")
plt.title("3 klastera irisov")
plt.show()

print("setosa otdelyaetsya srazu, dva drugih sorta chasto meshayutsya")


print("\n===== Отчет =====")
print("1. K-means na sgenerirovannyh dannyh nashli 4 kuchki tochek.")
print("2. K-means na cifrah delit izobrazheniya na 10 pohozhih grupp.")
print("3. Zadanie so svoimi dannymi: 3 klastera - samoe ponyatnoe delenie.")
print("4. K-means na irisah pri 3 klasterah pochti sovpadaet s sortami.")
print("5. Dendrogramma pokazyvaet, na kakom rasstoyanii tochki obedinyayutsya.")
print("6. Ierarhicheskaya klasterizaciya klientov daet 5 grupp po dohodu i rashodam.")
print("7. Ierarhicheskaya klasterizaciya irisov po dvum priznakam daet 3 gruppy.")
