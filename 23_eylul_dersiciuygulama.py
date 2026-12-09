"""names = []
name = input("Name: ")
while name != "":
    names.append(name)
    name = input("Name: ")

    join_char = " , "
line = join_char.join(names)
print(line)  

if len(names):
    names.sort()
    print(f"First: {names[0]}")
    print(f"Last: {names[len(names) - 1]    }")

    print(f"Count: {len(names)}")"""


names = []
grades = []
name = input("Name: ")
while name != "":
    names.append(name)
    grade = int(input("Grade: "))
    grades.append(grade)
    name = input("Name: ")
asked_name = input("Who: ")
if asked_name in names:
    index = names.index(asked_name)
    print(f"{asked_name} got {grades[index]}")
print(len(names))

