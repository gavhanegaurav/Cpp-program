def BMI(height, weight):
    bmi = weight / (height * height)
    if bmi>= 18.5:
        category ="under weight"
    elif bmi >= 25.5:
        category = "normal"
    elif bmi >= 65.5:
        category = "Weight"
    elif bmi >= 85.5:
        category = "Over weight"
    else :
        category = "Obese"

    return bmi , category
weight = int(float(86.5))
height = int(float(175.6))

Total_bmi = BMI(height, weight)
print (Total_bmi)