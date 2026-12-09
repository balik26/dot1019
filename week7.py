#Kullanıcıdan bilgi alır ve bu bilgileri gösterir
'''name = input("Name:")
klass = input("Class:")
hp = int(input("HP:"))

print("=== WELCOME ===")
print(f"Name: {name}")
print(f"Class: {klass}")
print(f"HP: {hp}")
print(f"{name} the {klass} starts with  {hp} HP.")'''

#anahtara ve sınıfa göre kapının açılıp açılmayacağını kontrol eder
'''name = input("Name:")
klass = input("Class:")
key = input("Key?:")
if key == "yes":
    if klass == "mage" or klass == "rogue":
     print(f"The door opens for {name} .")    
    else:
       print(f"The door stays shut  .")
else:
   print(f"The door stays shut  .")'''

#parantez içinde isimdeki harfleri tek tek gösterir ve harf sayısını verir
'''name = input("Name:")
card = " "
for ch in name:
    card = card + f"[{ch}] "
print(card)
print(f"{len(name)} letters .")'''

#kullanıcıdan gizli kodu bulmasını ister ve kaç denemede bulduğunu gösterir
'''keycode = 27
asking = 0
tries = 0
while asking != keycode:
    asking = int(input("Enter the keycode:"))
    tries += 
    if asking < keycode:
        print("Too low.")
    elif asking > keycode:
        print("Too high.")
print("The door opens!")
print(f"Tries: {tries}")'''

#isimleri çantaya ekler ve çantadaki isim sayısını gösterir
'''names = []
name = input("Name:")
while name != "done":
    names.append(name)
    name = input("Name:")
print(f" Party : {names}")
print(f"Size : {len(names)}")'''

#karakterin ismini ve ismindeki istenen harfin sayısını gösterir
'''def a(hero, Letter):
    count = 0
    for ch in hero:
        if ch == Letter:
            count += 1
    return f"{hero} has {count} {Letter}."
hero = input("Hero:")
Letter = input("Letter:")
count = a(hero, Letter)
print(count)'''


'''def count(name):
    names = {}
    for ch in name:
        if ch in names:
            names[ch] += 1
        else:
            names[ch] = 1
    return names
hero = input("Hero:")
count = count(hero)
print(count)'''

'''grades = [70, 45, 90, 30, 85]
def lowest(grades):
    low = grades[0]
    for n in grades:
        if n < low:
            low = n
    return low
def average(grades):
    total = 0
    for n in grades:
        total += n
    return int(total / len(grades))
print(f"Lowest: {lowest(grades)}")
print(f"Average: {average(grades)}")'''

'''names = ["Mina", "Vesper", "Sol", "Nyx"]
def longest(names):
    long = names[0]
    for n in names:
        if len(n) > len(long):
            long = n
    return long
print(f"Longest: {longest(names)}")
print(f"Length: {len(longest(names))}")'''




        
