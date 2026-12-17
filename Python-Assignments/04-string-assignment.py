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

# Question 15: Find the longest word in "Python is a programming language"
print("\nQuestion 15: Find the longest word in 'Python is a programming language'")
# Your code here
skill = 'Python is a programming language'
skill_split = skill.split()
length = 0 
longest_word = '' 
for i in skill_split:
    if len(i) > length:
        length = len(i)
        longest_word = i 
print(f"The longest word in 'Python is a programming language' is : {longest_word}")

# Question 16: Remove all punctuation from "Hello, World! How are you?"
print("\nQuestion 16: Remove all punctuation from 'Hello, World! How are you?'")
# Your code here
greetings = 'Hello, World! How are you?'
punctuation = '!?$#&^@'
for i in punctuation:
    greetings =greetings.replace(i,'')
print(f"Remove all punctuation from 'Hello, World! How are you?': {greetings}")

# Question 17: Check if string starts with "Python"
print("\nQuestion 17: Check if string starts with 'Python'")
# Your code here
name = 'Python'
check = name.startswith('Python')
print(f"if string starts with 'Python' is : {check}")

# Question 18: Find the index of first occurrence of 'o' in "Hello World"
print("\nQuestion 18: Find the index of first occurrence of 'o' in 'Hello World'")
# Your code here
name = 'Hello World'
check_1_char = name.index('o')
print(f"Find the index of first occurrence of 'o' in 'Hello World' is : {check_1_char}")

# Question 19: Split string "apple,banana,orange" by comma
print("\nQuestion 19: Split string 'apple,banana,orange' by comma")
# Your code here
fruits = 'apple,banana,orange'
fruits_split = fruits.split(',')
print(f"Split string 'apple,banana,orange' by comma is: {fruits_split}")

# Question 20: Join list ['Python', 'is', 'awesome'] with spaces
print("\nQuestion 20: Join list ['Python', 'is', 'awesome'] with spaces")
# Your code here
learn = ['Python', 'is', 'awesome']
learn_join = ' '.join(learn)
print(f"Join list ['Python', 'is', 'awesome'] with spaces: {learn_join}")

# Question 21: Check if string contains only digits: "12345"
print("\nQuestion 21: Check if string contains only digits: '12345'")
# Your code here
string = '12345'
num = '1234567890'
count = 0
for i in string:
    if i in num:
        count = count + 1 
if count == len(string):
   print(f"string contains only digits: '{string}'")
else:
   print(f"string contains digits and alphabets: '{string}'")

# Question 22: Check if string contains only letters: "HelloWorld"
print("\nQuestion 22: Check if string contains only letters: 'HelloWorld'")
# Your code here
string = 'Helloworld'
check = string.isalpha()
print(f"Check if string contains only letters: 'HelloWorld' is {check}")

# Question 23: Convert "hello world" to "hElLo WoRlD" (alternating case)
print("\nQuestion 23: Convert 'hello world' to 'hElLo WoRlD' (alternating case)")
# Your code here
string = 'hello world'
new_string = ''
count = 0 
for i in string:
    if i == ' ':
        new_string = new_string + i        
    elif count%2 == 0:
       new_string = new_string +i.lower()
       count = count + 1
    else:
      new_string = new_string +i.upper()
      count = count + 1
print(f"Convert 'hello world' to 'hElLo WoRlD' is {new_string}")

# Question 24: Find all positions of 'a' in "banana"
print("\nQuestion 24: Find all positions of 'a' in 'banana'")
# Your code here
fruit = 'banana'
for i in range(len(fruit)):
    if fruit[i] == 'a':
       print(f"positions of 'a' in 'banana' is: {i}")

# Question 25: Remove leading and trailing whitespace from "  Hello World  "
print("\nQuestion 25: Remove leading and trailing whitespace from '  Hello World  '")
# Your code here
name = '  Hello World  '
name_strip = name.strip()
print(f"Remove leading and trailing whitespace from '  Hello World  'is {name_strip}")

# Question 26: Check if string ends with "ing": "programming"
print("\nQuestion 26: Check if string ends with 'ing': 'programming'")
# Your code here
name = 'programming'
name_ends = name.endswith('ing')
print(f"Check if string ends with 'ing': 'programming' is : {name_ends}")

# Question 27: Replace first occurrence of 'o' with '0' in "Hello World"
print("\nQuestion 27: Replace first occurrence of 'o' with '0' in 'Hello World'")
# Your code here
name = 'Hello World'
name_replace = name.replace('o','0',1)
print(f"Replace first occurrence of 'o' with '0' in 'Hello World' is {name_replace}")

