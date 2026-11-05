import random
tempur = []
for i in range(14):
    tempur.append(random.randint(10,25))
    maxtemp = max(tempur)
    mintemp = min(tempur)
    sredtemp = sum(tempur) / len(tempur)
    days = 0
    for temp in tempur:
        if temp > sredtemp:
            days += 1
stemp = sorted(tempur)
faren = []
for temp in tempur:
    faren.append(temp * 9 / 5 +32)
print(
    'температуры: ', tempur,'\n'
    'максимальная: ', maxtemp, '\n'
    'минимальная: ',mintemp, '\n'
    'средняя: ',round(sredtemp, 1), '\n'
    'дней выше среднего: ', days , '\n'
    'по возрастанию: ', stemp, '\n'
    'в фаренгейтах: ', faren
)