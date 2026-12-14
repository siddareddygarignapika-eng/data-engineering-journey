# Question: Calculate the sum of first 5 even numbers
print("Calculate the first 5 even numbers")
first_5_even = [2,4,6,8,10]
print(f"The first 5 even numbers are : {first_5_even}")
sum_even = sum(first_5_even)
print(f"The sum of even numbers : {sum_even}")
# ASSIGNMENT QUESTIONS
# ===================

# Question 1: Calculate the product of first 10 natural numbers
print("Question 1: Calculate the product of first 10 natural numbers")
# Your code here
first_10_natural_num = (1,2,3,4,5,6,7,8,9,10)
product = 1
for i in first_10_natural_num:
      product = product * i 
print(f"The product of first 10 natural numbers are : {product}")

# Question 2: Find the remainder when 156 is divided by 7
print("\nQuestion 2: Find the remainder when 156 is divided by 7")
# Your code here
num1 = 156
num2 = 7
remainder = num1 % num2
print(f"The remainder of given numbers :{remainder}")

# Question 3: Calculate the square of 25
print("\nQuestion 3: Calculate the square of 25")
# Your code here
number = 25
square_number = number * number 
print(f"The square of 25 is : {square_number}")

# Question 4: Find the cube root of 125
print("\nQuestion 4: Find the cube root of 125")
# Your code here
number = 125
cube_root = pow(125,1/3) # here we will get 4.99 but we need the rounded value
cube_root_25 = round(cube_root)
print(f"The cube root of 125 is : {cube_root_25}")

# Question 5: Calculate the sum of digits in number 12345
print("\nQuestion 5: Calculate the sum of digits in number 12345")
# Your code here
number = (1,2,3,4,5)
sum_num = sum(number)
print(f"The sum of digits in number 12345 is :{sum_num}")

# Question 6: Check if 97 is a prime number
print("\nQuestion 6: Check if 97 is a prime number")
# Your code here
num = 97
count = 0 
for i in range(1,num+1):   
   if(num % i == 0): # prime is divisible by it's own number and 1 so added the count as 2 
     count = count + 1
if count == 2:  
  print(f"The given number {num} is prime ")
else:
  print(f"The given number {num} is not a prime ")

# Question 7: Find the factorial of 8
print("\nQuestion 7: Find the factorial of 8")
# Your code here
num = 8 
product = 1
for i in range(1,num+1):
     product = product * i
print(f"The factorial of 8 is : {product}")

# Question 8: Calculate the average of numbers: 15, 23, 31, 42, 56
print("\nQuestion 8: Calculate the average of numbers: 15, 23, 31, 42, 56")
# Your code here
numbers = (15,23,31,42,56)
sum_numbers = sum(numbers)
average_numbers = sum_numbers / len(numbers)
print(f"The average of numbers: 15, 23, 31, 42, 56 is {average_numbers}")

# Question 9: Find the greatest common divisor (GCD) of 48 and 36
print("\nQuestion 9: Find the greatest common divisor (GCD) of 48 and 36")
# Your code here
a = 48
b = 36
for i in range(1,100):
    if (a%i == 0 and b%i == 0 ):
         gcd = i 
print(f"the greatest common divisor (GCD) of 48 and 36 is {gcd}")
       
# Question 10: Calculate the sum of first 20 odd numbers
print("\nQuestion 10: Calculate the sum of first 20 odd numbers")
# Your code here 
sum = 0 
for i in range (1,41):
     if(i%2 == 1):
        sum = sum + i
print(f"The sum of first 20 odd numbers is {sum}")
    
  

