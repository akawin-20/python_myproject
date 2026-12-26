lazy import json

hero = {"name": "Spuder-Man", "power": "wall-crawling", "hp": 100}

with open("hero.json", "w") as file:
    json.dump(hero, file, indent=4)
    
with open("hero.json", "r") as file:
    loaded = json.load(file)
    print("Hero details:")
    print(loaded)
    
print(loaded["name"])