enemies = {
    "goblin": {
        "reward": 5,
    },
    "orc": {
        "reward": 12,
    },
    "wolf": {
        "reward": 8,
    }
}
damage = []
print(damage)
enemy = input("Enemy: ")

while enemy != "":
    
    damage.append(enemy)
    enemy = input("Enemy: ")
print(damage)
reward = 0

for enemy in damage:
    if enemy in enemies:
        reward += enemies[enemy]["reward"]
    else:
        print(f"No reward on {enemy}")
print(f"Gold: {reward}")

