"""
Практическая работа №3, задание 2
Вариант 26: x^2 - 3*e^(-2x) = 0
"""

import math

# Функция для 26 варианта
def f(x):
    return x**2 - 3 * math.exp(-2 * x)

# Производная функции
def df(x):
    return 2 * x + 6 * math.exp(-2 * x)

# МЕТОД ПОЛОВИННОГО ДЕЛЕНИЯ
def polovinnoe_delenie(a, b, eps):
    print("\n--- МЕТОД ПОЛОВИННОГО ДЕЛЕНИЯ ---")
    n = 0
    while (b - a) > eps:
        c = (a + b) / 2
        print(f"Шаг {n}: a={a:.4f}, b={b:.4f}, c={c:.4f}, f(c)={f(c):.4f}")
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
        n += 1
    c = (a + b) / 2
    print(f"Корень: x = {c:.4f}, итераций: {n}")
    return c, n

# МЕТОД НЬЮТОНА
def newton(x0, eps):
    print("\n--- МЕТОД НЬЮТОНА ---")
    n = 0
    x = x0
    while True:
        x_new = x - f(x) / df(x)
        print(f"Шаг {n}: x={x:.4f}, f(x)={f(x):.4f}, x_new={x_new:.4f}")
        if abs(x_new - x) < eps:
            break
        x = x_new
        n += 1
    print(f"Корень: x = {x_new:.4f}, итераций: {n+1}")
    return x_new, n+1

# ГЛАВНАЯ ПРОГРАММА
print("="*50)
print("ЗАДАНИЕ 2 - ВАРИАНТ 26")
print("Уравнение: x^2 - 3*e^(-2x) = 0")
print("="*50)

# Проверяем интервал [0, 1]
print(f"\nf(0) = {f(0):.4f}")
print(f"f(1) = {f(1):.4f}")
print("На интервале [0, 1] есть корень!")

# Решаем методом половинного деления
koren1, iter1 = polovinnoe_delenie(0, 1, 0.001)

# Решаем методом Ньютона
koren2, iter2 = newton(0.5, 0.001)

# Сравниваем результаты
print("\n" + "="*50)
print("СРАВНЕНИЕ РЕЗУЛЬТАТОВ")
print("="*50)
print(f"Метод половинного деления: x = {koren1:.4f}, итераций = {iter1}")
print(f"Метод Ньютона:            x = {koren2:.4f}, итераций = {iter2}")

if iter1 > iter2:
    print("\nВЫВОД: Метод Ньютона быстрее в", iter1//iter2, "раза")
else:
    print("\nВЫВОД: Методы работают одинаково")