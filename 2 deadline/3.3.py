nomer = {
    'иван': '111',
    'анна':'222',
    'олег':'333'
}
while True:
    print('1-показать 2-добавить 3-удалить 4-выйти')
    vibor = input('ваш выбор: ')
    if vibor == '1':
        for umya in nomer:
            print(umya, ':', nomer[umya])
    elif vibor == '2':
        umya = input('введите имя: ')
        if umya in nomer:
            print('такой контакт уже существует')
        else:
            tel = input('введите номер ')
            nomer[umya] = tel
            print('добавлено')
    elif vibor == '3':
        umya = input('кого удалить? ')
        if umya in nomer:
            del nomer[umya]
            print('удаленно')
        else:
            print('нет такого контакта')
    elif vibor == "4":
        print("пока")
        break