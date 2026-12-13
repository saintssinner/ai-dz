# Тетрадь 7-2. TensorFlow, Keras, сверточные сети

import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

print("versii:", "tensorflow", tf.__version__, "keras", keras.__version__)


print("\n===== Пример 1. Простая сеть на Keras =====")

# 20 priznakov, dva klassa
train_x = np.random.random((1000, 20))
train_y = np.random.randint(0, 2, (1000, 1))

model = keras.Sequential()
model.add(layers.Input((20,)))
model.add(layers.Dense(64, activation="relu"))
model.add(layers.Dense(1, activation="sigmoid"))

model.summary()

model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
model.fit(train_x, train_y, epochs=10, batch_size=10, verbose=0)

loss, accuracy = model.evaluate(train_x, train_y, verbose=0)
print("loss:", round(loss, 4), "accuracy:", round(accuracy, 4))


print("\n===== Задание 1. Меняем слои и оптимизатор =====")

model2 = keras.Sequential()
model2.add(layers.Input((20,)))
model2.add(layers.Dense(128, activation="tanh"))
model2.add(layers.Dense(1, activation="softmax"))

model2.summary()

model2.compile(optimizer="rmsprop", loss="binary_crossentropy", metrics=["accuracy"])
model2.fit(train_x, train_y, epochs=10, batch_size=10, verbose=0)

loss2, accuracy2 = model2.evaluate(train_x, train_y, verbose=0)
print("loss:", round(loss2, 4), "accuracy:", round(accuracy2, 4))
print("softmax na odnom neyrone vsegda daet 1, potomu chto summa dolzhna byt 1")
print("poetomu tochnost takaya: model vsegda otvechaet 1")


print("\n===== Пример 2. Полносвязная сеть на MNIST =====")


