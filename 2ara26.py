'''import math
print(math.sqrt(16))

import datetime as dt
print(dt.date.today())

from math import pi, floor
print(floor(pi))'''

'''import math 
import time

player = (0,0)
enemy = (3,4)
dist = math.dist(player, enemy)
print(f"Enemy is {dist}m away!")

print("Boss: You dare enter my lair?!")
time.sleep(1.5)
print("Boss: Prepare to fight!")'''

'''import math 
def sqrt(x):
    return "My custom sqrt"
print(math.sqrt(16))
print(sqrt(16))'''


'''import random
roll = random.randint(1,20)
print(roll)

loot = ["Gold","Potion","Dagger"]
drop = random.choice(loot)
print(drop)

deck = ["Ace", "King","Queen","Jack"]
random.shuffle(deck)
print(deck)'''

'''import random
dmg = 20
if random.random() < 0.25:
    dmg *= 2
    print("Critical Hit!")
items = ["Common","Rare","Legendary"]
weights = [70, 25, 5]
chest = random.choices(items, weights, k=1)[0]
print("You found:",chest)'''

'''import random
random.seed(42)
print(random.randint(1, 100))
print(random.randint(1, 100))
random.seed(42)
print(random.randint(1, 100))'''

'''import random 
pool = ["Sword","Shield","Ring","Gem"]
draft = random.sample(pool,k=2)
print("Choose one:", draft)
base_dmg = 40
mult = random.uniform(0.85,1.15)
final_dmg = round(base_dmg * mult,1)
print("Hit for:", final_dmg)'''

'''from datetime import datetime
now = datetime.now()
print(now)
stamp = now.strftime("%d %b %Y - %H:%M")
print("Saved on:", stamp)'''

'''from datetime import datetime, timedelta
last_cast = datetime.now()
cooldown = timedelta(seconds=5)
now = datetime.now()
if now - last_cast >= cooldown:
    print("CASTING FIREBALL!")
    last_cast = now
else:
    left = (last_cast + cooldown) - now
    print(f"Wait {left.seconds}s")'''


'''from datetime import datetime, timedelta
now = datetime.now()

potion_buff = timedelta(minutes=10)
daily_reset = timedelta(hours = 24)
season_pass = timedelta(days=30)

buff_ends = now + potion_buff
next_daily = now + daily_reset
next_pass = now + season_pass'''

#Lab A
'''import random
loot = ["Health Potion", "Iron Sword", "Magic Ring", "Smoke Bomb"]
chest = random.choice(loot)
rnd_gold = random.randint(50,150)

if random.random()< 0.20:
    rnd_gold *= 2
    print("Lucky Chest!")
print("You found:", chest, "and", rnd_gold, "gold!")'''

#Lab B
'''from datetime import datetime, timedelta
cooldown = timedelta(seconds=10)
last_dash= datetime.now() - cooldown
while True:
    now = datetime.now()
    ask = input("Command(dash/quit):")
    if ask == "quit":
        break
    elif ask == "dash":
        if now - last_dash >= cooldown:
            print("Dash Used!")
            last_dash = now
        else:
            left = (last_dash + cooldown) - now
            print(f"On cooldown. {left.seconds}s left")'''

#Lab C

    

