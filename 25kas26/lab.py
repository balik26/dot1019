#Lab A
'''with open("battle.txt", "w") as f:
    f.write("--- Battle Starts ---\n")
with open("battle.txt","a") as f:
    f.write("Hero deals 20 dmg\n")
    f.write("Goblin loses 20 hp\n")
with open("battle.txt","r") as f:
    print(f.read())'''
#Lab B
'''import json
settings = {
    "volume": 80,
    "fullscreen": True,
    "keybinds": ["W","A","S","D"]
}
with open("settings.json","w") as f:
    json.dump(settings,f,indent=4)
with open("settings.json","r") as f:
    my_settings = json.load(f)
my_settings["volume"] = 50
print(my_settings)'''
#Lab C
scores = [
    {"user":"Neo","pts": 45200,"acc": 85.456},
    {"user":"Trinity","pts": 120500,"acc": 94.12}
]
print(f"{'PLAYER':<9}{'SCORE':>8}{'ACC':>7}")
print("-"*24)
for s in scores:
    u = s["user"]
    p = s["pts"]
    a = s["acc"]
    print(f"{u:<9}{p:>8.1f}{a:>7,}%")
