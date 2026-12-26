class Hero:
    def __init__(self, name, power, hp):
        self.name = name
        self.power = power
        self.hp = hp
        
    
    def heal(self, amount):
        self.hp += amount
        print(f"{self.name} healed by {amount}. Current HP: {self.hp}")
        
        
h1 = Hero("Spuder-Man", "wall-crawling", 50)
h1.heal(30)