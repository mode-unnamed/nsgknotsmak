def simple_calculator(a, b, op):
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        return a / b if b != 0 else "ошибка"
    return 'я хз'
result = simple_calculator(10, 5, '*')
print(result)