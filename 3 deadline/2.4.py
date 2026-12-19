from decimal import Decimal
def my_range(start, stop, step):
    if step == 0:
        raise ValueError('ошибка')
    current = Decimal(str(start))
    stop = Decimal(str(stop))
    delta = Decimal(str(step))
    if delta > 0:
        while current < stop:
            yield float(current) if current % 1 else int(current)
            current += delta
    else:
        while current > stop:
            yield float(current) if current % 1 else int(current)
            current += delta
for i in my_range(1, 3, 0.5):
    print(i)