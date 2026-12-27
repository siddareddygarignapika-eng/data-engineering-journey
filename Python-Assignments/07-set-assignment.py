# SET DATATYPE ASSIGNMENT
# ======================

# SOLVED EXAMPLE
# --------------
# Question: Find the union of two sets
print("SOLVED EXAMPLE:")
print("Find the union of two sets")
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
union_set = set1.union(set2)
print(f"Set 1: {set1}")
print(f"Set 2: {set2}")
print(f"Union: {union_set}")

# ASSIGNMENT QUESTIONS
# ===================

# Question 1: Create a set of first 10 natural numbers
print("Question 1: Create a set of first 10 natural numbers")
# Your code here
first_10_natural = set()
for i in range(1,11):
  first_10_natural.add(i)
print(first_10_natural)

# Question 2: Add element 11 to set {1, 2, 3, 4, 5}
print("\nQuestion 2: Add element 11 to set {1, 2, 3, 4, 5}")
# Your code here
num = {1, 2, 3, 4, 5}
add_num = num.add(11)
print(num)

# Question 3: Remove element 3 from set {1, 2, 3, 4, 5, 6}
print("\nQuestion 3: Remove element 3 from set {1, 2, 3, 4, 5, 6}")
# Your code here
num = {1, 2, 3, 4, 5, 6}
remove_num = num.remove(3)
print(num)

# Question 4: Find the intersection of {1, 2, 3, 4, 5} and {4, 5, 6, 7, 8}
print("\nQuestion 4: Find the intersection of {1, 2, 3, 4, 5} and {4, 5, 6, 7, 8}")
# Your code here
set1 = {1, 2, 3, 4, 5} 
set2 = {4, 5, 6, 7, 8}
intersection_both_sets = set1 & set2
print(intersection_both_sets)

# Question 5: Find the difference between {1, 2, 3, 4, 5} and {4, 5, 6, 7, 8}
print("\nQuestion 5: Find the difference between {1, 2, 3, 4, 5} and {4, 5, 6, 7, 8}")
# Your code here
set1 = {1, 2, 3, 4, 5} 
set2 = {4, 5, 6, 7, 8}
difference_both_sets = set1 - set2
print(f"the difference between {1, 2, 3, 4, 5} and {4, 5, 6, 7, 8} is : {difference_both_sets}")

# Question 6: Check if 5 is in set {1, 2, 3, 4, 6, 7, 8}
print("\nQuestion 6: Check if 5 is in set {1, 2, 3, 4, 6, 7, 8}")
# Your code here
num = {1, 2, 3, 4, 6, 7, 8}
check = 5 in num 
print(check)

# Question 7: Find the length of set {'a', 'b', 'c', 'd', 'e'}
print("\nQuestion 7: Find the length of set {'a', 'b', 'c', 'd', 'e'}")
# Your code here
set_given = {'a', 'b', 'c', 'd', 'e'}
set_length = len(set_given)
print(set_length)

# Question 8: Create a set of vowels from string "hello world"
print("\nQuestion 8: Create a set of vowels from string 'hello world'")
# Your code here
sentence = "hello world"
vowels = "aeiou"
empty_set = set()
for i in sentence:
  if i in vowels:
    empty_set.add(i)
print(empty_set)

# Question 9: Remove duplicates from list [1, 2, 2, 3, 4, 4, 5, 6, 6, 7] using set
print("\nQuestion 9: Remove duplicates from list [1, 2, 2, 3, 4, 4, 5, 6, 6, 7] using set")
# Your code here
given_list = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7]
remove_duplicate = set(given_list)
print(remove_duplicate)

# Question 10: Check if {1, 2, 3} is a subset of {1, 2, 3, 4, 5, 6}
print("\nQuestion 10: Check if {1, 2, 3} is a subset of {1, 2, 3, 4, 5, 6}")
# Your code here 
num = {1, 2, 3} 
numbers = {1, 2, 3, 4, 5, 6}
is_check = num.issubset(numbers)
print(is_check)

