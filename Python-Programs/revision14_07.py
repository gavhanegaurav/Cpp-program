num1= 10
num2= 20
print(num1 + num2)
print(f"The sum of {num1} and {num2} is {num1 + num2}")

num1= int(input("Enter number1:"))
num2= int(input("Enter number2:"))
print(num1 - num2)
print(f"the difference of {num1} and {num2} is {num1 - num2}")

#Account details and eligibility for loan 
name= input("Enter your name ")
accnum= int(input("Enter your account number"))
loanamt= int(input("Enter Needed Loan Amount"))
if loanamt>=10000:
    print("Eligible for loan")
else:
    print("Not Eligible for loan")
