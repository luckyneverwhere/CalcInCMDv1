print("Reference:")
print("1. +")
print("2. -")
print("3. *")
print("4. /")
c = float(input("choose operation(1-4): "))
a = float(input("Enter the first number: "))
b = float(input("Enter the first number: "))

if c == 1:
    result = a + b 
    print(f"result: {result}")

elif c == 2:
    result = a - b
    print(f"result: {result}")

elif c == 3:
    result = a * b
    print(f"result: {result}")

elif c == 4:
    if b == 0:
        print("Invalid value")
    else:
        result = a / b
        print(f"result: {result}")


