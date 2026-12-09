#AI yes
visited = set()
bag = []

def record_zone(visited, zone):
    visited.add(zone)


def find_loot():
    return (25, "Potion")


def add_to_bag(bag, item):
    new_bag = bag.copy()
    new_bag.append(item)
    return new_bag


while True:
    zone = input("Zone: ")
    if zone == "":
        break
    record_zone(visited, zone)

gold, item = find_loot()
bag = add_to_bag(bag, item)

print(f"Gold: {gold}")
print(f"Item: {item}")
print(f"Visited: {visited}")
print(f"Bag: {bag}") 