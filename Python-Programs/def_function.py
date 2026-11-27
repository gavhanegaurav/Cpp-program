def calculate_calories(carbs, fats, protiens):
    total = carbs*4 + fats*9 + protiens*4
    return total

result = calculate_calories(50, 10, 20)
print(result)