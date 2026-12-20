# TUPLE DATATYPE ASSIGNMENT
# ========================

# SOLVED EXAMPLE
# --------------
# Question: Find the sum and product of all elements in a tuple
print("SOLVED EXAMPLE:")
print("Find the sum and product of all elements in a tuple")
numbers = (2, 4, 6, 8, 10)
sum_tuple = sum(numbers)
product = 1
for num in numbers:
    product *= num
print(f"Tuple: {numbers}")
print(f"Sum: {sum_tuple}")
print(f"Product: {product}")
# ASSIGNMENT QUESTIONS
# ===================

# Question 1: Create a tuple of first 10 natural numbers
print("Question 1: Create a tuple of first 10 natural numbers")
# Your code here
first_10_natural = (1,2,3,4,5,6,7,8,9,10)
print(f"The first 10 natural numbers: {first_10_natural}")

# Question 2: Find the length of tuple (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print("\nQuestion 2: Find the length of tuple (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)")
# Your code here
num = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
length_num = len(num)
print(f"{length_num}")

# Question 3: Access the 3rd element from tuple ('a', 'b', 'c', 'd', 'e')
print("\nQuestion 3: Access the 3rd element from tuple ('a', 'b', 'c', 'd', 'e')")
# Your code here
alphabets = ('a', 'b', 'c', 'd', 'e')
access_3_element = alphabets[2]
print(f"{access_3_element}")

# Question 4: Find the maximum value in tuple (23, 45, 12, 67, 34, 89, 56)
print("\nQuestion 4: Find the maximum value in tuple (23, 45, 12, 67, 34, 89, 56)")
# Your code here
num = (23, 45, 12, 67, 34, 89, 56)
max_value = 0 
for i in num:
  if i > max_value:
    max_value = i 
print(f"{max_value}")

# Question 5: Count how many times 5 appears in (1, 5, 2, 5, 3, 5, 4, 5, 6)
print("\nQuestion 5: Count how many times 5 appears in (1, 5, 2, 5, 3, 5, 4, 5, 6)")
# Your code here
num = (1, 5, 2, 5, 3, 5, 4, 5, 6)
count_num = num.count(5)
print(f"{count_num}")

# Question 6: Create a tuple of mixed data types (integer, float, string, boolean)
print("\nQuestion 6: Create a tuple of mixed data types (integer, float, string, boolean)")
# Your code here
mixed_data = (12,123.4,"gnapika",True)
print(f"{mixed_data}")

# Question 7: Find the index of element 'python' in ('java', 'python', 'c++', 'javascript')
print("\nQuestion 7: Find the index of element 'python' in ('java', 'python', 'c++', 'javascript')")
# Your code here
data = ('java', 'python', 'c++', 'javascript')
python_index = data.index("python")
print(f"{python_index}")

# Question 8: Check if 25 exists in tuple (10, 20, 30, 40, 50)
print("\nQuestion 8: Check if 25 exists in tuple (10, 20, 30, 40, 50)")
# Your code here
num = (10, 20, 30, 40, 50)
num_count = num.count(25)
if num_count == 0:
   print("doesn't exists in tuple")
else:
  print("Exists in tuple")

# Question 9: Create a tuple of first 5 even numbers
print("\nQuestion 9: Create a tuple of first 5 even numbers")
# Your code here
first_5_even = (2,4,6,8,10)
print(f"{first_5_even}")

# Question 10: Find the average of numbers in tuple (15, 23, 31, 42, 56, 78)
print("\nQuestion 10: Find the average of numbers in tuple (15, 23, 31, 42, 56, 78)")
# Your code here 
numbers = (15, 23, 31, 42, 56, 78)
average_numbers = sum(numbers)/len(numbers)
print(f"{average_numbers}")
