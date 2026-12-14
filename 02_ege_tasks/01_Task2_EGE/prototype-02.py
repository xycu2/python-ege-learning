"""
ЕГЭ Информатика — Задание 2 (Прототип 2)
Выражение: ¬(y → x) ∨ (z → w) ∨ ¬z
Условие: F == 0

Фрагмент таблицы из условия:
? ? ? ? | F
. 0 . . | 0
0 1 . . | 0
1 . . 0 | 0
"""

print('x z y w')
for x in range(2):
    for z in range(2):
        for y in range(2):
            for w in range(2):
                f = (not (y <= x)) or (z <= w) or (not z)
                if f == 0:
                    print(x, z, y, w)

# Вывод программы:
# x z y w
# 0 1 0 0
# 1 1 0 0
# 1 1 1 0

# Итоговый ответ: yxzw