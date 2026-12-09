'''with open("combat_log.txt", "w") as file:
    file.write("Hero : Aria\n")
    file.write("Class : Mage\n")
with open("combat_log.txt", "a") as file:
    file.write("Aria hit Goblin for 15 dmg.\n")
    file.write("Goblin fainted!\n")
with open("combat_log.txt", "r") as file:
    content = file.read()
    print(content)'''

with open("combat_log.txt","r") as file:
    for line in file:
        clean = line.strip()
        print(clean)
        if "fainted" in clean:
            print("--- Battle Over! ---")
            break

