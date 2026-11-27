num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\n------ Calculator Results ------")
print("Addition =", num1 + num2)
print("Subtraction =", num1 - num2)
print("Multiplication =", num1 * num2)

if num2 != 0:
    print("Division =", num1 / num2)
    print("Modulus =", num1 % num2)
else:
    print("Division = Not Possible (Division by Zero)")
    print("Modulus = Not Possible (Division by Zero)")

print("Exponentiation =", num1 ** num2) 