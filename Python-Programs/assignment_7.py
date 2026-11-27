def calculate_calories(carbs, fats, protien):
    calories = (carbs * 4) + (fats * 9) + (protien * 4)
    return calories 

carbs = float(input("Enter grams of carbs:"))
fats = float(input("Enter grams of fats:"))
protien = float(input("Enter grams of protien:"))

total = calculate_calories(carbs, fats, protien)

print("Total caloric intake:", total)