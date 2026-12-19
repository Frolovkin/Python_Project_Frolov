# Найти точку с минимальной суммой расстояний до остальных точек.
from random import randint
from math import sqrt
n = int(input('Введи количество точек: '))
x = []
y = []
i = 0
while i < n:
    x.append(randint(-10, 10))
    y.append(randint(-10, 10))
    i += 1
print('Координаты точек:')
i = 0
while i < n:
    print('Точка:', x[i], y[i])
    i += 1
min_sum = 0
best = 0
i = 0
while i < n:
    s = 0
    j = 0
while j < n:
    if i != j:
        r = sqrt((x[i] - x[j]) ** 2 + (y[i] - y[j]) ** 2)
        s += r
    j += 1
if i == 0 or s < min_sum:
    min_sum = s
    best = i
i += 1
print('Искомая точка:', x[best], y[best])
print('Минимальная сумма расстояний:', round(min_sum, 2))
