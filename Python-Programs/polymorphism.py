def calculate_area(shape, *args):
    if shape == "circle":
        return 3.14 * args[0] * args[0]
    elif shape == "rectangle":
        return args[0] * args[1]
    elif shape == "triangle":
        return 0.5 * args[0] * args[1]
    else:
        return "Invalid Shape"

print(calculate_area("circle",5))
print(calculate_area("rectangle",10,5))
print(calculate_area("triangle", 20, 5))