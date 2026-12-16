a = int(input("Enter value a: "))
b = int(input("Enter value b: "))
c = int(input("Enter value c: "))
d = int(input("Enter value d: "))
e = int(input("Enter value e (not equal to 0): "))

step1 = a + b
step2 = d ** 2
step3 = step2 // e

result = step1 * c - step3

print(f"Value of (a + b): {step1}")
print(f"Value of d ** 2: {step2}")
print(f"Value of d ** 2 // e: {step3}")
print(f"Final result: {result}")