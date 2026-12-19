def power(a, b):
    if b == 0:
        return 1
    if b < 0:
        return 1 / power(b, -b)
    return a * power(a, b - 1)
print(power(2, 3))
print(power(5, 0))