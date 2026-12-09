# list yapma kodu
# names = ["Ash","Mina","Sol"]
# print(names)
# çıktı: ['Ash', 'Mina', 'Sol']

# names = ["Ash","Mina","Sol"]
# for name in names:
    # print(f"Student: {name}") 
# çıktı: Student: Ash
#        Student: Mina
#        Student: Sol


#index kodu
#names = ['Ash', 'Mina', 'Sol']
#print(names[0])  # çıktı: Ash
#print(names[1])  # çıktı: Mina
#print(names[2])  # çıktı: Sol

#names = ["Ash","Mina","Sol"]
#print(names.index("Mina"))  # çıktı: 1


#len kodu
#names = ["Ash","Mina","Sol"]
#print(len(names))  # çıktı: 3 , listedeki eleman sayısını verir
#print(len(names) - 1)  # çıktı: 2

#names = ["Ash","Mina","Sol"]
#list_length = len(names)
#last_index = list_length - 1
#print(names[last_index])  # çıktı: Sol  

#names = ["Ash","Mina","Sol"]
#names[1] = "Ren"
#print(names)  # çıktı: ['Ash', 'Ren', 'Sol'] , listedeki 1. indexteki elemanı değiştirir


#append kodu
#names = ["Ash","Mina","Sol"]
#names.append("Ren")
#print(names)  # çıktı: ['Ash', 'Mina', 'Sol', 'Ren']
#print(len(names))  # çıktı: 4 , listedeki eleman sayısını verir,


#insert kodu
#names = ["Ash","Mina"]
#names.insert(1,"Sol")
#print(names)  # çıktı: ['Ash', 'Sol', 'Mina'] , listedeki 1. indexe Sol elemanını ekler ve diğer elemanları kaydırır


#pop kodu
#names = ["Ash","Mina","Sol"]
#last = names.pop()
#print(last)  # çıktı: Sol , listedeki son elemanı siler ve onu döndürür
#print(names)  # çıktı: ['Ash', 'Mina'] , listedeki son elemanı siler ve listede kalanı gösterir     

# pop(i) kodu
#names = ["Ash","Mina","Sol"]
#gone = names.pop(1)
#print(gone )
#print(names)
#çıktı: names = ["Ash","Sol"]


#remove kodu index ile aynı işlev
#names = ["Ash","Mina","Sol"]
#names.remove("Mina")
#print(names)

# inventory kodu
#print("- Build Inventory-   ")
#bag = [ ]
#item = input("Item:")
#while item != "":
#    bag.append(item)
#    item = input("Item:")
#print(bag) 


#çantada anahtar var mı 
#bag = ["potion","sword","key","shield"]
#if "key" in bag:
#    print("You can open the door!")
#else:
#    print("Door is locked!")


#kaç tane iksir var
#bag = ["potion","sword","key","shield","potion","potion"]
#count = 0
#for item in bag:
#    if item == "potion":
#        count += 1
#print(count)  # çıktı: 3 , listedeki iksir sayısını verir


#ortalama hesaplama
#grade = [90, 80, 70, 60, 50, 35, 22]
#print(grade[0]) #çıktı 90
#print(len(grade)) #çıktı 7

#grades = [90, 80, 70, 60, 50, 35, 22]
#total = 0
#for n in grades:
#    total += n
#print(total)  # çıktı: 407 , listedeki tüm elemanların toplamını verir

#grades = [90, 80, 70, 60, 50, 35, 22]
#low = grades[0]
#for n in grades:
#    if n < low:
#        low = n
#print(low)  # çıktı: 22 , listedeki en küçük elemanı verir  

#grades = [90, 80, 70, 60, 50, 35, 22]
#hi = grades[0]
#for n in grades:
#    if n > hi:
#        hi = n  
#print(hi)

#grades = [90, 80, 70, 60, 50, 35, 22]
#low = min(grades)
#grades.remove(low)
#print(grades)  # çıktı: [90, 80, 70, 60, 50, 35] , listedeki 22 elemanını siler ve listede kalanı gösterir
#print(int(sum(grades) / len(grades)))  # çıktı: 64.0 , listedeki elemanların ortalamasını verir

#bag = []
#item = input("Item:")
#count = 0
#while item != "":
#    bag.append(item)
#    item = input("Item:")
#    for item in bag:
#        if item == "potion":
#            count += 1
#print(bag)
#print(f"Number of potions: {count}")


#names = []
#name = input("Name:")
#while name != "":
#    names.append(name)
#    name = input("Name:")
#count = 0
#letter = input("Letter:")
#for ch in names:
#    if ch[0] == letter:
#count += 1
#        print(ch)
#print(f"In: {count}")


#split kodu 
#line = "Ash, Mina, Sol"
#names = line.split(", ")  # ", " koymak daha iyi olur çünkü listedeki elemanları virgüllerden ayırır
#print(names)  # çıktı: ['Ash', 'Mina', 'Sol'] , listedeki elemanları virgüllerden ayırır

#join kodu
#names = ["Ash", "Mina", "Sol"]
#join_char = " "
#line = join_char.join(names)
#print(line)  # çıktı: Ash Mina Sol , listedeki elemanları birleştirir ve aralarına boşluk koyar
#join_char = ", "
#line = join_char.join(names)
#print(line)  # çıktı: Ash, Mina, Sol , listedeki elemanları birleştirir ve aralarına virgül koyar

#clear kodu
#names = ["Ash", "Mina", "Sol"]
#names.clear()
#print(names)  # çıktı: [] , listedeki tüm elemanları siler ve boş bir liste döndürür
#print(len(names))  # çıktı: 0 , listedeki eleman sayısını verir


#temp = [0]
#list[0] = list[3]
#list[3] = temp


#sort kodu
#grades.sort()
#print(grades)  # çıktı: [22, 35, 50, 60, 70, 80, 90] , listedeki elemanları küçükten büyüğe sıralar
#grades.sort(reverse=True)
#print(grades)  # çıktı: [90, 80, 70, 60, 50, 35, 22] , listedeki elemanları büyükten küçüğe sıralar


#grades = {
#    "Ash": 90,
#"Mina": 80,
#    "Sol": 70
#}
#print(grades["Ash"])  # çıktı: 90 , listedeki Ash elemanının değerini verir
#grade = grades.pop("Ash")
#print(grade)  # çıktı: 90 , listedeki Ash elemanını siler ve değerini döndürür
    #print(grades)  # çıktı: {'Mina': 80, 'Sol': 70} , listedeki Ash elemanını siler ve listede kalanı gösterir


#bag = ["potion", "sword", "key", "shield", "potion", "potion"]
#count = {}
#for item in bag:
#    if item not in count:
#        count[item] = 0
#    count[item] += 1
#print(count)  # çıktı: {'potion': 3, 'sword': 1, 'key': 1, 'shield': 1} , listedeki elemanların sayısını verir
