def calculate_salary(monthly, anually):
    total_salary = monthly * anually
    return total_salary 
monthly = int(10000)
anually = int(12)

anual_average = calculate_salary(monthly, anually)
print (anual_average)