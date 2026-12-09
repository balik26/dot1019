import random 
def roll_damage(base):
    crit = random.randint(1,6)
    return base + crit