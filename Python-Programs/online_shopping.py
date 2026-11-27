# online_shopping 
name = input("Enter your name:")
product_n = input("Enter the product name:")
quantity = int(input("Enter the quantity of the product:"))
price = float(input("Enter the price of thr product:"))
code = input("Enter product code ")

total = quantity*price

print ("\n----------ShoppingInvoice-----------\n")
print ("Name",name)
print ("Product",product_n)
print ("Quantity",quantity)
print ("Price",price)
print ("Total price",total)

if code.startswith("PROD"):
    print ("Product code starts with PROD")

else:
    print ("Product code does not starts with PROD")    