# Question 28: Find the shortest word in "Python is a programming language"
print("\nQuestion 28: Find the shortest word in 'Python is a programming language'")
# Your code here
sentence = 'Python is a programming language'
sentence_split = sentence.split()
length = len(sentence)
shortest_word = ''
for i in sentence_split:
    if len(i) < length :
       length = len(i)
       shortest_word = i 
print(f"the shortest word in 'Python is a programming language' : {shortest_word}")

# Question 29: Count words that start with 'p' in "Python programming is powerful"
print("\nQuestion 29: Count words that start with 'p' in 'Python programming is powerful'")
# Your code here
skill = 'Python programming is powerful'
skill_split = skill.split()
count = 0 
for i in skill_split:
    if i.startswith(('p','P')):
       count = count + 1
print(f"Count words that start with 'p' in 'Python programming is powerful' is {count}")

# Question 30: Reverse words in "Hello World Python"
print("\nQuestion 30: Reverse words in 'Hello World Python'")
# Your code here
skill = 'Hello World Python'
skill_list = skill.split()
skill_reverse = skill_list[2] + ' ' + skill_list[1] + ' ' + skill_list[0]
print(f"Reverse words in 'Hello World Python' is : {skill_reverse}")

# Question 31: Check if string is a valid email format: "user@example.com"
print("\nQuestion 31: Check if string is a valid email format: 'user@example.com'")
# Your code here
email = 'user@example.com'
if '@' in email and '.' in email:
    print("Valid email format")
else:
    print("Not Valid email format")

# Question 32: Extract domain from "https://www.example.com/path"
print("\nQuestion 32: Extract domain from 'https://www.example.com/path'")
# Your code here
url = 'https://www.example.com/path'
url_split = url.split('/')
url_final = url_split[2]
print(f"Extracted domain is  :{url_final}")

# Question 33: Count lines in multi-line string
print("\nQuestion 33: Count lines in multi-line string")
# Your code here
text = """Hello World
Python Programming
Data Engineering
Learning Python"""
lines = text.splitlines()
count = len(lines)
print(f"Number of lines: {count}")

# Question 34: Find common characters between "hello" and "world"
print("\nQuestion 34: Find common characters between 'hello' and 'world'")
# Your code here
data1 = 'hello'
data2 = 'world'
similar = ''
for i in data1:
    if (i in data2) and (i not in similar):
       similar = similar + i
print(f"Common characters between 'hello' and 'world' is : {similar}")

# Question 35: Check if string is a valid phone number: "+1-555-123-4567"
print("\nQuestion 35: Check if string is a valid phone number: '+1-555-123-4567'")
# Your code here
num = '+1-555-123-4567'
num_split = num.split('-')
if (num.startswith('+1')) and len(num_split) == 4:
    if(len(num_split[1]) == 3 and
       len(num_split[2]) == 3  and
       len(num_split[3]) == 4):
           print(f"Valid phone number : {num}")
    else:
        print(f"Not valid phone number")
else:
    print(f"Invalid number")
    
# Question 36: Extract numbers from "abc123def456ghi789"
print("\nQuestion 36: Extract numbers from 'abc123def456ghi789'")
# Your code here
string = 'abc123def456ghi789'
num = '1234567890'
new_string = ''
for i in string:
    if i in num:
        new_string = new_string + i 
print(f"After Extract numbers from 'abc123def456ghi789' is: {new_string}")
        
# Question 37: Convert "snake_case" to "camelCase"
print("\nQuestion 37: Convert 'snake_case' to 'camelCase'")
# Your code here
name = 'snake_case'
name_split = name.split('_')
case = name_split[0] + name_split[1].title()
print(f"Convert 'snake_case' to 'camelCase is: {case}")

# Question 38: Check if string is a valid palindrome ignoring case: "A man a plan a canal Panama"
print("\nQuestion 38: Check if string is a valid palindrome ignoring case: 'A man a plan a canal Panama'")
# Your code here
sentence = 'A man a plan a canal Panama'
sentence_remove = sentence.replace(' ','')
if sentence_remove.lower() == sentence_remove[::-1].lower():
    print(f"String is a valid palindrome")
else:
    print("String is not a valid palindrome")

# Question 39: Find the most common word in "the quick brown fox jumps over the lazy dog"
print("\nQuestion 39: Find the most common word in 'the quick brown fox jumps over the lazy dog'")
# Your code here
sentence = 'the quick brown fox jumps over the lazy dog'
sentence_split = sentence.split()
new_string = ''
count = 0
max_count = 0
for i in sentence_split:
    count = sentence_split.count(i)
    if count > max_count:
        max_count = count
        new_string = i 
print(f"The most common word is {new_string}")

