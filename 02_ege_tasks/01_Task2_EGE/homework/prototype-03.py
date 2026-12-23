print('a b c d')

for a in range(2):
    for b in range(2):
        for c in range(2):
            for d in range(2):
                f = ((a and b) == (not c)) and (b <= d)
                if f == 1:
                    print(a, b, c, d)


# Ответ: cadb

# a b c d
# 0 0 1 0
# 0 0 1 1
# 0 1 1 1
# 1 0 1 0
# 1 0 1 1
# 1 1 0 1