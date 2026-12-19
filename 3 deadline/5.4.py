class Hero:
    def __init__(self, name, health=100, attack_power=20):
        self.name = name
        self.health = health
        self.attack_power = attack_power
    def strike(self, target):
        if not isinstance(target, Hero):
            raise TypeError('выберите цель атаки')
        target.health = max(0 , target.health - self.attack_power)
knight = Hero('knight', 100, 20)
rogue = Hero('rogue', 80, 15)
knight.strike(rogue)
rogue.strike(knight)
print(f'{knight.name} : {knight.health}')
print(f'{rogue.name} : {rogue.health}')