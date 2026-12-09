'''def pi():
    return 3.14159
r= 5
print(pi() * r**2)  # çıktı: 78.53975 , pi() fonksiyonunu çağırır ve r'nin karesi ile çarpar'''


'''def pi():
    print("inside")
    return 3.14159
print("before")
print(pi())'''  # çıktı: before inside 3.14159 , önce before yazdırır sonra pi() fonksiyonunu çağırır ve inside yazdırır ve return ile 3.14159 döndürür 
#def damage(hit,defense):
 #   return hit - defense
#print(damage(10,5))  # çıktı: 5 , damage() fonksiyonunu çağırır ve hit - defense döndürür
#print(damage(10,0))  # çıktı: 10 , damage() fonksiyonunu çağırır ve hit - defense döndürür
#hit = int(input("Hit: "))

#print(damage(hit,10))  # çıktı: hit - defense , damage() fonksiyonunu çağırır ve hit - defense döndürür

'''def double(x):
    result=  x * 2
    return result
    print (result)
n = double(5)
print(n)'''


'''def double(x):
    return 2 * x
hits = [10, 20, 5]
for h in hits:
    print(double(h))  # çıktı: 20 40 10 , double() fonksiyonunu çağırır ve 2 * h döndürür'''


'''def is_down(hp):
    return hp <= 0
print(is_down(80))
print(is_down(0))'''


'''def label(hp):
    if hp <= 0:
        return "down"
    return "standing"
print(label(0))
print(label(40))'''


'''def total(nums):
    s = 0
    for n in nums:
        s += n
    return s
print(total([10,20,5]))'''


'''def gold_for(bounty, enemy):
    if enemy in bounty:
        return bounty[enemy]
    return 0
prices = {"goblin": 10, "orc": 20, }
print(gold_for(prices, "goblin"))  # çıktı: 10 , gold_for() fonksiyonunu çağırır ve bounty sözlüğünde goblin anahtarının değerini döndürür
print(gold_for(prices, "dragon"))  # çıktı: 0 , gold_for() fonksiyonunu çağırır ve bounty sözlüğünde dragon anahtarının değerini döndürür'''



#Lab A:
'''def remaining(hp, hit):
    result = hp - hit
    if hp <= hit:
        return 0
    else:
        return result
print(remaining(80,30))
print(remaining(20,50))'''


#Lab B:
def hit_for(klass, hit):
    if klass == "warrior":
        return hit * 2
    elif klass == "mage":
        return hit + 10
    else:
        return hit
    return hit
warriorhit = (hit_for("warrior", 10)) 
magehit= (hit_for("mage", 10))
elsehit= (hit_for("rogue", 10))
print(warriorhit)
print(magehit)
print(elsehit)
print(warriorhit + magehit + elsehit)