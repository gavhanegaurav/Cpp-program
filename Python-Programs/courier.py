#courier 
Sendername = input("Enter Sender name:")
Receivername = input("Enter Receiver name:")
ParcelType = input("Enter the type of the parcel")
Location = input("Enter the location:")
code = input ("Enter the parcel code:")

print ("\n------CoureierReceipt-------")
print ("Sender name :",Sendername)
print ("Reciver name:",Receivername)
print ("Parcel type:",ParcelType)
print ("Location:",Location)
print ("Parcel code:",code)

letters = 0
digits = 0
for ch in code:
    if ch.isdigit():
        digits += 1

    elif ch.isalpha():
        letters +=1

print("\nThe number of letters in the code is:",letters)
print("The number of digits in the code is:",digits)

    
    


