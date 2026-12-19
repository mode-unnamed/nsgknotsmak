def filter_logs(log_list, keyword):
    for line in log_list:
        if keyword in line:
            yield line
logs = [
    'система: сервер запущен',
    "ошибка: база данных не найдена"
    "система: проверка логов"
    "ошибка: файл не найден"
]
for error in filter_logs(logs, 'ошибка'):
    print(error)