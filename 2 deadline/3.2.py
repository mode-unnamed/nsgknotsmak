text = input('введите текст: ').lower()
sim = {}
for char in text:
    if char in sim:
        sim[char] = sim[char] +1
    else:
        sim[char] = 1
print(sim)