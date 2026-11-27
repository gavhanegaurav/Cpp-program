
EARTH_GRAVITY = 9.81
MOON_GRAVITY = 1.62


mass = float(input("Enter the mass of the object in kg: "))


earth_weight = mass * EARTH_GRAVITY
moon_weight = mass * MOON_GRAVITY


print("\nWeight on Earth =", earth_weight, "N")
print("Weight on Moon =", moon_weight, "N")