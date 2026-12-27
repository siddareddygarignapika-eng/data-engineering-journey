# DICTIONARY DATATYPE ASSIGNMENT - 50 QUESTIONS
# ============================================

# SOLVED EXAMPLE
# --------------
# Question: Find the key with maximum value in a dictionary
print("SOLVED EXAMPLE:")
print("Find the key with maximum value in a dictionary")
scores = {'Alice': 85, 'Bob': 92, 'Charlie': 78, 'Diana': 95, 'Eve': 88}
max_key = max(scores, key=scores.get)
max_value = scores[max_key]
print(f"Dictionary: {scores}")
print(f"Key with maximum value: {max_key}")
print(f"Maximum value: {max_value}")

# ASSIGNMENT QUESTIONS (50 QUESTIONS)
# ==================================

# Question 1: Create a dictionary of student names and their ages
print("Question 1: Create a dictionary of student names and their ages")
# Your code here
students = {'Gnapika' : 24,'Naveena' :25,'Kavya':27,'Ravi':28}
print(f"The dictionary of student names and their ages is: {students}")

# Question 2: Add a new key-value pair to dictionary {'a': 1, 'b': 2, 'c': 3}
print("\nQuestion 2: Add a new key-value pair to dictionary {'a': 1, 'b': 2, 'c': 3}")
# Your code here
pairs = {'a': 1, 'b': 2, 'c': 3}
pairs['d'] = 4
print(F"After adding a new key-value pair to dictionary is : {pairs}")

# Question 3: Get all keys from dictionary {'name': 'John', 'age': 25, 'city': 'New York'}
print("\nQuestion 3: Get all keys from dictionary {'name': 'John', 'age': 25, 'city': 'New York'}")
# Your code here
data = {'name': 'John', 'age': 25, 'city': 'New York'}
data_keys = list(data.keys())
print(f"all the keys from dictionary is : {data_keys}")

# Question 4: Get all values from dictionary {'python': 3, 'java': 2, 'c++': 1}
print("\nQuestion 4: Get all values from dictionary {'python': 3, 'java': 2, 'c++': 1}")
# Your code here
course = {'python': 3, 'java': 2, 'c++': 1}
course_value = list(course.values())
print(f"all the values from dictionary is : {course_value}")

# Question 5: Check if key 'age' exists in {'name': 'Alice', 'age': 30, 'city': 'London'}
print("\nQuestion 5: Check if key 'age' exists in {'name': 'Alice', 'age': 30, 'city': 'London'}")
# Your code here
student = {'name': 'Alice', 'age': 30, 'city': 'London'}
check = 'age' in student
print(f"{check}")

# Question 6: Remove key 'temp' from {'a': 1, 'b': 2, 'temp': 3, 'c': 4}
print("\nQuestion 6: Remove key 'temp' from {'a': 1, 'b': 2, 'temp': 3, 'c': 4}")
# Your code here
data = {'a': 1, 'b': 2, 'temp': 3, 'c': 4}
data_remove = data.pop('temp')
print(f"After removing the key : {data}")

# Question 7: Find the sum of all values in {'math': 85, 'science': 92, 'english': 78}
print("\nQuestion 7: Find the sum of all values in {'math': 85, 'science': 92, 'english': 78}")
# Your code here
subject = {'math': 85, 'science': 92, 'english': 78}
subject_values = subject.values()
sum = 0 
for i in subject_values:
  sum = sum + i 
print(f"The sum of all values is {sum}")

# Question 8: Create a dictionary with squares of numbers 1 to 5
print("\nQuestion 8: Create a dictionary with squares of numbers 1 to 5")
# Your code here
squares = {}
for i in range(1,6):
  squares[i] = i * i 
print(f"The dictionary with squares of numbers 1 to 5 is : {squares}")

# Question 9: Count frequency of each character in string "hello"
print("\nQuestion 9: Count frequency of each character in string 'hello'")
# Your code here
char = 'hello'
frequency = {}
for i in char:
  if i in frequency:
    frequency[i] = frequency[i] + 1
  else:
    frequency[i] = 1
print(frequency)

# Question 10: Merge two dictionaries {'a': 1, 'b': 2} and {'c': 3, 'd': 4}
print("\nQuestion 10: Merge two dictionaries {'a': 1, 'b': 2} and {'c': 3, 'd': 4}")
# Your code here
data1 = {'a': 1, 'b': 2} 
data1.update({'c': 3, 'd': 4})
print(f"Afte Merge two dictionaries {'a': 1, 'b': 2} and {'c': 3, 'd': 4} is : {data1}")

