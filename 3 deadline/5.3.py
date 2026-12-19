class Animal:
    def __init__(self, name):
        self.name = name
    def make_sound(self):
        print('животное издает звук')
class Dog(Animal):
    def make_sound(self):
        print('газ')
class Cat(Animal):
    def make_sound(self):
        print('меф')
class animal_chorus(animals):
    for animal in animals:
        animal.make_sound()
animals = [Dog('пузо'), Cat('лирика')]
animal_chorus(animals)