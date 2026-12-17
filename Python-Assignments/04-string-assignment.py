# STRING DATATYPE ASSIGNMENT - 50 QUESTIONS
# ========================================

# SOLVED EXAMPLE
# --------------
# Question: Count vowels in the string "Hello World"
print("SOLVED EXAMPLE:")
print("Count vowels in the string 'Hello World'")
text = "Hello World"
vowels = "aeiouAEIOU"
count = 0
for i in text:
    if i in vowels:
      count = count + 1 
print(f"String: {text}")
print(f"Number of vowels: {count}")

# ASSIGNMENT QUESTIONS (50 QUESTIONS)
# ==================================

# Question 1: Reverse the string "Python Programming"
print("Question 1: Reverse the string 'Python Programming'")
# Your code here
skill = "Python Programming"
reverse_skill = skill[::-1]
print(f"The reverse string of Python Programming is: {reverse_skill}")

# Question 2: Check if "racecar" is a palindrome
print("\nQuestion 2: Check if 'racecar' is a palindrome")
# Your code here
game = "racecar"
palidrom_check = game[::-1]
if (game == palidrom_check):
   print(f"{game} is a palindrome")
else:
  print(f"{game} is not a palidrome")

# Question 3: Count the number of words in "Python is a great programming language"
print("\nQuestion 3: Count the number of words in 'Python is a great programming language'")
# Your code here
sentence = 'Python is a great programming language'
sentence_split = sentence.split()
length = len(sentence_split)
print(f"The number of words in 'Python is a great programming language' is : {length}")

# Question 4: Convert "hello world" to title case
print("\nQuestion 4: Convert 'hello world' to title case")
# Your code here
welcome = 'hello world'
welcome_title = welcome.title()
print(f"hello world' to title case is : {welcome_title}")

# Question 5: Find the length of string "Data Science"
print("\nQuestion 5: Find the length of string 'Data Science'")
# Your code here
course = "Data Science"
length_course = len(course)
print(f"The length of string 'Data Science' : {length_course}")

# Question 6: Replace all spaces with underscores in "Machine Learning"
print("\nQuestion 6: Replace all spaces with underscores in 'Machine Learning'")
# Your code here
course = "Machine Learning"
course_replace = course.replace(" ","_")
print(f"Replace all spaces with underscores in 'Machine Learning' : {course_replace}")

# Question 7: Check if "python" is in "Python Programming Language"
print("\nQuestion 7: Check if 'python' is in 'Python Programming Language'")
# Your code here
string = 'Python Programming Language'
given_string = 'python'
string_find = string.find(given_string)
if string_find == -1 :
   print(f"{given_string} : is not found in {string}")
else:
  print(f"{given_string} : is found in {string}")

# Question 8: Extract the first 5 characters from "Artificial Intelligence"
print("\nQuestion 8: Extract the first 5 characters from 'Artificial Intelligence'")
# Your code here
course = 'Artificial Intelligence'
course_first_5 = course[0:5]
print(f"The first 5 characters from 'Artificial Intelligence' : {course_first_5}")

# Question 9: Convert "UPPERCASE" to lowercase
print("\nQuestion 9: Convert 'UPPERCASE' to lowercase")
# Your code here
string = 'UPPERCASE'
string_lower = string.lower()
print(f"Convert 'UPPERCASE' to lowercase: {string_lower}")

# Question 10: Remove all vowels from "Computer Science"
print("\nQuestion 10: Remove all vowels from 'Computer Science'")
# Your code here
skill = 'Computer Science'
vowels = 'aeiouAEIOU'
result = ""
for i in skill:
     if i not in vowels:
      result = result + i
print(f"After Removing all vowels from 'Computer Science' : {result}")

# Question 11: Find the most frequent character in "mississippi"
print("\nQuestion 11: Find the most frequent character in 'mississippi'")
# Your code here
word = 'mississippi'
frequent_char = ''
max_count = 0 
for i in word:
    count = word.count(i)
    if count > max_count:
      max_count = count
      frequent_char = i
print(f"The most frequent character in 'mississippi' is : {frequent_char}")

# Question 12: Check if two strings are anagrams: "listen" and "silent"
print("\nQuestion 12: Check if two strings are anagrams: 'listen' and 'silent'")
# Your code here
string1 = 'listen'
string2 = 'silent'
if sorted(string1) == sorted(string2):
   print(f"The two strings are anagrams: '{string1}' and '{string2}'")
else:
  print(f"The two strings are not anagrams: '{string1}' and '{string2}'")

# Question 13: Capitalize first letter of each word in "python programming language"
print("\nQuestion 13: Capitalize first letter of each word in 'python programming language'")
# Your code here
skill = 'python programming language'
skill_title = skill.title()
print(f"Capitalize first letter of each word in 'python programming language' : {skill_title}")

# Question 14: Count consonants in "Hello World"
print("\nQuestion 14: Count consonants in 'Hello World'")
# Your code here
string = 'Hello World'
vowels = 'aeiouAIEOU'
count = 0 
space = ' '
for i in string:
     if i not in vowels and i not in space:
       count = count + 1
print(f"Count consonants in 'Hello World' is : {count}")


       