# Question 11: Create a nested dictionary: {'person': {'name': 'Alice', 'age': 25}}
print("\nQuestion 11: Create a nested dictionary: {'person': {'name': 'Alice', 'age': 25}}")
# Your code here
student_details = {'person':{'name':'Alice','age':25}}
print(student_details)

# Question 12: Access nested value 'name' from {'person': {'name': 'Alice', 'age': 25}}
print("\nQuestion 12: Access nested value 'name' from {'person': {'name': 'Alice', 'age': 25}}")
# Your code here
student_details = {'person':{'name':'Alice','age':25}}
print(student_details['person']['name'])

# Question 13: Create a dictionary with list values: {'fruits': ['apple', 'banana'], 'colors': ['red', 'blue']}
print("\nQuestion 13: Create a dictionary with list values: {'fruits': ['apple', 'banana'], 'colors': ['red', 'blue']}")
# Your code here
fruit = {'fruits': ['apple', 'banana'], 'colors': ['red', 'blue']}
print(fruit)

# Question 14: Add 'orange' to the 'fruits' list in nested dictionary
print("\nQuestion 14: Add 'orange' to the 'fruits' list in nested dictionary")
# Your code here
fruit = {'fruits': ['apple', 'banana'], 'colors': ['red', 'blue']}
fruit['fruits'].append('orange')
print(f"after adding orange is: {fruit}")

# Question 15: Create a dictionary with tuple values: {'coordinates': (10, 20), 'rgb': (255, 0, 0)}
print("\nQuestion 15: Create a dictionary with tuple values: {'coordinates': (10, 20), 'rgb': (255, 0, 0)}")
# Your code here
values = {'coordinates': (10, 20), 'rgb': (255, 0, 0)}
print(values)

# Question 16: Extract first coordinate from nested tuple
print("\nQuestion 16: Extract first coordinate from nested tuple")
# Your code here
values = {'coordinates': (10, 20), 'rgb': (255, 0, 0)}
print(values['coordinates'][0])

# Question 17: Create a dictionary with set values: {'vowels': {'a', 'e', 'i'}, 'consonants': {'b', 'c', 'd'}}
print("\nQuestion 17: Create a dictionary with set values: {'vowels': {'a', 'e', 'i'}, 'consonants': {'b', 'c', 'd'}}")
# Your code here
consonants_vowels = {'vowels': {'a', 'e', 'i'}, 'consonants': {'b', 'c', 'd'}}
print(consonants_vowels)

# Question 18: Add 'o' to vowels set in nested dictionary
print("\nQuestion 18: Add 'o' to vowels set in nested dictionary")
# Your code here
consonants_vowels = {'vowels': {'a', 'e', 'i'}, 'consonants': {'b', 'c', 'd'}}
consonants_vowels['vowels'].add('o')
print(f"after adding 'o' to vowels set is {consonants_vowels}")

# Question 19: Create a 3-level nested dictionary: {'company': {'department': {'employee': {'name': 'John', 'id': 123}}}}
print("\nQuestion 19: Create a 3-level nested dictionary: {'company': {'department': {'employee': {'name': 'John', 'id': 123}}}}")
# Your code here
nested_dict = {'company': {'department': {'employee': {'name': 'John', 'id': 123}}}}
print(nested_dict)

# Question 20: Access employee name from 3-level nested dictionary
print("\nQuestion 20: Access employee name from 3-level nested dictionary")
# Your code here
nested_dict = {'company': {'department': {'employee': {'name': 'John', 'id': 123}}}}
print(nested_dict['company']['department']['employee']['name'])

# Question 21: Create a dictionary with mixed data types: {'int': 42, 'float': 3.14, 'str': 'hello', 'bool': True}
print("\nQuestion 21: Create a dictionary with mixed data types: {'int': 42, 'float': 3.14, 'str': 'hello', 'bool': True}")
# Your code here
mixed_data = {'int': 42, 'float': 3.14, 'str': 'hello', 'bool': True}
print(mixed_data)

# Question 22: Check data type of each value in mixed dictionary
print("\nQuestion 22: Check data type of each value in mixed dictionary")
# Your code here
mixed_data = {'int': 42, 'float': 3.14, 'str': 'hello', 'bool': True}
for i in mixed_data.keys():
  print(f"{i},{type(mixed_data[i])}")

# Question 23: Create a dictionary with function values: {'len': len, 'str': str, 'int': int}
print("\nQuestion 23: Create a dictionary with function values: {'len': len, 'str': str, 'int': int}")
# Your code here
fun = {'len': len, 'str': str, 'int': int}
print(fun)

