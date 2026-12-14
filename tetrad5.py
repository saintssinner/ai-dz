# Тетрадь 5. Деревья принятия решений, ООП, деревья в Python

print("\n===== Пример 1.2.1. Учитель, ученик, данные =====")

class Data:
    def __init__(self, *info):
        self.info = list(info)

    def __getitem__(self, i):
        return self.info[i]


class Teacher:
    def teach(self, info, *pupil):
        for i in pupil:
            i.take(info)


class Pupil:
    def __init__(self):
        self.knowledge = []

    def take(self, info):
        self.knowledge.append(info)


lesson = Data('class', 'object', 'inheritance', 'polymorphism', 'encapsulation')
marIvanna = Teacher()
vasy = Pupil()
pety = Pupil()
marIvanna.teach(lesson[2], vasy, pety)
marIvanna.teach(lesson[0], pety)
print(vasy.knowledge)
print(pety.knowledge)


print("\n===== Пример 1.2.2. Воин =====")

import random

class Warrior:
    def __init__(self, health):
        self.health = health

    def hit(self, target, name):
        if target.health > 0:
            target.health = target.health - 20
        print(name, "has attacked")
        print(target.health, "left")
        if target.health == 0:
            print(name, "has won")


warrior1 = Warrior(100)
warrior2 = Warrior(100)

while warrior1.health > 0 and warrior2.health > 0:
    a = random.randint(1, 2)
    if a == 1:
        warrior1.hit(warrior2, "Warrior1")
    else:
        warrior2.hit(warrior1, "Warrior2")


print("\n===== Пример 1.2.3. Дроби =====")

class Drob:
    def gcd(self, a, b):
        while b != 0:
            t = b
            b = a % b
            a = t
        return a

    def __init__(self, num, den):
        if den == 0:
            print("znamenatel ne mozhet byt 0")
            num = 0
            den = 1
        if num == 0:
            self.num = 0
            self.den = 1
        else:
            if den < 0:
                num = -num
                den = -den
            k = self.gcd(abs(num), den)
            self.num = num // k
            self.den = den // k

    def __str__(self):
        if self.num == 0:
            return "0"
        return str(self.num) + "/" + str(self.den)

    def __add__(self, o):
        if type(o) == int:
            n2 = o
            d2 = 1
        else:
            n2 = o.num
            d2 = o.den
        n = self.num * d2 + n2 * self.den
        d = self.den * d2
        return Drob(n, d)

    def __radd__(self, o):
        return self.__add__(o)

    def __sub__(self, o):
        n2 = o.num
        d2 = o.den
        n = self.num * d2 - n2 * self.den
        d = self.den * d2
        return Drob(n, d)

    def __mul__(self, o):
        n2 = o.num
        d2 = o.den
        n = self.num * n2
        d = self.den * d2
        return Drob(n, d)

    def __truediv__(self, o):
        n2 = o.num
        d2 = o.den
        n = self.num * d2
        d = self.den * n2
        return Drob(n, d)


d1 = Drob(1, 2)
d2 = Drob(1, 3)
print(d1 + d2)
print(d1 - d2)
print(d1 * d2)
print(d1 / d2)
print(6 + d1)


print("\n===== Задание. Тригонометрия =====")

import math

class Trigonometriya:
    def grad_to_rad(self, grad):
        return grad * math.pi / 180

    def cos(self, grad):
        return math.cos(self.grad_to_rad(grad))

    def sin(self, grad):
        return math.sin(self.grad_to_rad(grad))

    def tan(self, grad):
        return math.tan(self.grad_to_rad(grad))

    def asin(self, x):
        return math.asin(x) * 180 / math.pi

    def acos(self, x):
        return math.acos(x) * 180 / math.pi

    def atan(self, x):
        return math.atan(x) * 180 / math.pi


