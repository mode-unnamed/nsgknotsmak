products = {
    'ноутбук': {'price ': 50000, 'sold ': 15},
    'мышь': {'price ': 1000, 'sold ': 45},
    'клавиатура': {'price ':2500, 'sold ': 30 },
    'монитор': {'price ': 30000, 'sold ': 8}
}
max_sold = 0
best_name = ''
for tovar in products:
    if products[tovar]['sold'] > max_sold:
        max_sold = products[tovar]['sold']
        best_name = tovar
print('самый продаваемый товар: ', best_name)
vdengi = 0
for tovar in products:
    dengi = products[tovar]['price'] * products[tovar]['sold']
    vdengi = vdengi + dengi
print('общая выручка: ', vdengi)
mdengi = 0
best_money_name = ''
for tovar in products:
    dengi = products[tovar]['price'] * products[tovar]['sold']
    if dengi > mdengi:
        mdengi = dengi
        best_money_name = tovar
print('больше всего выручки с: ', best_money_name)