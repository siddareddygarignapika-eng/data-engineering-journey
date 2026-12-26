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
numbers = []
for i in range(1,11):
   numbers.append(i * i)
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
num = [15, 23, 31, 42, 56, 78, 91]
sum_num = sum(num)
avg_num = sum_num / len(num)
print(f"The average of numbers are {avg_num}")

# Question 6: Create a list of first 15 Fibonacci numbers
print("\nQuestion 6: Create a list of first 15 Fibonacci numbers")
# Your code here
fibonacci_numbers = [0,1]
for i in range(13):
   next_number = fibonacci_numbers[-1] + fibonacci_numbers[-2]
   fibonacci_numbers.append(next_number)
print(f"list of first 15 Fibonacci numbers are: {fibonacci_numbers}")

# Question 7: Find the second largest number in [45, 67, 23, 89, 12, 34, 78]
print("\nQuestion 7: Find the second largest number in [45, 67, 23, 89, 12, 34, 78]")
# Your code here
largest_number = [45, 67, 23, 89, 12, 34, 78]
largest_number.sort(reverse = True)
largest_second = largest_number[1]
print(f"The second largest number is : {largest_second}")

# Question 8: Reverse the list [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("\nQuestion 8: Reverse the list [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]")
# Your code here
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
number_index = numbers[::-1]
print(f"Reverse list is {number_index}")

# Question 9: Count how many times 5 appears in [1, 5, 2, 5, 3, 5, 4, 5, 6]
print("\nQuestion 9: Count how many times 5 appears in [1, 5, 2, 5, 3, 5, 4, 5, 6]")
# Your code here
list_of_numbers = [1, 5, 2, 5, 3, 5, 4, 5, 6]
count = 0 
for i in list_of_numbers:
   if i == 5:
      count = count + 1
print(f"Count how many times 5 appears is : {count}")

# Question 10: Create a list of prime numbers between 1 and 50
print("\nQuestion 10: Create a list of prime numbers between 1 and 50")
# Your code here
prime_number = []
for num in range(2,51):
   count = 0 
   for i in range(1,num+1):
      if num%i == 0:
         count = count + 1
   if count == 2:
      prime_number.append(num)
print(prime_number)
         
# Question 11: Flatten nested list [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("\nQuestion 11: Flatten nested list [[1, 2, 3], [4, 5, 6], [7, 8, 9]]")
# Your code here
empty_list = []
given_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for i in given_list:
    empty_list.extend(i)
print(f"{empty_list}")

# Question 12: Find common elements between [1, 2, 3, 4, 5] and [4, 5, 6, 7, 8]
print("\nQuestion 12: Find common elements between [1, 2, 3, 4, 5] and [4, 5, 6, 7, 8]")
# Your code here
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
list3 = []
for i in list1:
   if i in list2:
      list3.append(i)
print(f"{list3}")

# Question 13: Create a list of lists: [[1, 2], [3, 4], [5, 6]]
print("\nQuestion 13: Create a list of lists: [[1, 2], [3, 4], [5, 6]]")
# Your code here
list_of_numbers = [[1, 2], [3, 4], [5, 6]]
print(f"list 1 : {list_of_numbers[0]}")
print(f"list 2 : {list_of_numbers[1]}")
print(f"list 3 : {list_of_numbers[2]}")

# Question 14: Find the sum of each sublist in [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("\nQuestion 14: Find the sum of each sublist in [[1, 2, 3], [4, 5, 6], [7, 8, 9]]")
# Your code here
list_of_digits = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for i in list_of_digits:
    print(sum(i))

# Question 15: Transpose the matrix [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("\nQuestion 15: Transpose the matrix [[1, 2, 3], [4, 5, 6], [7, 8, 9]]")
# Your code here
# example, when col = 0:
#row	col	matrix[row][col]
#0	0	1
#1	0	4
#2	0	7
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
transpose_matrix = []
for col in range(3):
   new_row= []
   for row in range(3):
      new_row.append(matrix[row][col])
   transpose_matrix.append(new_row)
