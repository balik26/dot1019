names = []
name = input("Name:")
while name != "done":
    names.append(name)
    name = input("Name:")
print(names)
print(f"Size : {len(names)}")

