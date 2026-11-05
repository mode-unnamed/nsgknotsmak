import random
numbers = []
for _ in range(10):
    numbers.append(random.randint(1,100))
chetko = []
piz = []
for number in numbers:
    if number % 2 == 0:
        chetko.append(number)
    if number > 50:
        piz.append(number)
print('исходный список: ', numbers)
print('только четкие числа: ', chetko)
print('числа боьше 50: ', piz)