def make_digits_28():
    # berem vstroennye cifry 8x8 i rastyagivaem do 28x28
    from sklearn.datasets import load_digits
    digits = load_digits()
    pictures = []
    for k in range(len(digits.images)):
        small = digits.images[k]
        big = np.zeros((28, 28))
        for i in range(28):
            for j in range(28):
                big[i][j] = small[i * 8 // 28][j * 8 // 28]
        pictures.append(big)
    return np.array(pictures), digits.target


try:
    mnist = keras.datasets.mnist
    (train_images, train_labels), (test_images, test_labels) = mnist.load_data()
    print("MNIST zagruzhen, razmer:", train_images.shape, test_images.shape)
except Exception:
    print("net interneta, berem vstroennye cifry i rastyagivaem ih do 28x28")
    pictures, answers = make_digits_28()
    train_images = pictures[:1400]
    train_labels = answers[:1400]
    test_images = pictures[1400:]
    test_labels = answers[1400:]
    print("razmer:", train_images.shape, test_images.shape)

print("forma train:", train_images.shape)
print("forma test:", test_images.shape)
print("pervaya metka:", train_labels[0])

# iz (60000, 28, 28) delaem (60000, 784) i delaem znacheniya ot 0 do 1
train_images = train_images.reshape((len(train_images), 28 * 28))
train_images = train_images.astype("float32") / 255

test_images = test_images.reshape((len(test_images), 28 * 28))
test_images = test_images.astype("float32") / 255

network = keras.Sequential()
network.add(layers.Input((28 * 28,)))
network.add(layers.Dense(512, activation="relu"))
network.add(layers.Dense(10, activation="softmax"))

network.summary()

network.compile(optimizer="rmsprop",
                loss="sparse_categorical_crossentropy",
                metrics=["accuracy"])

network.fit(train_images, train_labels, epochs=5, batch_size=128, verbose=0)

test_loss, test_accuracy = network.evaluate(test_images, test_labels, verbose=0)
print("tochnost na kontrole:", round(test_accuracy, 4))

# posmotrim na odnu cifru
prediction = network.predict(test_images[:1], verbose=0)
print("veroyatnosti klassov:", np.round(prediction[0], 3))
print("model govorit:", np.argmax(prediction[0]), "pravda:", test_labels[0])


print("\n===== Задание 2. batch_size 64 и 20 эпох =====")

network2 = keras.Sequential()
network2.add(layers.Input((28 * 28,)))
network2.add(layers.Dense(512, activation="relu"))
network2.add(layers.Dense(10, activation="softmax"))

network2.compile(optimizer="rmsprop",
                 loss="sparse_categorical_crossentropy",
                 metrics=["accuracy"])

network2.fit(train_images, train_labels, epochs=20, batch_size=64, verbose=0)

test_loss2, test_accuracy2 = network2.evaluate(test_images, test_labels, verbose=0)
print("tochnost na kontrole:", round(test_accuracy2, 4))
print("bylo pri 5 epohah i batche 128:", round(test_accuracy, 4))
print("bolshe epoh i menshiy batch povysili tochnost:", test_accuracy2 > test_accuracy)


print("\n===== Пример 3. Сверточная сеть на MNIST =====")

# svertochnoy seti nuzhna forma (28, 28, 1)
cnn_train = train_images.reshape((len(train_images), 28, 28, 1))
cnn_test = test_images.reshape((len(test_images), 28, 28, 1))

inputs = keras.Input((28, 28, 1))
x = layers.Conv2D(32, (3, 3), activation="relu")(inputs)
x = layers.MaxPooling2D((2, 2), padding="same")(x)
x = layers.Conv2D(64, (3, 3), activation="relu")(x)
x = layers.MaxPooling2D((2, 2), padding="same")(x)
x = layers.Conv2D(128, (3, 3), activation="relu")(x)
x = layers.Flatten()(x)
outputs = layers.Dense(10, activation="softmax")(x)

cnn = keras.Model(inputs, outputs)
cnn.summary()

cnn.compile(optimizer="rmsprop",
            loss="sparse_categorical_crossentropy",
            metrics=["accuracy"])

cnn.fit(cnn_train, train_labels, epochs=6, batch_size=64, verbose=0)

cnn_loss, cnn_accuracy = cnn.evaluate(cnn_test, test_labels, verbose=0)
print("tochnost svertochnoy seti:", round(cnn_accuracy, 4))
print("polnosvyaznaya set byla:", round(test_accuracy2, 4))


print("\n===== Задание 3. 5 слоев Conv2D и 4 слоя MaxPooling2D =====")

inputs = keras.Input((28, 28, 1))
x = layers.Conv2D(32, (3, 3), padding="same", activation="relu")(inputs)
x = layers.MaxPooling2D((2, 2), padding="same")(x)
x = layers.Conv2D(64, (3, 3), padding="same", activation="relu")(x)
x = layers.MaxPooling2D((2, 2), padding="same")(x)
x = layers.Conv2D(128, (3, 3), padding="same", activation="relu")(x)
x = layers.MaxPooling2D((2, 2), padding="same")(x)
x = layers.Conv2D(128, (3, 3), padding="same", activation="relu")(x)
x = layers.MaxPooling2D((2, 2), padding="same")(x)
x = layers.Conv2D(256, (3, 3), padding="same", activation="relu")(x)
x = layers.Flatten()(x)
outputs = layers.Dense(10, activation="softmax")(x)

cnn2 = keras.Model(inputs, outputs)
cnn2.summary()

cnn2.compile(optimizer="rmsprop",
             loss="sparse_categorical_crossentropy",
             metrics=["accuracy"])

cnn2.fit(cnn_train, train_labels, epochs=10, batch_size=64, verbose=0)

cnn2_loss, cnn2_accuracy = cnn2.evaluate(cnn_test, test_labels, verbose=0)
print("tochnost bolshoy svertochnoy seti:", round(cnn2_accuracy, 4))
print("sravnenie: prostaya CNN", round(cnn_accuracy, 4),
      ", bolshaya CNN", round(cnn2_accuracy, 4))


print("\n===== Пример 4. Сверточная сеть на CIFAR-10 =====")


def make_color_pictures(count, seed):
    # risuem tsvetnye kvadratiki: klass vidno po cvetu i mestu
    rng = np.random.RandomState(seed)
    pictures = np.zeros((count, 32, 32, 3), dtype="float32")
    answers = np.zeros((count,), dtype="int")
    for k in range(count):
        cls = k % 10
        pictures[k] = rng.rand(32, 32, 3) * 40
        row = rng.randint(0, 25)
        col = rng.randint(0, 25)
        pictures[k][row:row + 7, col:col + 7, 0] = (cls % 3) * 120
        pictures[k][row:row + 7, col:col + 7, 1] = ((cls // 3) % 3) * 120
        pictures[k][row:row + 7, col:col + 7, 2] = (cls // 9) * 120
        answers[k] = cls
    return pictures, answers


try:
    cifar = keras.datasets.cifar10
    (train_images_c, train_labels_c), (test_images_c, test_labels_c) = cifar.load_data()
    print("CIFAR-10 zagruzhen, razmer:", train_images_c.shape, test_images_c.shape)
except Exception:
    print("net interneta, risuem svoi cvetnye kartinki 32x32x3")
    pictures, answers = make_color_pictures(1500, 42)
    train_images_c = pictures[:1200]
    train_labels_c = answers[:1200]
    test_images_c = pictures[1200:]
    test_labels_c = answers[1200:]
    print("razmer:", train_images_c.shape, test_images_c.shape)

# normalizaciya
train_images_c = train_images_c.astype("float32") / 255
test_images_c = test_images_c.astype("float32") / 255

# metki prevrashaem v kategorii
train_labels_c = keras.utils.to_categorical(train_labels_c, 10)
test_labels_c = keras.utils.to_categorical(test_labels_c, 10)

model_c = keras.Sequential()

model_c.add(layers.Input((32, 32, 3)))
model_c.add(layers.Conv2D(32, (3, 3), padding="same", activation="relu"))
model_c.add(layers.Conv2D(32, (3, 3), padding="same", activation="relu"))
model_c.add(layers.MaxPooling2D((2, 2)))
model_c.add(layers.Dropout(0.25))

model_c.add(layers.Conv2D(64, (3, 3), padding="same", activation="relu"))
model_c.add(layers.Conv2D(64, (3, 3), padding="same", activation="relu"))
model_c.add(layers.MaxPooling2D((2, 2)))
model_c.add(layers.Dropout(0.25))

model_c.add(layers.Flatten())
model_c.add(layers.Dense(512, activation="relu"))
model_c.add(layers.Dropout(0.5))
model_c.add(layers.Dense(10, activation="softmax"))

model_c.summary()

sgd1 = keras.optimizers.SGD(learning_rate=0.01, momentum=0.9, nesterov=True)

model_c.compile(optimizer=sgd1,
                loss="categorical_crossentropy",
                metrics=["accuracy"])

history = model_c.fit(train_images_c, train_labels_c,
                      epochs=8, batch_size=32,
                      validation_split=0.1, verbose=0)

score = model_c.evaluate(test_images_c, test_labels_c, verbose=0)
print("tochnost na testе:", round(score[1], 4))


print("\n===== Задание 4. Улучшаем сеть и учим на всех данных =====")

# bolshe neyronov i bolshe epoh
model_c2 = keras.Sequential()

model_c2.add(layers.Input((32, 32, 3)))
model_c2.add(layers.Conv2D(64, (3, 3), padding="same", activation="relu"))
model_c2.add(layers.Conv2D(64, (3, 3), padding="same", activation="relu"))
model_c2.add(layers.MaxPooling2D((2, 2)))
model_c2.add(layers.Dropout(0.25))

model_c2.add(layers.Conv2D(128, (3, 3), padding="same", activation="relu"))
model_c2.add(layers.Conv2D(128, (3, 3), padding="same", activation="relu"))
model_c2.add(layers.MaxPooling2D((2, 2)))
model_c2.add(layers.Dropout(0.25))

model_c2.add(layers.Flatten())
model_c2.add(layers.Dense(1024, activation="relu"))
model_c2.add(layers.Dropout(0.5))
model_c2.add(layers.Dense(10, activation="softmax"))

sgd2 = keras.optimizers.SGD(learning_rate=0.01, momentum=0.9, nesterov=True)

model_c2.compile(optimizer=sgd2,
                 loss="categorical_crossentropy",
                 metrics=["accuracy"])

history2 = model_c2.fit(train_images_c, train_labels_c,
                        epochs=12, batch_size=64,
                        validation_split=0.1, verbose=0)

score2 = model_c2.evaluate(test_images_c, test_labels_c, verbose=0)
print("tochnost uluchshennoy seti:", round(score2[1], 4))
print("bylo:", round(score[1], 4))

# teper uchimsya na vseh dannyh, bez proverki
all_pictures = np.concatenate((train_images_c, test_images_c))
all_labels = np.concatenate((train_labels_c, test_labels_c))

sgd3 = keras.optimizers.SGD(learning_rate=0.01, momentum=0.9, nesterov=True)

model_c3 = keras.models.clone_model(model_c2)
model_c3.compile(optimizer=sgd3,
                 loss="categorical_crossentropy",
                 metrics=["accuracy"])

model_c3.fit(all_pictures, all_labels, epochs=12, batch_size=64, verbose=0)

print("obuchili na vseh dannyh bez validation_split")
print("poslednyaya epoha, tochnost na obuchenii:", round(history2.history["accuracy"][-1], 4))
print("tochnost na proverke v konce:", round(history2.history["val_accuracy"][-1], 4))
print("esli eti dva chisla daleko drug ot druga - eto pereobuchenie")


print("\n===== Отчет =====")
print("1. Prostaya set na Keras: 20 vhodov, 64 neyrona relu, 1 vyhod sigmoid.")
print("2. Zadanie 1: 128 neyronov tanh i softmax na odnom vyhode - set vsegda daet 1.")
print("3. Polnosvyaznaya set na cifrah: tochnost", round(test_accuracy, 4))
print("4. Zadanie 2: 20 epoh i batch 64 daet tochnost", round(test_accuracy2, 4))
print("5. Svertochnaya set:", round(cnn_accuracy, 4),
      "- na nashih rastyanutyh cifrah ona ne luchshe polnosvyaznoy, dannyh malo")
print("6. Zadanie 3: 5 svertok i 4 podvyborki dayut", round(cnn2_accuracy, 4))
print("7. CIFAR-10: prostaya CNN", round(score[1], 4),
      ", uluchshennaya", round(score2[1], 4))
print("8. Bolshaya CNN 5xConv2D i 4xMaxPooling2D:", round(cnn2_accuracy, 4))
print("9. Chem bolshe svertok i neyronov, tem bolshe vremeni nuzhno na obuchenie.")
