# Тетрадь 7-1. Нейронные сети, перцептрон, MLP в sklearn

import math


def sigmoid(t):
    return 1 / (1 + math.exp(-t))


print("\n===== Пример 1.1.1. Обучение персептрона =====")


class Perceptron:
    def __init__(self, weights, alpha):
        self.weights = weights
        self.alpha = alpha

    def sign(self, t):
        if t >= 0:
            return 1
        return -1

    def predict(self, x):
        s = self.weights[0]
        for i in range(len(x)):
            s = s + self.weights[i + 1] * x[i]
        return self.sign(s)

    def fit(self, X, d, N):
        for step in range(N):
            for i in range(len(X)):
                x = X[i]
                y = self.predict(x)
                if y * d[i] < 0:
                    self.weights[0] = self.weights[0] + self.alpha * d[i]
                    for j in range(len(x)):
                        self.weights[j + 1] = self.weights[j + 1] + self.alpha * d[i] * x[j]


X = [[1, 2], [2, 1], [2, 3], [3, 1], [3, 2], [4, 1]]
d = [-1, 1, 1, 1, 1, 1]

net = Perceptron([0, 0.1, -0.1], 0.1)
print("vesa do obucheniya:", net.weights)
print("otvety do obucheniya:", [net.predict(x) for x in X])

net.fit(X, d, 20)
print("vesa posle obucheniya:", net.weights)
print("otvety posle obucheniya:", [net.predict(x) for x in X])
print("pravilno:", [net.predict(x) for x in X] == d)


print("\n===== Пример 1.1.2. Один нейрон =====")


class Neuron:
    def __init__(self, weights, c):
        self.weights = weights
        self.c = c

    def feedforward(self, x):
        s = self.c
        for i in range(len(x)):
            s = s + self.weights[i] * x[i]
        return sigmoid(s)


neuron = Neuron([0, 1], 4)
x = [2, 3]
print("x =", x)
print("summa =", x[0] * 0 + x[1] * 1 + 4)
print("vyhod =", neuron.feedforward(x))


print("\n===== Пример 1.1.3. Нейросеть 2-2-1 =====")


class OurNeuralNetwork:
    def __init__(self):
        self.w = [0, 1]
        self.b = 0

    def feedforward(self, x):
        h1 = sigmoid(x[0] * self.w[0] + x[1] * self.w[1] + self.b)
        h2 = sigmoid(x[0] * self.w[0] + x[1] * self.w[1] + self.b)
        o1 = sigmoid(h1 * self.w[0] + h2 * self.w[1] + self.b)
        return o1


network = OurNeuralNetwork()
x = [2, 3]
print("x =", x)
print("h1 =", sigmoid(3))
print("h2 =", sigmoid(3))
print("o1 =", network.feedforward(x))


print("\n===== Пример 1.1.4. Обучение нейросети =====")


class NeuralNetwork:
    def __init__(self):
        self.w1 = 0
        self.w2 = 1
        self.w3 = 0
        self.w4 = 1
        self.w5 = 0
        self.w6 = 1
        self.b1 = 0
        self.b2 = 0
        self.b3 = 0

    def feedforward(self, x):
        h1 = sigmoid(x[0] * self.w1 + x[1] * self.w2 + self.b1)
        h2 = sigmoid(x[0] * self.w3 + x[1] * self.w4 + self.b2)
        o1 = sigmoid(h1 * self.w5 + h2 * self.w6 + self.b3)
        return h1, h2, o1

    def derivative(self, t):
        return sigmoid(t) * (1 - sigmoid(t))

    def train(self, x, y, steps, speed):
        for step in range(steps):
            h1, h2, o1 = self.feedforward(x)

            # oshibka vsehoda
            error = y - o1

            # obratnoe rasprostranenie
            d_o1 = error * o1 * (1 - o1)
            d_h1 = d_o1 * self.w5 * h1 * (1 - h1)
            d_h2 = d_o1 * self.w6 * h2 * (1 - h2)

            self.w5 = self.w5 + speed * d_o1 * h1
            self.w6 = self.w6 + speed * d_o1 * h2
            self.w1 = self.w1 + speed * d_h1 * x[0]
            self.w2 = self.w2 + speed * d_h1 * x[1]
            self.w3 = self.w3 + speed * d_h2 * x[0]
            self.w4 = self.w4 + speed * d_h2 * x[1]

            self.b3 = self.b3 + speed * d_o1
            self.b1 = self.b1 + speed * d_h1
            self.b2 = self.b2 + speed * d_h2


network = NeuralNetwork()
x = [2, 3]
y = 1

print("do obucheniya:")
print("  vyhod =", network.feedforward(x)[2])
print("  oshibka =", y - network.feedforward(x)[2])

for i in range(15):
    network.train(x, y, 100, 0.1)
    if i % 5 == 4:
        print("posle", (i + 1) * 100, "shagov oshibka =", y - network.feedforward(x)[2])

