n = int(input("2"))
class_total = 0 

for i in range(n):
    total = 0

    for j in range(5):
        marks = int(input("80 90 70 60 100 50 60 70 80 90"))
        total = total + marks

    average = total / 5
    print("Student", i + 1, "Average =", average)
    class_total = class_total + total

class_average = class_total / (n * 5)
print("Class Average",class_average)    

