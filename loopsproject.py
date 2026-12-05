number = int(input("Enter a starting number: "))
while number < 5:
    number += 1
    print(f"Current number is: {number}")

total = 0
for i in range(1, 11):
    total += i
print(f"Total is: {total}")

for i in range(1, 11):
    if i % 2 == 0:
        print(f"{i} is even")
    else:
        print(f"{i} is odd")

for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")