print("posle obucheniya:")
print("  vyhod =", network.feedforward(x)[2])
print("  oshibka =", y - network.feedforward(x)[2])
print("  vesa =", network.w1, network.w2, network.w3, network.w4, network.w5, network.w6)


print("\n===== Задание 1. Нейросеть 3-3-1 =====")


class Network331:
    def __init__(self):
        self.w = [0.5, 0.5, 0.5]
        self.b = 0

    def feedforward(self, x):
        h1 = sigmoid(x[0] * 0.5 + x[1] * 0.5 + x[2] * 0.5 + self.b)
        h2 = sigmoid(x[0] * 0.5 + x[1] * 0.5 + x[2] * 0.5 + self.b)
        h3 = sigmoid(x[0] * 0.5 + x[1] * 0.5 + x[2] * 0.5 + self.b)
        o1 = sigmoid(h1 * 0.5 + h2 * 0.5 + h3 * 0.5 + self.b)
        return h1, h2, h3, o1


network = Network331()
x = [2, 3, 4]
h1, h2, h3, o1 = network.feedforward(x)
print("x =", x)
print("summa = 2*0.5 + 3*0.5 + 4*0.5 =", 2 * 0.5 + 3 * 0.5 + 4 * 0.5)
print("h1 = h2 = h3 =", h1, h2, h3)
print("o1 =", o1)
print("vse neyrony odinakovye, potomu chto vesa odinakovye")


print("\n===== Задание 2. Нейросеть 2-2-2 =====")


class Network222:
    def __init__(self):
        self.w = [1, 0]
        self.b = 1

    def feedforward(self, x):
        h1 = sigmoid(x[0] * self.w[0] + x[1] * self.w[1] + self.b)
        h2 = sigmoid(x[0] * self.w[0] + x[1] * self.w[1] + self.b)
        o1 = sigmoid(h1 * self.w[0] + h2 * self.w[1] + self.b)
        o2 = sigmoid(h1 * self.w[0] + h2 * self.w[1] + self.b)
        return h1, h2, o1, o2


network = Network222()
x = [2, 3]
h1, h2, o1, o2 = network.feedforward(x)
print("x =", x)
print("h1 = h2 =", h1, h2)
print("o1 = o2 =", o1, o2)
print("dva vyhoda odinakovye, potomu chto vesa odinakovye")


print("\n===== Задание 3. Другие функции активации =====")


def relu(t):
    if t > 0:
        return t
    return 0


def tanh(t):
    return (math.e ** t - math.e ** (-t)) / (math.e ** t + math.e ** (-t))


def linear(t):
    return t


def make_network(activation):
    # takaya zhe set 2-2-1, no drugaya funkciya aktivacii
    x1 = 2
    x2 = 3
    w = [0, 1]
    b = 0

    h1 = activation(x1 * w[0] + x2 * w[1] + b)
    h2 = activation(x1 * w[0] + x2 * w[1] + b)
    o1 = activation(h1 * w[0] + h2 * w[1] + b)
    return h1, h2, o1


for name, activation in [("sigmoid", sigmoid), ("relu", relu), ("tanh", tanh), ("linear", linear)]:
    h1, h2, o1 = make_network(activation)
    print(name, "-> h1 =", round(h1, 4), "h2 =", round(h2, 4), "o1 =", round(o1, 4))

print("sigmoid i tanh szhimayut vyhod v malenkiy interval")
print("relu i linear propuskayut chislo pochti kak est")


print("\n===== Пример 1.2.1. MLPClassifier на цифрах =====")

import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import confusion_matrix, accuracy_score, r2_score
from sklearn.preprocessing import StandardScaler

digits = load_digits()
print("razmer dannyh:", digits.data.shape)

X_train, X_test, y_train, y_test = train_test_split(
    digits.data, digits.target, test_size=0.2, random_state=123)

model = MLPClassifier(random_state=123)
model.fit(X_train, y_train)

pred = model.predict(X_test)
digits_accuracy = accuracy_score(y_test, pred)
print("tochnost:", digits_accuracy)
print("matrica oshibok:")
print(confusion_matrix(y_test, pred))

print("analiz atributov modeli:")
print("loss_ =", model.loss_)
print("n_iter_ =", model.n_iter_)
print("out_activation_ =", model.out_activation_)
print("skolko sloev vesov:", len(model.coefs_))
for i in range(len(model.coefs_)):
    print("  sloy", i, "vesa:", model.coefs_[i].shape, "porogi:", model.intercepts_[i].shape)


print("\n===== Пример 1.2.2. MLPRegressor на данных о жилье =====")

from sklearn.datasets import load_diabetes
from sklearn.neural_network import MLPRegressor

# v tetradi byl load_boston, no v novyh versiyah sklearn ego net,
# poetomu berem drugoy vstroennyy nabor
data = load_diabetes()
print("razmer dannyh:", data.data.shape)

X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=123)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

model = MLPRegressor(random_state=123, max_iter=2000)
model.fit(X_train, y_train)

