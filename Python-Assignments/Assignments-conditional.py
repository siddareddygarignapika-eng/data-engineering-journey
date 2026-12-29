# exercise : 1 simple age check write a program that checks if a person can get driving license (age > =16)
age_check = int(input("Enter your age to check whether your eligible for driving license or not"))
if age_check >= 16:
  print("congrats! your eligible for driving license")
else:
  print("sorry! your not eligible for driving license")
  
#exercise 2: postive or negative : write a program that checks if a number is positive or negative or zero
num_check = int(input("Enter the number to check either positive or negative"))
if num_check > 0:
  print(f"The number {num_check} is positive")
elif num_check < 0 :
  print(f"The number {num_check} is negative")
else:
  print(f"The entered number {num_check} is neither positive nor negative")
  
#exercise 3: write a program that compares two numbers and print which one is larger
number1 = int(input("enter the first number"))
number2 = int(input("enter the first number"))
if number1 > number2:
  print(f"{number1} is larger than {number2}")
elif number2 > number1:
  print(f"{number2} is larger than {number1}")
else:
  print(f"{number1} is equal to {number2}")

#exercise 4 : Calculator Discount A store offers:
#10 % discount if purchase > $100
#5 % discount if purchase > $50
#no discount otherwise
#calculate final price
bill_amount = int(input("Enter your bill amount"))
if bill_amount > 100:
   final_amount = bill_amount * 0.90
elif bill_amount > 50:
   final_amount = bill_amount * 0.95
else:
  final_amount = bill_amount
if final_amount = bill_amount:
  print(f"sorry your not eligible for discount.please pay {final_amount}")
else:
  print(f"congrats! your eligible for discount.after discount amount is {final_amount}")

# exercise 5: Leap year checker write a program to check if a year is a leap year:
year = int(input("Enter the year to check leap year or not"))
if year % 400 == 0:
  print(f"{year} is a leap year")
elif year % 100 == 0:
  print(f"{year} is not a leap year")
elif year % 4 == 0:
  print(f"{year} is a leap year")
else:
  print(f"{year} is not a leap year")

#exercise 6 :Grade calculator with bonus. calculate grade(A-F) but add +1 bonus grade level if attendence is greater than 90
grade = input("enter your scored grade").upper()
attendance = int(input("Enter your attendance percentage"))
bonus_grade = ''
if grade not in ['A','B','C','D','E','F']:
   print(f"invalid grade: {grade}")
elif attendance < 0 or attendance < 100:
     print("invalid attendance")
elif attendance > 90:
  if grade == 'A':
     bonus_grade = 'S'
  elif grade == 'B':
       bonus_grade = 'A'
  elif grade == 'C':
       bonus_grade = 'B'
  elif grade == 'D':
       bonus_grade = 'C'
  elif grade == 'E':
       bonus_grade = 'D'
  elif grade == 'F':
       bonus_grade = 'E'
  print(f"congrats! your eligible for bonus grade your grade: {bonus_grade}")
else:
  print(f"attendance is low, not eligible for bonus grade : {grade}")

#Exercise 7: Login System with Attempts
#Create a login system that:
#Checks username and password.
#Tracks login attempts (maximum 3).
#Locks the account after 3 failed attempts.
user_name = 'admin123'
pass_word = 'Gnapika123'
attempt = 0
while attempt < 3:
     username = input("Enter your username").lower()
     password = input("Enter your password")
     if username == user_name and password == pass_word:
        print("hello! welcome to python world")
        break
     else:
       print("invalid credentials")
       attempt = attempt + 1
if attempt == 3:
  print("Account locked, please try tommorrow")

#Exercise 8: Shipping Cost Calculator
#Calculate shipping cost based on:
#1. Weight of the package.
#2. Destination (Domestic / International).
#3. Shipping type (Express / Standard).
weight = int(input("Enter weight of your package: "))
destination = input("Destination (Domestic / International): ").lower()
shipping_type = input("Shipping type (Express / Standard): ").lower()
shipping_charge = 0
if weight <= 0:
    print("Invalid package weight")
elif destination not in ['domestic', 'international']:
    print("Invalid destination")
elif shipping_type not in ['express', 'standard']:
    print("Invalid shipping type")
elif weight <= 50:
    print("No shipping charge")
else:
    if destination == 'domestic' and shipping_type == 'express':
        shipping_charge = 100
    elif destination == 'domestic' and shipping_type == 'standard':
        shipping_charge = 150
    elif destination == 'international' and shipping_type == 'express':
        shipping_charge = 200
    elif destination == 'international' and shipping_type == 'standard':
        shipping_charge = 250
    print(f"Shipping charge to be paid: {shipping_charge}")

# finding 2nd higest number from the list wihtout built in function
# list with negative numbers
numbers = [-10, -25, -5, -40, -30]
first = second = float('-inf')
for i in numbers:
  if i > first:
    second = first
    first = i
  elif i > second and i!= first:
      second = i
print(second)

# numbers = [10, 25, 5, 40 , 30]    # only positive number
# numbers = [-10, -25, -5, -40, -30, 10,20] # both positive and -ve numbmers 0 should work but minimum 2 positive numbers
numbers = [-10, -25, -5, -40, -30,23,45] # only -ve numnbers we need float('-inf')
first = second = 0
for i in numbers:
  if i > first:
    second = first
    first = i
  elif  i > second and i != first:
    second = i
print(second)
   
  
  
