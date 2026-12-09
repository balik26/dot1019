import json
with open("save_game.json", "r") as file:
    loaded_hero = json.load(file)
print(type(loaded_hero))
loaded_hero["hp"] -= 20
loaded_hero["item"].append("shield")
print(loaded_hero)