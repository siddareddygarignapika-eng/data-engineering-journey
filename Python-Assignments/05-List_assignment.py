# SOLVED EXAMPLE
# --------------
# Question: Find the maximum and minimum values in a list
print("SOLVED EXAMPLE:")
print("Find the maximum and minimum values in a list")
numbers = [23, 45, 12, 67, 34, 89, 56]
max_val = max(numbers)
min_val = min(numbers)
print(f"List: {numbers}")
print(f"Maximum: {max_val}")
print(f"Minimum: {min_val}")
# ASSIGNMENT QUESTIONS (50 QUESTIONS)
# ==================================

# Question 1: Create a list of first 10 square numbers
print("Question 1: Create a list of first 10 square numbers")
# Your code here
numbers = [1,4,9,16,25,36,49,64,81,100]
print(f"list of first 10 square numbers are: {numbers}")

# Question 2: Find the sum of all even numbers in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("\nQuestion 2: Find the sum of all even numbers in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]")
# Your code here
even_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
sum = 0 
for i in even_numbers:
   if i%2 == 0 :
     sum = sum + i 
print(f"the sum of all even numbers in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] is:{sum}")

# Question 3: Remove duplicates from [1, 2, 2, 3, 4, 4, 5, 6, 6, 7]
print("\nQuestion 3: Remove duplicates from [1, 2, 2, 3, 4, 4, 5, 6, 6, 7]")
# Your code here
numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7]
previous_number = []
for i in numbers:
  if i not in previous_number :
     previous_number.append(i) 
print(f"Remove duplicates from [1, 2, 2, 3, 4, 4, 5, 6, 6, 7]: {previous_number}")

# Question 4: Sort the list [64, 34, 25, 12, 22, 11, 90] in descending order
print("\nQuestion 4: Sort the list [64, 34, 25, 12, 22, 11, 90] in descending order")
# Your code here
numbers = [64, 34, 25, 12, 22, 11, 90]
numbers.sort(reverse = True)
print(f"In descending order is :{numbers}")

# Question 5: Find the average of numbers in [15, 23, 31, 42, 56, 78, 91]
print("\nQuestion 5: Find the average of numbers in [15, 23, 31, 42, 56, 78, 91]")
# Your code here
num = [15, 23, 31, 42, 56, 78, 91]"
sum_num = sum(num)
avg_num = sum_num / len(num)
print(f"The average of numbers are {avg_num}")
    
    