# Question 24: Apply each function to "123" using dictionary
print("\nQuestion 24: Apply each function to '123' using dictionary")
# Your code here
fun = {'len': len, 'str': str, 'int': int}
a = '123'
empty_dict = {}
for i in fun:
  empty_dict[i] = fun[i](a)
print(empty_dict)

# Question 25: Create a dictionary with lambda functions: {'double': lambda x: x*2, 'square': lambda x: x**2}
print("\nQuestion 25: Create a dictionary with lambda functions: {'double': lambda x: x*2, 'square': lambda x: x**2}")
# Your code here
lamda = {'double': lambda x: x*2, 'square': lambda x: x**2}
print(lamda)

# Question 26: Apply each lambda function to 5
print("\nQuestion 26: Apply each lambda function to 5")
# Your code here
lamda = {'double': lambda x: x*2, 'square': lambda x: x**2}
empty_lamda = {}
for i in lamda:
  empty_lamda[i] = lamda[i](5)
print(empty_lamda)

# Question 27: Create a dictionary with class values: {'list': list, 'dict': dict, 'set': set}
print("\nQuestion 27: Create a dictionary with class values: {'list': list, 'dict': dict, 'set': set}")
# Your code here
class_value =  {'list': list, 'dict': dict, 'set': set}
print(class_value)

# Question 28: Create instances using class dictionary
print("\nQuestion 28: Create instances using class dictionary")
# Your code here
class_value =  {'list': list, 'dict': dict, 'set': set}
empty_value = {}
for i in class_value:
  empty_value[i] = class_value[i]()
print(empty_value)

# Question 29: Create a dictionary with None values: {'a': None, 'b': None, 'c': None}
print("\nQuestion 29: Create a dictionary with None values: {'a': None, 'b': None, 'c': None}")
# Your code here
values = {'a': None, 'b': None, 'c': None}
print(values)

# Question 30: Replace all None values with 0
print("\nQuestion 30: Replace all None values with 0")
# Your code here
values = {'a': None, 'b': None, 'c': None}
for i in values.keys():
  values[i] = 0 
print(values)

#Question 31: Create a dictionary with boolean values: {'is_active': True, 'is_admin': False}
print("\nQuestion 31: Create a dictionary with boolean values: {'is_active': True, 'is_admin': False}")
# Your code here
bool = {'is_active': True, 'is_admin': False}
print(bool)

# Question 32: Count True values in boolean dictionary
print("\nQuestion 32: Count True values in boolean dictionary")
# Your code here
bool = {'is_active': True, 'is_admin': False}
count = 0 
for i in bool.values():
  if i == True:
    count+=1
print(count)

# Question 33: Create a dictionary with complex numbers: {'z1': 3+4j, 'z2': 1+2j}
print("\nQuestion 33: Create a dictionary with complex numbers: {'z1': 3+4j, 'z2': 1+2j}")
# Your code here
complex_dict = {'z1': 3+4j, 'z2': 1+2j}
print(complex_dict)

#Question 34: Find magnitude of each complex number
print("\nQuestion 34: Find magnitude of each complex number")
# Your code here
complex_dict = {'z1': 3+4j, 'z2': 1+2j}
empty_dict = {}
for i in complex_dict:
  empty_dict[i] = abs(complex_dict[i])
print(empty_dict)

# Question 35: Create a 4-level nested dictionary
print("\nQuestion 35: Create a 4-level nested dictionary")
# Your code here
integer = {'details' : 
             {'students' : 
                 {'student1': 
                    {'name' : 'Gnapika',
                     'age' : 24,
                     'gender' :'f'
                    }
                 }
             }
          }
print(integer)

# Question 36: Access deepest value in 4-level nested dictionary
print("\nQuestion 36: Access deepest value in 4-level nested dictionary")
# Your code here
integer = {'details' : 
             {'students' : 
                 {'student1': 
                    {'name' : 'Gnapika',
                     'age' : 24,
                     'gender' :'f'
                    }
                 }
             }
          }
print(integer['details']['students']['student1']['name'])

# Question 37: Create a dictionary with range values: {'r1': range(3), 'r2': range(5)}
print("\nQuestion 37: Create a dictionary with range values: {'r1': range(3), 'r2': range(5)}")
# Your code here
range_dict = {'r1': range(3), 'r2': range(5)}
print(range_dict)

# Question 38: Convert each range to list
print("\nQuestion 38: Convert each range to list")
# Your code here
range_dict = {'r1': range(3), 'r2': range(5)}
empty_dict = {}
for i in range_dict:
  empty_dict[i] = list(range_dict[i])