# Question 40: Generate acronym from "National Aeronautics and Space Administration"
print("\nQuestion 40: Generate acronym from 'National Aeronautics and Space Administration'")
# Your code here
name = 'National Aeronautics and Space Administration'
name_split = name.split()
new_string = ''
for i in name_split:
    new_string = new_string + i[0].upper()
print(f"acronym from 'National Aeronautics and Space Administration' is {new_string}")

# Question 41: Check if string contains balanced parentheses: "((()))"
print("\nQuestion 41: Check if string contains balanced parentheses: '((()))'")
# Your code here
string = '((()))'
count = 0 
for i in string:
    if i == '(':
       count = count + 1
    elif i == ')':
       count = count - 1             
if count == 0:
  print("balanced parentheses")
else:
  print("unbalanced parentheses")
        
# Question 42: Convert "hello world" to Morse code
print("\nQuestion 42: Convert 'hello world' to Morse code")
# Your code here
text = 'hello world'
morse_code = {
    'h': '....',
    'e': '.',
    'l': '.-..',
    'o': '---',
    'w': '.--',
    'r': '.-.',
    'd': '-..'
}
result = ''
for i in text:
    if i == ' ':
        result += '/ '
    else:
        result += morse_code[i] + ' '
print(f"result: {morse_code}")

# Question 43: Find the longest common substring between "programming" and "grammar"
print("\nQuestion 43: Find the longest common substring between 'programming' and 'grammar'")
# Your code here
string1 = "programming"
string2 = "grammar"
longest = ""
for i in range(len(string1)):
    for j in range(len(string1), i, -1):
        word = string1[i:j]
        if word in string2:
            if len(word) > len(longest):
                longest = word
print(longest)

# Question 44: Check if string is a valid URL: "https://www.google.com"
print("\nQuestion 44: Check if string is a valid URL: 'https://www.google.com'")
# Your code here
url = 'https://www.google.com'
if url.startswith('https://'):
    if '.' in url:
        print("Valid url")
    else:
        print("Invalid")
else:
    print("Invalid url")

# Question 45: Extract all words with length > 5 from "Python programming is amazing and powerful"
print("\nQuestion 45: Extract all words with length > 5 from 'Python programming is amazing and powerful'")
# Your code here
sentence = 'Python programming is amazing and powerful'
sentence_split = sentence.split()
new_string = ''
for i in sentence_split:
    if len(i) > 5:
        new_string = i
        print(f"{new_string}")

# Question 46: Convert "hello world" to Pig Latin
print("\nQuestion 46: Convert 'hello world' to Pig Latin")
# Your code here
#rule: Take the first letter of each word, move it to the end, and add ay.
#- hello → ellohay
#- world → orldway
string1 = 'hello world'
string1_split = string1.split()
new_sentence = ''
for i in string1_split:
    new_word = i[1:] + i[0] + "ay"
    new_sentence = new_sentence + new_word + " "
print(f"{new_sentence}")

# Question 47: Check if string is a valid IPv4 address: "192.168.1.1"
print("\nQuestion 47: Check if string is a valid IPv4 address: '192.168.1.1'")
# Your code here
address = '192.168.1.1'
number = '1234567890'
address_split = address.split('.')
if len(address_split) == 4:
    valid = True
    for i in address_split:
        if i not in number :
            valid = False
        else:
            valid = True
else:
   valid = False
if valid:
    print("Valid IPV4 address")
else:
    print("not valid IPV4 address")

# Question 48: Find all substrings of "abc"
print("\nQuestion 48: Find all substrings of 'abc'")
# Your code here
c = 'abc'
for i in range(len(c)):
    for j in range(i + 1, len(c) + 1):
        print(c[i:j])
        
# Question 49: Convert "hello world" to ROT13 encoding
print("\nQuestion 49: Convert 'hello world' to ROT13 encoding")
# Your code here
#What is ROT13?
#ROT13 means shifting each alphabet letter by 13 positions.
#For example:
#- a → n
#- b → o
#- c → p
#- h → u
string = "hello world"
alphabet = "abcdefghijklmnopqrstuvwxyz"
result = ""
for i in string:
    if i in alphabet:
        position = alphabet.index(i)
        new_position = (position + 13) % 26
        result = result + alphabet[new_position]
    else:
        result = result + i
print(result)

# Question 50: Check if string is a valid credit card number: "4532015112830366"
print("\nQuestion 50: Check if string is a valid credit card number: '4532015112830366'")
# Your code here 
card_number = '4532015112830366'
if card_number.isdigit() and len(card_number) == 16:
    print("Valid credit card number")
else:
   print("Invalid credit card number")



        



        
