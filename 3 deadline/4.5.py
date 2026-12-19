import time
def fibonacci(n):
    if n < 0:
        raise ValueError('число должно быть больше 0')
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
def tail_fibonacci(n, current=0, next_val=1):
    if n < 0:
        raise ValueError('число должно быть больше 0')
    if n == 0:
        return current
    return tail_fibonacci(n - 1, current + next_val, next_val)
n = 35
start_time = time.time()
print(f'fibonacci({n}) = {fibonacci(n)}')
print(f'время: {time.time() - start_time:.6f} сек')
start_time = time.time()
print(f'fibonacci({n}) = {tail_fibonacci(n)}')
print(f'время: {time.time() - start_time:.6f} сек')