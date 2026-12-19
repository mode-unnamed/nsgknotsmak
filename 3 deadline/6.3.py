class Multipleir:
    def __init__(self, factor):
        self.factor = factor
    def __call__(self, vallue):
        return self.factor * vallue
by_5 = Multipleir(5)
print(by_5(10))
print(by_5(2))