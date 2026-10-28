fruits = {'яблоки': 5, 'бананы': 3, 'апельсины': 10, 'арбузы': 33}
print('за витриной: ')
for fruit  in fruits:
    print('на витрине: ', fruits[fruit], fruit)
fruits['яблоки'] = fruits['яблоки'] - 2
fruits['арбузы'] = 0
print('итог: ')
for fruit in fruits:
    print('за витриной осталось: ', fruits[fruit],fruit)