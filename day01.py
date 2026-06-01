# variable & types

name="Sachini"
age=25
height = 5.5
is_student = True

print(type(name), type(age), type(height))

# Fstring 
print(f"My name is {name}, I am age{age} years old")
print(f"after 10 years my age is {age + 10}")

#lists

fruits = ["Banana", "apple", "cherry"]
fruits.append("Mango")
fruits.insert(1,"graphe")
print(fruits[0],fruits[-1],fruits[1:3])

#dicts
person = {"name":"Alex", "Age":25, "city":"Helsinki"}
person ["Job"]="AI engineer"
print(person.keys(),person.values())
for key, value in person.items():
    print(f"{key}:{value}")
