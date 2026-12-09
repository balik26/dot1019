def count(name,letters):
    n = 0
    for ch in name:
        if ch == letters:
            n += 1
    return n
name = input("Name:")
letters = input("Letter:")
count = count(name,letters)
print(f"{name} has {count} {letters}.")

