age = int(input("Enter your age: "))

if age >= 18:
    print("Adult")
else:
    print("Minor")

for i in range(1, age + 1):
    if i % 5 == 0:
        continue
    print(i)