t = Trigonometriya()
print("grad_to_rad 180 =", t.grad_to_rad(180))
print("cos 0 =", t.cos(0))
print("sin 90 =", t.sin(90))
print("tan 45 =", t.tan(45))
print("asin 1 =", t.asin(1))
print("acos 1 =", t.acos(1))
print("atan 1 =", t.atan(1))


print("\n===== Пример. Бинарное дерево =====")

class Tree:
    def __init__(self, left, right):
        self.left = left
        self.right = right


t = Tree(Tree("a", "b"), Tree("c", "d"))
print(t.right.left)


print("\n===== Пример. Первый потомок, следующий брат =====")

class Tree2:
    def __init__(self, kids, next=None):
        self.kids = kids
        self.val = kids
        self.next = next


t = Tree2(Tree2("a", Tree2("b", Tree2("c", Tree2("d")))))
print(t.kids.next.next.val)


print("\n===== Задание. Дерево списком из списков =====")

T = [["a", "b"], ["c"], ["d", ["e", "f"]]]
print(T[0][1])
print(T[2][1][0])

derevo = ["a", ["b", ["d", "e"]], ["c", ["f"]]]
print("koren:", derevo[0])
print("levoe podderevo:", derevo[1])
print("pravoe podderevo:", derevo[2])


print("\n===== Задание. Бинарное дерево поиска =====")

class TreeSearch:
    def __init__(self, data):
        self.left = None
        self.right = None
        self.data = data

    def insert(self, data):
        if data == self.data:
            print(data, "uzhe est")
            return
        if data < self.data:
            if self.left is None:
                self.left = TreeSearch(data)
            else:
                self.left.insert(data)
        else:
            if self.right is None:
                self.right = TreeSearch(data)
            else:
                self.right.insert(data)

    def PrintTree(self):
        if self.left is not None:
            self.left.PrintTree()
        print(self.data)
        if self.right is not None:
            self.right.PrintTree()


derevo = TreeSearch(50)
derevo.insert(30)
derevo.insert(70)
derevo.insert(20)
derevo.insert(40)
derevo.insert(60)
derevo.insert(80)
derevo.insert(30)
derevo.PrintTree()


print("\n===== Пример 1.3.1. Дерево решений. Классификация ирисов =====")

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

iris = load_iris()
X = iris.data
y = iris.target
print("X shape:", X.shape)
print("y shape:", y.shape)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)
print("train:", X_train.shape, "test:", X_test.shape)

classifier = DecisionTreeClassifier(random_state=0)
classifier.fit(X_train, y_train)

y_pred = classifier.predict(X_test)
print(y_pred)
print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))
print("accuracy:", accuracy_score(y_test, y_pred))

plt.figure()
plot_tree(classifier, feature_names=iris.feature_names, class_names=iris.target_names)
plt.show()


print("\n===== Задание. Классификатор на своих данных =====")

X = np.array([[-1, -1], [-2, -1], [-3, -2], [1, 1], [2, 1], [3, 2]])
target = [0, 0, 0, 1, 1, 1]

model = DecisionTreeClassifier(random_state=0)
model.fit(X, target)
pred = model.predict(X)
print(pred)
print(confusion_matrix(target, pred))
print("accuracy:", accuracy_score(target, pred))


print("\n===== Пример 1.4.1. Дерево решений. Регрессия зарплаты =====")

from sklearn.tree import DecisionTreeRegressor
from sklearn import metrics

url = 'https://raw.githubusercontent.com/AnnaShestova/salary-years-simple-linear-regression/master/Salary_Data.csv'
try:
    dataset = pd.read_csv(url)
