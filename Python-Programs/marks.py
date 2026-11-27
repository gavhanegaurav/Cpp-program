def calculate_marks(a, b, c, d, e,):
    total = a + b + c + d+ e
    average = total / 5
    if average>= 75:
       grade = "A"

    elif average >= 60:
        grade = "B"

    elif average >= 40:
        grade = "C"

    else :
        grade = "F"

    return total, average, grade 

a = int(50)
b = int(30)
c = int(65)
d = int(80)
e = int(20)

marks = calculate_marks(a, b, c, d, e)
print (marks)