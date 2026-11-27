def amount(price, discount_rate):
    rate = price *  discount_rate / 100
    final = price - rate 
    return rate , final
price = int(float(1000))
discount_rate = int(float(10))

total = amount(price, discount_rate)
print (total[1])