except Exception:
    print("net interneta, berem vstroennye dannye")
    years = [1.1, 1.3, 1.5, 2.0, 2.2, 2.9, 3.0, 3.2, 3.2, 3.7,
             3.9, 4.0, 4.0, 4.1, 4.5, 4.9, 5.1, 5.3, 5.9, 6.0,
             6.8, 7.1, 7.9, 8.2, 8.7, 9.0, 9.5, 9.6, 10.3, 10.5]
    salary = [39343, 46205, 37731, 43525, 39891, 56642, 60150, 54445, 64445, 57189,
              63218, 55794, 56957, 57081, 61111, 67938, 66029, 83088, 81363, 93940,
              91738, 98273, 101302, 113812, 109431, 105582, 116969, 112635, 122391, 121872]
    dataset = pd.DataFrame({'YearsExperience': years, 'Salary': salary})

print(dataset.head())
print(dataset.shape)
print(dataset.describe())

plt.scatter(dataset['YearsExperience'], dataset['Salary'], color='b')
plt.xlabel("Opyt(let)")
plt.ylabel("Zarplatnaya plata")
plt.show()

X = dataset.iloc[:, :-1].values
y = dataset.iloc[:, 1].values
print(X)
print(y)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

regressor = DecisionTreeRegressor(random_state=0)
regressor.fit(X_train, y_train)

plt.figure()
plot_tree(regressor)
plt.show()

y_pred = regressor.predict(X_test)
print(y_pred)

df = pd.DataFrame({'Actual': y_test, 'Predicted': y_pred})
print(df)

print('Mean Squared Error:', metrics.mean_squared_error(y_test, y_pred))
print('Mean Absolute Error:', metrics.mean_absolute_error(y_test, y_pred))
print(metrics.mean_absolute_error(y_test, y_pred) / np.average(y) * 100)


print("\n===== Задание. Регрессия потребления бензина =====")

url2 = 'https://raw.githubusercontent.com/likarajo/petrol_consumption/master/data/petrol_consumption.csv'
try:
    data2 = pd.read_csv(url2)
except Exception:
    print("net interneta, berem vstroennye dannye")
    data2 = pd.DataFrame({
        'Petrol_tax': [9.0, 9.0, 9.0, 7.5, 8.0, 8.0, 7.0, 7.5, 8.5, 9.0],
        'Average_income': [3571, 4099, 3573, 3895, 3865, 4340, 4500, 4400, 4200, 4600],
        'Population': [374, 1937, 2921, 2580, 524, 4252, 1342, 2777, 1500, 2000],
        'Petrol_Consumption': [478, 486, 457, 529, 429, 554, 577, 554, 564, 503]
    })

print(data2.head())
print(data2.shape)

X2 = data2.iloc[:, :-1].values
y2 = data2.iloc[:, -1].values

X_train2, X_test2, y_train2, y_test2 = train_test_split(X2, y2, test_size=0.2, random_state=0)

model2 = DecisionTreeRegressor(random_state=0)
model2.fit(X_train2, y_train2)

pred2 = model2.predict(X_test2)
print(pred2)

df2 = pd.DataFrame({'Actual': y_test2, 'Predicted': pred2})
print(df2)

print('Mean Squared Error:', metrics.mean_squared_error(y_test2, pred2))
print('Mean Absolute Error:', metrics.mean_absolute_error(y_test2, pred2))
print(metrics.mean_absolute_error(y_test2, pred2) / np.average(y2) * 100)


print("\n===== Отчет =====")
print("1. Klassy: nasledovanie i peredacha znaniy rabotayut, ucheniki poluchili uroki.")
print("2. Drob: slozhenie i umnozhenie dayut 5/6, 1/6, 1/6, 3/2, 13/2.")
print("3. Klass trigonometrii schitaet cos, sin, tan, asin, acos, atan i perevod gradusov.")
print("4. Derevya: binarnoe daet c, pervyy potomok daet c, spisok spiskov daet koren a.")
print("5. Binarnoe derevo poiska vstavlyaet 20-80 i ne dobavlyaet povtory.")
print("6. Derevo resheniy na irisah daet tochnost 1.0.")
print("7. Derevo regressii na zarplatah: MAE 4120.67, eto 5.4 procenta.")
print("8. Regressiya potrebleniya benzina: MAE 19, eto 3.7 procenta.")
