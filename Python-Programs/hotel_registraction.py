# hotel reception and guest id verification 
name = input("Enter guest name:")
room = input("Enter room number:")
date = input("Enter check-in date:")
id = input("Enter guest id:")

print("\n---------HOTEL REGISTRATION CARD-----")
print("Guest name:",name)
print("Guest room number:",room)
print("Check-in date:",date)
print("Guest ID:",id)

if id.isdigit():
  print("Guest ID conatains only numbers")

else:
  print("Guest ID conatains other characters")  
