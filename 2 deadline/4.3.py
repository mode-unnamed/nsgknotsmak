task = []
while True:
    print('1 - показать')
    print('2 - добавить')
    print('3 - удалить')
    print('4 - выйти')
    choice = input('выберите: ')
    if choice == '1':
        if len(task) == 0:
            print('пусто')
        else:
            for i in range(len(task)):
                print(i + 1, '.' , task[i])
    elif choice == '2':
        task = input('задача: ')
        task.append(task)
    elif choice == '3':
        if len(task) == 0:
            print('пусто')
        else:
            for i in range(len(task)):
                print(i + 1, '.' , task[i])
            num = int(input('номер: '))
            if 0 < num <= len(task):
                task.pop(num -1)
    elif choice == '4':
        break