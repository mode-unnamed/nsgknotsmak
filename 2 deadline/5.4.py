text = input('введите текст: ').lower()
slova = set(text.split())
print('уникальных слов: ', len(slova))
for slovo in slova:
    if len(slovo) > 5:
        print(slovo)
if 'python' in slova or 'programming' in slova:
    print('найдено ключевых слов: true')
else:
    print('найдены ключевые слова: false')
