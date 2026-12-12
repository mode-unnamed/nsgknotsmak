def formart_report (report_title: str, *data, **properties):
    print(f'==={report_title}==')
    for item in data:
        print(f'\t{item}')
    if properties:
        for key, value in properties.items():
            print(f'\t{key}={value}')
formart_report('отчет за день,', avtor='петров', status='ок')