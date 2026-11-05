text = input('введите текст: ')
for char in '.,!?':
    text = text.replace(char,'')
words = text.lower().split()
long = max(words, key=len)
minimal = min(words, key=len)
tlen = 0
for word in words:
    tlen += len(word)
sredlen = tlen / len(words)
obs = {}
for word in words:
    if word in obs:
        obs[word] += 1
    else:
        obs[word] = 1
obslist = list(obs.items())
for i in range(len(obslist)):
    for j in range(len(obslist) -1):
        if obslist[j][1] < obslist[j + 1][1]:
            obslist[j], obslist[j+1] = obslist[j+1], obslist[j]
top = obslist[:5]
print('самое длинное слово: ', long, '\n'
      'самое короткое слово: ',minimal, '\n'
      'средняя длина: ',round(sredlen,1),'\n'
      'топ 5 слов: ',top
      )