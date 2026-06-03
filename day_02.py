# for loops
fruits = ["Banana ","apple","Mango","Cherry"]
for fruit in fruits:
    print(fruit)

#Enumerate - gives index +values
for i, fruit in enumerate(fruits):
    print(f"{i}:{fruit}")

#while loop
count =0 
while count < 5:
    print(f"Count is {count}")
    count += 1
#zip - loop two lists together
names = ["Alice","Bob","Charlie"]
scores =[95,87,92]
for name,score in zip(names,scores):
    print(f"{name} scored {score}")

#Price list

fruits=["Banana","cherry","stowberry","Mango","Guvava","peyars"]
prices =[81,92,33,56,76,44]
for i, (fruit, price) in enumerate(zip(fruits,prices)):
    print(f"{i}: {fruit} price is {price} RS")

price = 90
while price <95:
    print(f"price is {price}")
    price += 2

fruits=["Banana","cherry","stowberry","Mango","Guvava","peyars"]

prices =[]
price =85
while price < 95:
    prices.append(price)
    price += 2
print(prices)

for fruit, price in zip (fruits, prices):
    print (f"{fruit}:{price}Rs")