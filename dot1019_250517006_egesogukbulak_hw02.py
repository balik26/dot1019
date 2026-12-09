name = input("Hero Name: ")
klass = input(" Class: ") 
attack = int(input(" Attack: "))
enemyhp = int(input(" Enemy HP: "))

if klass == "Warrior" or klass == 'warrior':
    damage = attack * 2
elif klass == "Mage" or klass == 'mage':
    damage = attack + 10
else:
    damage = attack
if damage >= enemyhp:
    print(f"{name} drops the enemy!")
else:
    print(f" enemy has {enemyhp - damage} hp left.")
