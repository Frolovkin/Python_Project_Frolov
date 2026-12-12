# Найти точку с минимальной суммой расстояний до остальных точек.
import math
n = int(input('Введи количество точек: '))
x = []
y = []
i = 0
while i < n:
    while True:
        try:
            x.append(float(input('Введи координату X: ')))
            y.append(float(input('Введи координату Y: ')))
            break
        except ValueError:
            print('Ошибка! Введи число')
    i += 1
print('Список X:', x)
print('Список Y:', y)
s_min = 0
k = 0
i = 0
while i < n:
    s = 0
    j = 0
    while j < n:
        if i != j:
            r = math.sqrt((x[i] - x[j]) ** 2 + (y[i] - y[j]) ** 2)
            s += r
        j += 1
    if i == 0 or s < s_min:
        s_min = s
        k = i
        i += 1
print('Искомая точка:')
print('X:', x[k])
print('Y:', y[k])
print('Минимальная сумма расстояний:', round(s_min, 2))