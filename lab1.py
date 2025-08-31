# Problem 1
import math

# Area of a Circle
r = int(5)
total = str (math.pi * r**2)
print("A is " + total)

# Volume of a Sphere
from fractions import Fraction
fr1 = Fraction(4, 3)
r = int(3)
total = str(fr1 * math.pi * r**3)
print("V is " + total)

# Hypotenuse of a Right-angled Triangle
a = int(3)
b = int(4)
total = str(math.hypot(a, b))
print("C is " + total)

#Problem 2
full_name = "Amelia Pappas"
print(len(full_name))

first_name = "Amelia"
last_name = "Pappas"
concatenated_name = first_name + " " + last_name
print(concatenated_name)

uppercase_name = full_name.upper()
lowercase_name = full_name.lower()
print(uppercase_name)
print(lowercase_name)

# Problem 3
age = 21
height_feet = 5.6
weight_pounds = 150
print(f"Data type of age: {type(age)}")
print(f"Data type of height: {type(height_feet)}")
print(f"Data type of weight: {type(weight_pounds)}")

# Calculate BMI
height_inches = height_feet * 12
bmi = (weight_pounds / (height_inches**2)) * 703
print("Your Body Mass Index (BMI) is " + str(bmi))