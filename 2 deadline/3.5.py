import re
stat = {}
print('введите текст или нажмите enter: ')
while True:
    lin = input()
    if lin == '':
        break
    lin = lin.lower()
    words = re.findall(r'\w+', lin)
    for word in words:
        stas[word] = stas.get(word, 0) + 1
print('статистика словы: ')