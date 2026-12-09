def quote():
    hero = input("Hero:")
    klass = input("Class:")
    gold = int(input("Gold:"))
    return hero, klass, gold

hero, klass, gold = quote() 
print(f"Hail, {hero}")
if klass == "warrior":
    print(f"A, {klass}, Leave the sword by the door.")
elif klass == "mage":
    print(f"A, {klass}, Keep the fire off the tables.")
elif klass == "rogue":
    print(f"A, {klass}, I am watching the coins.")
else:
    print("Sit anywhere.")
if gold < 10:
    print(f"{gold} coins. Water.")
elif gold >= 10:
    print("Ale, On the house.")
    
    
    

