from functools import wraps
def safe_exec(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ZeroDivisionError:
            print('ошибка - деление на ноль')
            return 0
    return wrapper
@safe_exec
def divide(a, b):
    return a / b
print(f'первый результат: {divide(10, 2)}')
print(f'второй результат: {divide(5, 0)}')