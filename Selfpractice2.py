# Build a simple game where a Player object with health 
# and damage interacts with a Monster object 
# with similar attributes. Implement methods for attack() 
# and take_damage() in both classes. The attack() method of
# one object should call the take_damage() method of the other.

class Player:
    def __init__(self, name, health, damage):
        self.name = name
        self.health = health
        self.damage = damage

    def attack(self, target):
        print(f"{self.name} attacks {target.name} for {self.damage} damage!")
        target.take_damage(self.damage)

    def take_damage(self, amount):
        self.health -= amount
        print(f"{self.name} takes {amount} damage. Health is now {self.health}.")

    def is_alive(self):
        return self.health > 0


class Monster:
    def __init__(self, name, health, damage):
        self.name = name
        self.health = health
        self.damage = damage

    def attack(self, target):
        print(f"{self.name} attacks {target.name} for {self.damage} damage!")
        target.take_damage(self.damage)

    def take_damage(self, amount):
        self.health -= amount
        print(f"{self.name} takes {amount} damage. Health is now {self.health}.")

    def is_alive(self):
        return self.health > 0
player = Player("Hero", health=100, damage=20)
monster = Monster("Goblin", health=60, damage=15)

while player.is_alive() and monster.is_alive():
    player.attack(monster)
    if monster.is_alive():
        monster.attack(player)

print("\nGame Over!")
if player.is_alive():
    print("The player wins! 🎉")
else:
    print("The monster wins! 👹")
