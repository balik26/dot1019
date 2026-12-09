unlocked = {"Home"}
def unlock(zone):
    global unlocked
    print(f"Unlocking {zone}...")
    unlocked.add(zone)

unlock("Cave")
unlock("Home")
print(unlocked)