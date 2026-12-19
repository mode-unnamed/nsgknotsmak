import time
from functools import wraps
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f'время выполнения функции {func.__name__}: {elapsed:.4f} сек')
        return result
    return wrapper
@timer
def slow_func():
    for _ in range(10000000):
        pass
slow_func()