class Employee:
    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = 0
        self.salary = salary
    @property
    def salary(self) -> float:
        return self.salary
    @salary.setter
    def salary(self, value: float):
        if value < 0:
            print('зп не может быть отрицательной')
            return
        self.salary = value
emp = Employee('ваня', 50000)
emp.salary = -100
emp.salary = 60000
print(emp.salary)