print(empty_dict)

# Question 39: Create a dictionary with generator values
print("\nQuestion 39: Create a dictionary with generator values")
# Your code here
generator_dict = {
    'g1': (x for x in range(3)),
    'g2': (x for x in range(5))
}
print(generator_dict)

# Question 40: Convert each generator to list
print("\nQuestion 40: Convert each generator to list")
# Your code here
for i in generator_dict:
   print(list(generator_dict[i]))

# Question 41: Create a dictionary with iterator values
print("\nQuestion 41: Create a dictionary with iterator values")
# Your code here
iterator_dict = {
    'i1': iter([1, 2, 3]),
    'i2': iter([4, 5, 6])
}
print(iterator_dict)

# Question 42: Extract all elements from each iterator
print("\nQuestion 42: Extract all elements from each iterator")
# Your code here
iterator_dict = {
    'i1': iter([1, 2, 3]),
    'i2': iter([4, 5, 6])
}
for i in iterator_dict:
  iterator_dict[i] = list(iterator_dict[i])
print(iterator_dict)

# Question 43: Create a dictionary with nested lists: {'matrix': [[1, 2], [3, 4]], 'vector': [5, 6, 7]}
print("\nQuestion 43: Create a dictionary with nested lists: {'matrix': [[1, 2], [3, 4]], 'vector': [5, 6, 7]}")
# Your code here
nested_dict = {'matrix': [[1, 2], [3, 4]], 'vector': [5, 6, 7]}
print(nested_dict)

# Question 44: Find sum of each nested list
print("\nQuestion 44: Find sum of each nested list")
# Your code here
nested_dict = {'matrix': [[1, 2], [3, 4]], 'vector': [5, 6, 7]}
empty_nested = {}
for i in nested_dict:
  if i == 'matrix':
     empty_nested[i] = [sum(j) for j in nested_dict[i]]
  else:
    empty_nested[i] = [sum(nested_dict[i])]
print(empty_nested)

# Question 45: Create a dictionary with nested dictionaries: {'config': {'db': {'host': 'localhost', 'port': 5432}}}
print("\nQuestion 45: Create a dictionary with nested dictionaries: {'config': {'db': {'host': 'localhost', 'port': 5432}}}")
# Your code here
nested = {'config': {'db': {'host': 'localhost', 'port': 5432}}}
print(nested)

# Question 46: Access database port from nested configuration
print("\nQuestion 46: Access database port from nested configuration")
# Your code here
nested = {'config': {'db': {'host': 'localhost', 'port': 5432}}}
print(nested['config']['db']['port'])

# Question 47: Create a dictionary with nested tuples: {'points': ((1, 2), (3, 4)), 'rgb': ((255, 0, 0), (0, 255, 0))}
print("\nQuestion 47: Create a dictionary with nested tuples: {'points': ((1, 2), (3, 4)), 'rgb': ((255, 0, 0), (0, 255, 0))}")
# Your code here
nested_tuple = {'points': ((1, 2), (3, 4)), 'rgb': ((255, 0, 0), (0, 255, 0))}
print(nested_tuple)

# Question 48: Extract first point coordinates
print("\nQuestion 48: Extract first point coordinates")
# Your code here
nested_tuple = {'points': ((1, 2), (3, 4)), 'rgb': ((255, 0, 0), (0, 255, 0))}
print(nested_tuple['points'][0])

# Question 49: Create a dictionary with nested sets: {'groups': {{1, 2, 3}, {4, 5, 6}}, 'categories': {{'a', 'b'}, {'c', 'd'}}}
print("\nQuestion 49: Create a dictionary with nested sets: {'groups': {{1, 2, 3}, {4, 5, 6}}, 'categories': {{'a', 'b'}, {'c', 'd'}}}")
# Your code here
nest_set = {'groups': 
            {frozenset({1, 2, 3}), 
             frozenset({4, 5, 6})}, 
            'categories': 
            {frozenset({'a', 'b'}), 
             frozenset({'c', 'd'})}}
print(nest_set)

# Question 50: Find union of all nested sets
print("\nQuestion 50: Find union of all nested sets")
# Your code here 
nest_set = {'groups': 
            {frozenset({1, 2, 3}), 
             frozenset({4, 5, 6})}, 
            'categories': 
            {frozenset({'a', 'b'}), 
             frozenset({'c', 'd'})}}
new = set()
for i in nest_set:
  for j in nest_set[i]:
    new.update(j)
print(new)


