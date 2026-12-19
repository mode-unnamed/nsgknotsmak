class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def is_excellent(self):
        return self.age == 5
studen1t = Student('вась', 18)
studen2t = Student('питр', 14)
print(studen1t.is_excellent())
print(studen2t.is_excellent())