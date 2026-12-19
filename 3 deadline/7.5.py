class LoggableMixin:
    def log(self, message:str):
        print(f'{self.__class__.__name__}: {message}')
class LoggedEmployee(LoggableMixin):
    pass
@dataclass (frozen=True)
class LoggedProduct(LoggableMixin):
    pass
emp = LoggedEmployee('менеджер', 50000)
emp.log('сотрудник создан')
prod = LoggedProduct('книга', 10000)
prod.log('товар добавлен')