"""
ЕГЭ Информатика — Задание 2 (Прототип 1)
Выражение: (¬x ∧ y ∧ z) ∨ (¬x ∧ ¬z)
Условие: F == 1

Фрагмент таблицы из условия:
? ? ? | F
0 0 0 | 1
1 0 0 | 1
1 1 0 | 1
"""

print('x y z')
for x in range(2):
    for y in range(2):
        for z in range(2):
            f = ((not x) and y and z) or ((not x) and (not z))
            if f == 1:
                print(x, y, z)

# Вывод программы:
# x y z
# 0 0 0
# 0 1 0
# 0 1 1

# Итоговый ответ: yzx