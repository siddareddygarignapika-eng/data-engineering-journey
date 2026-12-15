# COMPLEX DATATYPE ASSIGNMENT
# ==========================

# SOLVED EXAMPLE
# --------------
# Question: Create a complex number and find its conjugate
print("SOLVED EXAMPLE:")
print("Create a complex number and find its conjugate")
z = 3 + 4j
conjugate = z.conjugate()
magnitude = abs(z)
print(f"Complex number: {z}")
print(f"Conjugate: {conjugate}")
print(f"Magnitude: {magnitude}")

# ASSIGNMENT QUESTIONS
# ===================

# Question 1: Create complex number 5 + 3j
print("Question 1: Create complex number 5 + 3j")
# Your code here
a = 5 + 3j
print(f"Complex number: {a}")


# Question 2: Find the real part of complex number 7 - 2j
print("\nQuestion 2: Find the real part of complex number 7 - 2j")
# Your code here
num = 7-2j
real_part = num.real 
print(f" The real part of complex number 7 - 2j is {real_part}")

# Question 3: Find the imaginary part of complex number 4 + 6j
print("\nQuestion 3: Find the imaginary part of complex number 4 + 6j")
# Your code here
num = 4+6j
imag_part = num.imag
print(f"The imaginary part of complex number 4 + 6j is : {imag_part}")

# Question 4: Add two complex numbers: (3 + 2j) and (1 + 4j)
print("\nQuestion 4: Add two complex numbers: (3 + 2j) and (1 + 4j)")
# Your code here
num1 = 3 + 2j
num2 = 1 + 4j
addition = (num1) + (num2)
print(f"Add two complex numbers: (3 + 2j) and (1 + 4j) is {addition}")

# Question 6: Find the magnitude of complex number 6 + 8j
print("\nQuestion 6: Find the magnitude of complex number 6 + 8j")
# Your code here
# z = sqrt(a^2 + b^2)
z = 6+8j
magnitude = abs(z)
print(f"The magnitude of complex number 6 + 8j is : {magnitude}")

# Question 7: Find the conjugate of complex number 5 - 7j
print("\nQuestion 7: Find the conjugate of complex number 5 - 7j")
# Your code here
# formula = complex.conjugate()
a = 5-7j
conj = a.conjugate()
print(f"The conjugate of complex number 5 - 7j is {conj}")

# Question 8: Subtract complex numbers: (10 + 5j) - (3 + 2j)
print("\nQuestion 8: Subtract complex numbers: (10 + 5j) - (3 + 2j)")
# Your code here
num1 = 10 + 5j
num2 = 3 + 2j
subtract = (num1) - (num2)
print(f"Subtract complex numbers: (10 + 5j) - (3 + 2j) is : {subtract}")

# Question 9: Divide complex numbers: (8 + 6j) / (2 + 1j)
print("\nQuestion 9: Divide complex numbers: (8 + 6j) / (2 + 1j)")
# Your code here
num1 = 8 + 6j
num2 = 2 + 1j
result = (num1) / (num2)
print(f"Divide complex numbers: (8 + 6j) / (2 + 1j) is : {result}")

# Question 10: Find the phase angle of complex number 1 + 1j
print("\nQuestion 10: Find the phase angle of complex number 1 + 1j")
# Your code here 
#built-in method cmath.phase().
# 0(theta) = tan^{-1}(b/a)
import math
import cmath
num = 1 + 1j
phase = cmath.phase(num)
degree = math.degrees(phase)
print(f"The phase angle of complex number 1 + 1j is : {degree}")
