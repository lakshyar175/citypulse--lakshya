# for loop with break and continue
for fruit in ["Apple", "Banana", "Mango", "Orange", "Grapes"]:
    if fruit == "Banana":
        continue
    if fruit == "Orange":
        break
    print(fruit)

# while loop with break and continue
num = 0
while num < 10:
    num += 1
    if num == 4:
        continue
    if num == 8:
        break
    print(num)