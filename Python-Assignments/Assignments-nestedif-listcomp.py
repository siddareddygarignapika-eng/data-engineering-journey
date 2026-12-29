# 1. Print the following pattern
# *
# * *
# * * *
# * * * *
for i in range(1,5):
  for j in range(i):
    print("*",end = ' ')
  print()

# 2. Print multiplication tables from 1 to 5
# Example:
# 1 x 1 = 1
# 1 x 2 = 2
# ...
# 2 x 1 = 2
# 2 x 2 = 4
for i in range(1,6):
  for j in range(1,11):
    print(f"{i} x {j} = {i*j}")
    
# 3. Print all pairs of numbers from two lists
# Expected output:
# (1, 10)
# (1, 20)
# (2, 10)
# (2, 20)
# (3, 10)
# (3, 20)
numbers1 = [1, 2, 3]
numbers2 = [10, 20]
for i in numbers1:
    for j in numbers2:
      print(f"{(i,j)}")

# 4. Print this number pattern
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5
for i in range(1,6):
  for j in range(1,i+1):
    print(j,end = ' ')
  print()

# 5. Find common elements between two lists
# Expected output:
# [3, 5, 7]
list1 = [1, 3, 5, 7, 9]
list2 = [2, 3, 5, 7, 10]
common = []
for i in list1:
  for j in list2:
    if i ==j:
      common.append(i)
print(common)

# 1. Square each number
numbers = [1, 2, 3, 4, 5, 6]
square = [i**2 for i in numbers]
print(square)

# 2. Multiply every number by 3
numbers = [10, 20, 30, 40, 50]
multiply = [i*3 for i in numbers]
print(multiply)

# 3. Convert all names into uppercase
names = ["john", "rahul", "lohit", "alice"]
upper_case = [i.upper() for i in names]
print(upper_case)

# 4. Find the cube of each number
numbers = [2, 4, 6, 8, 10]
cube = [i**3 for i in numbers]
print(cube)

# 5. Convert Celsius into Fahrenheit
# Formula: (Celsius * 9/5) + 32
temperatures = [0, 10, 20, 30, 40]
celsius = [(i*9/5) + 32 for i in temperatures]
print(celsius)

# 1. Extract only even numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even = [i for i in numbers if i%2 ==0]
print(even)

# 2. Extract numbers greater than 10
numbers = [12, 5, 25, 8, 40, 15, 3]
greater_10 = [i for i in numbers if i > 10]
print(greater_10)

# 3. Extract numbers divisible by 5 AND greater than 20
numbers = [10, 15, 20, 25, 30, 35, 40]
result = [i for i in numbers if i%5 ==0 and i>20]
print(result)

# 4. Extract names having more than 5 characters
names = ["Alice", "Bob", "Alexander", "John", "Christopher"]
result = [i for i in names if len(i) > 5]
print(result)

# 5. Extract marks greater than or equal to 60
marks = [45, 78, 32, 90, 56, 23, 88]
result = [i for i in marks if i >= 60]
print(result)

# 1. Replace even numbers with "Even"
#    Replace odd numbers with "Odd"
numbers = [1, 2, 3, 4, 5, 6]
even_odd = ["Even" if i%2==0 else "Odd" for i in numbers]
print(even_odd)

# 2. Replace negative numbers with 0
#    Keep positive numbers unchanged
numbers = [10, -5, 20, -8, 30, -2]
replace = [0 if i<0 else i for i in numbers]
print(replace)

# 3. Replace marks >= 60 with "Pass"
#    Replace marks < 60 with "Fail"
marks = [35, 75, 45, 90, 55, 80]
result = ["Pass" if i >= 60 else "Fail" for i in marks]
print(result)

# 4. Replace numbers > 20 with "High"
#    Replace remaining numbers with "Low"
numbers = [12, 25, 8, 40, 15, 60]
result = ["High" if i>20 else "Low" for i in numbers]
print(result)

# 5. Replace empty strings with "Unknown"
#    Keep remaining names unchanged
names = ["apple", "", "banana", "", "mango"]
result = ["Unknown" if i=="" else i for i in names]
print(result)

