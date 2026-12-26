lazy import random
lazy import json

try:
    with open("stats.json", "r") as file:
        stats = json.load(file)
except FileNotFoundError:
    stats = {"wins": 0, "losses": 0}

print(f"Record -> Wins: {stats['wins']} | Losses: {stats['losses']}")

class Character:
    def __init__(self, name, hp, max_attack):
        self.name = name
        self.hp = hp
        self.max_attack = max_attack

    def attack(self, target):
        damage = random.randint(5, self.max_attack)
        target.hp -= damage
        if target.hp < 0:
            target.hp = 0
        print(f"{self.name} attacked {target.name} for {damage} damage! ({target.name} HP: {target.hp})")

    def is_alive(self):
        return self.hp > 0

    def heal(self):
        amount = random.randint(10, 20)
        self.hp += amount
        print(f"{self.name} healed for {amount} HP! (Current HP: {self.hp})")

hero = Character("yuu", 100, 25)
goblin = Character("Goblin", 60, 15)

while hero.is_alive() and goblin.is_alive():
    print(f"{hero.name} HP: {hero.hp}")
    print(f"{goblin.name} HP: {goblin.hp}")

    try:
        choice = int(input("Press 1 to Attack, 2 to Heal: "))
    except ValueError:
        print("Invalid choice!")
        continue

    if choice == 1:
        hero.attack(goblin)
    elif choice == 2:
        hero.heal()
    else:
        print("Invalid choice!")
        continue

    if goblin.is_alive():
        goblin.attack(hero)

if hero.is_alive():
    print("You defeated the goblin!")
    stats["wins"] += 1
else:
    print("You were defeated!")
    stats["losses"] += 1

with open("stats.json", "w") as file:
    json.dump(stats, file)
print(f"Updated Record -> Wins: {stats['wins']} | Losses: {stats['losses']}")
