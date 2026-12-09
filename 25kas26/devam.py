'''hero = {
    "name": "Aria",
    "hp": 100,
    "items": ["sword", "potion"]
}
with open("bad_save.txt", "w") as f:
    f.write(str(hero))
with open("bad_save.txt", "r") as f:
    loaded = f.read()
print(type(loaded))'''