pred = model.predict(X_test)
diabetes_r2 = model.score(X_test, y_test)
print("R2:", diabetes_r2)
print("loss_ =", model.loss_)
print("n_iter_ =", model.n_iter_)
print("out_activation_ =", model.out_activation_)
print("skolko sloev vesov:", len(model.coefs_))


print("\n===== Задание. Классификация ирисов и регрессия зарплаты =====")

import pandas as pd
# 1. klassifikaciya irisov
iris_url = "https://gist.githubusercontent.com/netj/8836201/raw/6f9306ad21398ea43cba4f7d537619d0e07d5ae3/iris.csv"
try:
    iris = pd.read_csv(iris_url)
    print("irisy zagruzheny iz interneta")
except Exception:
    print("net interneta, berem vstroennye irisy")
    from sklearn.datasets import load_iris
    iris_data = load_iris()
    iris = pd.DataFrame(iris_data.data, columns=["sepal.length", "sepal.width", "petal.length", "petal.width"])
    iris["variety"] = iris_data.target

print(iris.head())
print(iris.shape)

X = iris.iloc[:, :-1].values
y = iris.iloc[:, -1].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=123)

classifier = MLPClassifier(random_state=123, max_iter=1000)
classifier.fit(X_train, y_train)

pred = classifier.predict(X_test)
iris_accuracy = accuracy_score(y_test, pred)
print("tochnost na irisah:", iris_accuracy)
print("loss_ =", classifier.loss_)
print("n_iter_ =", classifier.n_iter_)
print("out_activation_ =", classifier.out_activation_)
for i in range(len(classifier.coefs_)):
    print("  sloy", i, "vesa:", classifier.coefs_[i].shape, "porogi:", classifier.intercepts_[i].shape)

# 2. regressiya zarplaty
salary_url = "https://raw.githubusercontent.com/AnnaShestova/salary-years-simple-linear-regression/master/Salary_Data.csv"
try:
    salary = pd.read_csv(salary_url)
    print("zarplaty zagruzheny iz interneta")
except Exception:
    print("net interneta, berem vstroennye dannye")
    salary = pd.DataFrame({
        "YearsExperience": [1.1, 1.3, 1.5, 2.0, 2.2, 2.9, 3.0, 3.2, 3.2, 3.7,
                            3.9, 4.0, 4.0, 4.1, 4.5, 4.9, 5.1, 5.3, 5.9, 6.0,
                            6.8, 7.1, 7.9, 8.2, 8.7, 9.0, 9.5, 9.6, 10.3, 10.5],
        "Salary": [39343, 46205, 37731, 43525, 39891, 56642, 60150, 54445, 64445, 57189,
                   63218, 55794, 56957, 57081, 61111, 67938, 66029, 83088, 81363, 93940,
                   91738, 98273, 101302, 113812, 109431, 105582, 116969, 112635, 122391, 121872]
    })

print(salary.head())

X = salary[["YearsExperience"]].values
y = salary["Salary"].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=123)

# privodim dannye k odinakovomu masshtabu, inache set ploho uchitsya
scaler_x = StandardScaler()
X_train = scaler_x.fit_transform(X_train)
X_test = scaler_x.transform(X_test)

scaler_y = StandardScaler()
y_train = scaler_y.fit_transform(y_train.reshape(-1, 1)).ravel()

regressor = MLPRegressor(random_state=123, max_iter=2000)
regressor.fit(X_train, y_train)

pred = scaler_y.inverse_transform(regressor.predict(X_test).reshape(-1, 1)).ravel()
salary_r2 = r2_score(y_test, pred)
print("R2 na zarplatah:", salary_r2)
print("pervye prognozy:", pred[:5])
print("pervye otvety:  ", y_test[:5])
print("loss_ =", regressor.loss_)
print("n_iter_ =", regressor.n_iter_)
print("out_activation_ =", regressor.out_activation_)
for i in range(len(regressor.coefs_)):
    print("  sloy", i, "vesa:", regressor.coefs_[i].shape, "porogi:", regressor.intercepts_[i].shape)


print("\n===== Отчет =====")
print("1. Perceptron nauchilsya delit tochki po znaku x1 - x2.")
print("2. Odin neyron s w = [0, 1] i c = 4 daet na vhode [2, 3] vyhod", round(neuron.feedforward([2, 3]), 4))
print("3. Set 2-2-1 daet 0.7216, potomu chto vse neyrony odinakovye.")
print("4. Posle obucheniya set 2-2-1 umenshaet oshibku i vyhod idet k 1.")
print("5. Seti 3-3-1 i 2-2-2 dayut odinakovye vyhody vnutri sloev: vesa-to odinakovye.")
print("6. MLPClassifier: cifry tochnost", round(digits_accuracy, 3),
      ", irisy tochnost", round(iris_accuracy, 3))
print("7. MLPRegressor: diabetes R2", round(diabetes_r2, 3), ", zarplata R2", round(salary_r2, 3))
print("8. U modeley est loss_, coefs_, intercepts_, n_iter_, out_activation_ - po nim vidno, kak oni ustroeny.")