print(f"{transpose_matrix}")

# Question 16: Find the maximum value in each sublist of [[1, 5, 3], [9, 2, 7], [4, 8, 6]]
print("\nQuestion 16: Find the maximum value in each sublist of [[1, 5, 3], [9, 2, 7], [4, 8, 6]]")
# Your code here
number= [[1, 5, 3], [9, 2, 7], [4, 8, 6]]
for i in number:
   max_value = i[0]
   for j in i:
      if j > max_value:
         max_value = j
   print(max_value)

# Question 17: Create a 3D list: [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
print("\nQuestion 17: Create a 3D list: [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]")
# Your code here
number = [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
print(f"The 3D list: {number}")

# Question 18: Find the sum of all elements in 3D list [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
print("\nQuestion 18: Find the sum of all elements in 3D list [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]")
# Your code here
numbers = [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
empty_list = []
for i in numbers:
   for j in i:
      for k in j:
         empty_list.append(k)
sum_list = sum(empty_list)
print(f"The sum of all elements : {sum_list}")

# Question 19: Extract all even numbers from nested list [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("\nQuestion 19: Extract all even numbers from nested list [[1, 2, 3], [4, 5, 6], [7, 8, 9]]")
# Your code here
number = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
empty_list = []
for i in number:
   for j in i :
      if j%2 == 0 :
         empty_list.append(j)
print(f"Extracted all even numbers are : {empty_list}")

# Question 20: Create a list of mixed data types: [1, "hello", 3.14, True, [1, 2, 3]]
print("\nQuestion 20: Create a list of mixed data types: [1, 'hello', 3.14, True, [1, 2, 3]]")
# Your code here
mixed_data = [1, 'hello', 3.14, True, [1, 2, 3],(1,2,3)]
print(f"{mixed_data}")

# Question 21: Find the length of each string in ["apple", "banana", "cherry", "date"]
print("\nQuestion 21: Find the length of each string in ['apple', 'banana', 'cherry', 'date']")
# Your code here
fruits = ['apple', 'banana', 'cherry', 'date']
length_fruits = []
for i in fruits:
   length_fruits.append(len(i))
print(length_fruits)
   
# Question 22: Create a list of tuples: [(1, 'a'), (2, 'b'), (3, 'c')]
print("\nQuestion 22: Create a list of tuples: [(1, 'a'), (2, 'b'), (3, 'c')]")
# Your code here
list_of_tuples = [(1, 'a'), (2, 'b'), (3, 'c')]
print(list_of_tuples)

# Question 23: Extract first element from each tuple in [(1, 'a'), (2, 'b'), (3, 'c')]
print("\nQuestion 23: Extract first element from each tuple in [(1, 'a'), (2, 'b'), (3, 'c')]")
# Your code here
list_of_numbers = [(1, 'a'), (2, 'b'), (3, 'c')]
empty_list =  []
for i in list_of_numbers:
   empty_list.append(i[0])
print(empty_list)

# Question 24: Create a list of dictionaries: [{'name': 'Alice', 'age': 25}, {'name': 'Bob', 'age': 30}]
print("\nQuestion 24: Create a list of dictionaries: [{'name': 'Alice', 'age': 25}, {'name': 'Bob', 'age': 30}]")
# Your code here
list_of_dict = [{'name': 'Alice', 'age': 25}, {'name': 'Bob', 'age': 30}]
print(list_of_dict)

# Question 25: Extract all 'name' values from list of dictionaries
print("\nQuestion 25: Extract all 'name' values from list of dictionaries")
# Your code here
list_of_dict = [{'name': 'Alice', 'age': 25}, {'name': 'Bob', 'age': 30}]
empty_list = []
for i in list_of_dict:
   empty_list.append(i['name'])
print(empty_list)

# Question 26: Find the person with maximum age in list of dictionaries
print("\nQuestion 26: Find the person with maximum age in list of dictionaries")
# Your code here
list_of_dict = [{'name': 'Alice', 'age': 25}, {'name': 'Bob', 'age': 30}]
max_age = 0 
person = ''
for i in list_of_dict:
   if i['age'] > max_age:
      max_age = i['age']
      person = i['name']
print(f"The person is :{person} with maximum age is: {max_age} in list of dictionaries")

# Question 27: Create a 4D list: [[[[1, 2], [3, 4]], [[5, 6], [7, 8]]], [[[9, 10], [11, 12]], [[13, 14], [15, 16]]]]
print("\nQuestion 27: Create a 4D list: [[[[1, 2], [3, 4]], [[5, 6], [7, 8]]], [[[9, 10], [11, 12]], [[13, 14], [15, 16]]]]")
# Your code here
list_of_4d = [[[[1, 2], [3, 4]], [[5, 6], [7, 8]]], [[[9, 10], [11, 12]], [[13, 14], [15, 16]]]]
print(list_of_4d)

# Question 28: Find the maximum value in 4D list
print("\nQuestion 28: Find the maximum value in 4D list")
# Your code here
list_of_4d = [[[[1, 2], [3, 4]], [[5, 6], [7, 8]]], [[[9, 10], [11, 12]], [[13, 14], [15, 16]]]]
max_value = 0 
for i in list_of_4d:
   for j in i:
      for k in j:
         for l in k:
            if l > max_value:
               max_value = l
print(f"The maximum value is: {max_value}")

# Question 29: Create a list of sets: [{1, 2, 3}, {4, 5, 6}, {7, 8, 9}]
print("\nQuestion 29: Create a list of sets: [{1, 2, 3}, {4, 5, 6}, {7, 8, 9}]")
# Your code here
list_of_sets = [{1,2,3},{4,5,6},{7,8,9}]
print(list_of_sets)

# Question 30: Find the union of all sets in list of sets
print("\nQuestion 30: Find the union of all sets in list of sets")
# Your code here
list_of_sets = [{1,2,3},{4,5,6},{7,8,9}]
list_of_set1 = list_of_sets[0]
list_of_set2 = list_of_sets[1]
list_of_set3 = list_of_sets[2]
list_of_union = list_of_set1 | list_of_set2 | list_of_set3
print(f"The union of all sets in list of sets is : {list_of_union}")

# Question 31: Create a list of complex numbers: [1+2j, 3+4j, 5+6j]
print("\nQuestion 31: Create a list of complex numbers: [1+2j, 3+4j, 5+6j]")
# Your code here
list_complex = [1+2j, 3+4j, 5+6j]
print(f"list of complex numbers: {list_complex}")

# Question 32: Find the magnitude of each complex number in list
print("\nQuestion 32: Find the magnitude of each complex number in list")
# Your code here
list_complex = [1+2j, 3+4j, 5+6j]
list_magnitude = []
for i in list_complex:
   list_magnitude.append(abs(i))
print(f"The magnitude of each complex number in list is : {list_magnitude}")

# Question 33: Create a nested list with different levels: [1, [2, 3], [4, [5, 6]], 7]
print("\nQuestion 33: Create a nested list with different levels: [1, [2, 3], [4, [5, 6]], 7]")
# Your code here
nested_list = [1, [2, 3], [4, [5, 6]], 7]
print(f"{nested_list}")

# Question 34: Count the depth of nesting in [1, [2, 3], [4, [5, 6]], 7]
print("\nQuestion 34: Count the depth of nesting in [1, [2, 3], [4, [5, 6]], 7]")
# Your code here
depth_list = [1, [2, 3], [4, [5, 6]], 7]
count = 1
for i in depth_list:
   if type(i) == list :
      count = 2
      for j in i:
         if type(j) == list:
            count = 3
            for k in j:
               if type(k) == list:
                  count = 4
print(count)

# Question 35: Create a list of functions: [len, str, int, float]
print("\nQuestion 35: Create a list of functions: [len, str, int, float]")
# Your code here
list_functions = [len, str, int, float]
print(list_functions)

# Question 36: Apply each function in list to string "123"
print("\nQuestion 36: Apply each function in list to string '123'")
# Your code here
list_functions = [len, str, int, float]
data = '123'
for i in list_functions:
    print(i(data))

# Question 37: Create a list of lambda functions: [lambda x: x*2, lambda x: x**2, lambda x: x+1]
print("\nQuestion 37: Create a list of lambda functions: [lambda x: x*2, lambda x: x**2, lambda x: x+1]")
# Your code here
list_lamda = [lambda x: x*2, lambda x: x**2, lambda x: x+1]
print(list_lamda)

# Question 38: Apply each lambda function to 5
print("\nQuestion 38: Apply each lambda function to 5")
# Your code here
list_lamda = [lambda x: x*2, lambda x: x**2, lambda x: x+1]
for i in list_lamda:
   print(i(5))
   
# Question 39: Create a list of classes: [list, dict, set, tuple]
print("\nQuestion 39: Create a list of classes: [list, dict, set, tuple]")
# Your code here
list_class = [list, dict, set, tuple]
print(list_class)

# Question 40: Create instances of each class in list
print("\nQuestion 40: Create instances of each class in list")
# Your code here
#instance mean how your creating empty classes
list_class = [list, dict, set, tuple]
for i in list_class:
   print(i())

# Question 41: Create a list of None values: [None, None, None, None]
print("\nQuestion 41: Create a list of None values: [None, None, None, None]")
# Your code here
list_none = [None, None, None, None]
print(list_none)

# Question 42: Replace all None values with 0 in list
print("\nQuestion 42: Replace all None values with 0 in list")
# Your code here
list_none = [None, None, None, None]
new_list = []
for i in list_none:
   if i == None:
      new_list.append(0)
   else:
      new_list.append(i)
print(new_list)

# Question 43: Create a list of boolean values: [True, False, True, False]
print("\nQuestion 43: Create a list of boolean values: [True, False, True, False]")
# Your code here
list_boolean = [True, False, True, False]
print(list_boolean)

# Question 44: Count True values in boolean list
print("\nQuestion 44: Count True values in boolean list")
# Your code here
list_boolean = [True, False, True, False]
count = 0 
for i in list_boolean:
   if i == True:
      count+=1
print(count)

# Question 45: Create a list of ranges: [range(3), range(5), range(2)]
print("\nQuestion 45: Create a list of ranges: [range(3), range(5), range(2)]")
# Your code here
list_range = [range(3), range(5), range(2)]
print(list_range)

# Question 46: Convert each range to list
print("\nQuestion 46: Convert each range to list")
# Your code here
list_range = [range(3), range(5), range(2)]
empty_range = []
for i in list_range:
   empty_range.append(list(i))
print(empty_range)

# Question 47: Create a list of generators: [(x for x in range(3)), (x for x in range(5))]
print("\nQuestion 47: Create a list of generators: [(x for x in range(3)), (x for x in range(5))]")
# Your code here
list_generator  = [(x for x in range(3)), (x for x in range(5))]
print(list_generator)

# Question 48: Convert each generator to list
print("\nQuestion 48: Convert each generator to list")
# Your code here
list_generator  = [(x for x in range(3)), (x for x in range(5))]
empty_generator = []
for i in list_generator:
   empty_generator.append(list(i))
print(empty_generator)

# Question 49: Create a list of iterators: [iter([1, 2, 3]), iter([4, 5, 6])]
print("\nQuestion 49: Create a list of iterators: [iter([1, 2, 3]), iter([4, 5, 6])]")
# Your code here
list_iterators = [iter([1, 2, 3]), iter([4, 5, 6])]
print(list_iterators)

# Question 50: Extract all elements from each iterator
print("\nQuestion 50: Extract all elements from each iterator")
# Your code here 
list_iterators = [iter([1, 2, 3]), iter([4, 5, 6])]
list_elements = []
for i in list_iterators:
   list_elements.append(list(i))
print(list_elements)


