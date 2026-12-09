'''listA = [3,4,6]
listB = listA
listB.append(9)
print(listA)
print(listB)'''


'''goblin1 = {"hp": 50, "attack":10}
goblin2 = goblin1.copy()
goblin2["hp"] = goblin2["hp"] - 20
print("Goblin 2 HP:", goblin2["hp"])
print("Goblin 1 HP:", goblin1["hp"])
print(goblin1 is goblin2)'''


'''base_deck = ["Slash", "Block", "Strike"]
p1_deck = base_deck.copy()
p1_deck.append("Rage")
print("Base Deck:", base_deck)
print("Player 1 Deck:", p1_deck)'''


'''base_deck = {"name": "Warrior", "cards": ["Slash", "Block", ]}
import copy
p1_deck = copy.deepcopy(base_deck)
p1_deck["cards"].append("Rage")
print("Base Deck:", base_deck)
print("Player 1 Deck:", p1_deck)'''


'''def heal_player(player):
    player["hp"] = player["hp"] + 20

hero = {"name": "Aria", "hp": 100}
heal_player(hero)
print(hero["hp"])'''


'''def add_item(inv,item):
    inv.append(item)
bag = ["sword"]
add_item(bag,"key")
print(bag)'''   

'''def preview_loot(inv,loot):
    temp = inv.copy()
    temp.append(loot)
    return temp
bag = ["sword"]
new_bag = preview_loot(bag,"key")
print(bag)
print(new_bag)'''

#lab A
'''orc1 = {"hp": 100, "attack": 20}
orc2 = orc1.copy()
orc2["hp"] = orc2["hp"] - 25
print("Orc 1 HP:", orc1["hp"])
print("Orc 2 HP:", orc2["hp"])'''

#lab B
'''player = {"lvl": 1, "hp": 50}
def level_up(hero):
    hero["lvl"] = hero["lvl"] + 1
    hero["hp"] = hero["hp"] + 20
print(f"Before:" ,player)
level_up(player)
print(f"After:" ,player)'''

#lab C
'''my_bag = ["wood", "stone"]
def try_craft(bag,item):
    preview = bag.copy()
    preview.append(item)
    return preview
try_craft(my_bag, "axe")
print(f"Preview Bag:", try_craft(my_bag, "axe"))
print(f"Real Bag:", my_bag)'''

