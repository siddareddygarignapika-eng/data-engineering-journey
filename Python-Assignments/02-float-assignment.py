# FLOAT DATATYPE ASSIGNMENT
# =========================

# SOLVED EXAMPLE
# --------------
# Question: Calculate the area of a circle with radius 5.5
print("SOLVED EXAMPLE:")
print("Calculate the area of a circle with radius 5.5")
import math
radius = 5.5
area = math.pi * radius ** 2
print(f"The area of a circle with radius 5.5 is {area}")

# ASSIGNMENT QUESTIONS
# ===================

# Question 1: Calculate the average of 3.14, 2.718, 1.618, 0.577
print("Question 1: Calculate the average of 3.14, 2.718, 1.618, 0.577")
# Your code here
num = [3.14,2.718,1.618,0.577]
sum_num = sum(num)
average_numbers = sum_num / len(num)
print(f"The average of 3.14, 2.718, 1.618, 0.57 is :{average_numbers}")

# Question 2: Convert 98.6 Fahrenheit to Celsius (F = C * 9/5 + 32)
print("\nQuestion 2: Convert 98.6 Fahrenheit to Celsius")
# Your code here
# formula F-32 = C*9/5
# (f-32) / 1.8 = C
Fahrenheit = 98.6
Celsius = round((98.6 - 32) / 1.8) # using round to get nearest value 
print(f"98.6 Fahrenheit to Celsius is: {Celsius}")

# Question 3: Calculate the compound interest on $1000 at 5.5% for 3 years
print("\nQuestion 3: Calculate compound interest on $1000 at 5.5% for 3 years")
# Your code here
#formula B = P(1+r)^t
Principle = 1000
time = 3 
Percent = 5.5/100
add = (1+Percent)
Power_value = pow(add,time)
Balance = Principle * Power_value
# formula Compound interest = Balance - Principle
Compound_interest = Balance - Principle
print(f"The compound interest on $1000 at 5.5% for 3 years is: {Compound_interest}")

# Question 4: Find the hypotenuse of a right triangle with sides 3.5 and 4.2
print("\nQuestion 4: Find the hypotenuse of a right triangle with sides 3.5 and 4.2")
# Your code here
# Hypotenuse square = opposite square + adjacent square
Opposite_side = 3.5 * 3.5
Adjacent_side = 4.2 * 4.2
hypotenuse = pow((Opposite_side + Adjacent_side),0.5)
print(f"The hypotenuse of a right triangle with sides 3.5 and 4.2 is : {hypotenuse}")

# Question 5: Calculate the volume of a sphere with radius 7.8
print("\nQuestion 5: Calculate the volume of a sphere with radius 7.8")
# Your code here
#V = 4/3 π r^3
import math
radius = 7.8
volume =  ((4/3) * (math.pi) * (radius ** 3))
print(f"The volume of a sphere with radius 7.8 is : {volume}")

# Question 6: Round 3.14159 to 3 decimal places
print("\nQuestion 6: Round 3.14159 to 3 decimal places")
# Your code here
round_number = round(3.14159,3)
print(f"Round 3.14159 to 3 decimal places is : {round_number}")

# Question 7: Calculate the percentage: 45 out of 67
print("\nQuestion 7: Calculate the percentage: 45 out of 67")
# Your code here
# (obtain value / total value) * 100
percentage = (45/67) * 100
print(f"The percentage: 45 out of 67 is :{percentage}")

# Question 8: Find the square root of 23.456
print("\nQuestion 8: Find the square root of 23.456")
# Your code here
number = 23.456
square_root = pow(number,0.5)
print(f"The square root of 23.456 is: {square_root}")

# Question 9: Calculate the simple interest: Principal=2500, Rate=6.5%, Time=2.5 years
print("\nQuestion 9: Calculate simple interest: Principal=2500, Rate=6.5%, Time=2.5 years")
# Your code here
# formula simple interest = Principal * interest Rate * Time
P = 2500
Rate = 6.5 / 100
Time = 2.5
simple_interest = P * Rate * Time
print(f"simple interest: Principal=2500, Rate=6.5%, Time=2.5 years is: {simple_interest}")

# Question 10: Convert 45.7 degrees to radians
print("\nQuestion 10: Convert 45.7 degrees to radians")
# Your code here 
# formula Multiply the angle in degrees by (π / 180)
import math
radians = 45.7 * (math.pi/180)
print(f"Convert 45.7 degrees to radians is : {radians}")
