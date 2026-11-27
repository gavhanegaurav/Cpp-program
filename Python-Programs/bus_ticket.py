#bus_ticket
name = input("Enter your name:")
bus = input("Enter bus number:")
source = input("Enter source:")
destination = input("Enter destination:")
ticket = input("Enter the ticket fare:")

print ("\n------Bus TIcket------")
print ("Name:",name)
print ("Bus number:",bus)
print ("Source:",source)
print ("Destination:",destination)
print ("Tcket Fare:",ticket)

city = input("\nEnter a city name to search:")

if city.lower() in destination.lower():
    print ("Ciry is present in destination")
else:
    print ("City is not present in the destination")    