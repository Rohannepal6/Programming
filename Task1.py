#Write a program to check whether the program is in between 1 and 100 or not.

number=int(input("Enter the number"))

if number <= 100:
    print("It is between 1 and 100.")
else:
    print("It is not between 1 and 100.") 


#Check whether the user input is even or odd and display it to user.

num=int(input("Enter the number:"))

if (num %2 == 0):
    print("It is even")
else:
    print("It is odd")


#Wirte a program that asks the user for a number in the range of 1 to 12.
#The program should display the corresponding month, where 
#1=january, 2=february,3=march,4=april,5=may,6=june,7=july, 
#8=august,9=september,10=october,11=november,12=december. The program should display an error 
#message if the user enters a number that is outside the range of 1 to 12.

months = (
    'January', 'February', 'March', 'April',
    'May', 'June', 'July', 'August',
    'September', 'October', 'November', 'December'
)

num = int(input("Enter month number (1-12): "))

if 1 <= num <= 12:
    print(months[num - 1])
else:
    print("Error: Invalid month number")


#A school has following rules for grading system:
#Below 25 - F
#25 to 45 - E
#45 to 50 - D
#50 to 60 - C
#60 to 80 - B
#Above 80 - A
#Ask user to enter marks and print the corresponding grade.

marks = int(input('Enter a marks: '))
if marks > 80:
    print('Grade: A')
elif marks >=60 and marks <=80:
    print('Grade: B')
elif marks >= 50 and marks < 60:
    print('Grade: C')
elif marks >= 45 and marks <50:
    print('Grade: D')
elif marks >= 25 and marks <45:
    print('Grade: E')
else:
    print('Grade: F')

#5. Write a program to check whether a number is divisible by 7 or not. 

number = int(input('Enter a number: '))
if number % 7 == 0:
    print("It is divisible by 7")
else:
    print("It is not divisible by 7")


#Write a program to accept two numbers and mathematical operators and perform operation accordingly.
#Like:
#Enter First Number: 7
#Enter Second Number : 9
#Enter operator : +
#Your Answer is : 16

num1 = int(input('Enter first number: '))
num2 = int(input('Enter second number: '))
operator = input('Enter an operator (+, -, *, /): ')
if operator == '+':
    result = num1 + num2
    print(f'Sum: {result}')
elif operator == '-':
    print(f'Subtraction: {num1 - num2}')
elif operator == '*':
    print(f'Multiplication: {num1 * num2}')
elif operator == '/':
    if num2 != 0:
        print(f'Division: {num1 / num2}')
    else:
        print("Error: Division by zero is not allowed.")
else:
    print(" Please input the given instruction.")


#Write a Python program to check car loan eligibility:
#Salary >= 50,000 and Credit Score >= 700: "Eligible"
#Otherwise: "Not Eligible"

salary = int(input('Enter your salary: '))
Credit_score = int(input('Enter your credit score: '))
if salary >= 50000 and Credit_score >= 700:
    print("You are eligible for the loan.")
else:
    print("You are not eligible for the loan.")

#Write a Python program that takes an integer input n n. 
#From given number, 
#check if it is divisible by both 3 and 5, and print "FizzBuzz" 
#if true. 
#If the number is divisible only by 5, print "Buzz." If it is 
#divisible only by 3, print "Fizz." 
#Finally, if the number is not divisible by either 3 or 5, 
#print the number itself.

number = int(input('Enter a number: '))
if number % 3 == 0 and number % 5 == 0:
    print("FrizzBuzz")
elif number % 5 == 0:
    print("Buzz")
elif number % 3 == 0:
    print("Frizz")
else:
    print(number)

#qno 9
word = input('Enter a word: ')
if word in ['a', 'e', 'i', 'o', 'u'].lower():
    print("It is a vowel")
else:
    print("It is a consonant")

#qno 10

marks = int(input('Enter your marks: '))
if marks >= 90 and marks <= 100:
    print("Grade: A")
elif marks >= 80 and marks <= 89:
    print("Grade: B")
elif marks >= 70 and marks <= 79:
    print("Grade: C")
else:
    print("Fail")


#qno 11
age = int(input('Enter your age: '))
if age > 19:
    print("You are a adult.")
elif age >= 13 and age <= 19:
    print("You are a teenager.")
else:
    print("You are an child.")

#qno 12
word = input('Enter a word: ')
if word.isupper():
    print("The word is in uppercase.")
elif word.islower():
    print("The word is in lowercase.")
elif word.isdigit():
    print("The word is a number.")
else:
    print("Its the mix of uppercase, lowercase and number.")

#qno 13
color = input('Enter a colour: ')
if color == 'Red':
    print("Stop")
elif color == 'Yellow':
    print("Get Ready")
elif color == 'Green':
    print("Go")
else:
    print("Invalid color")

#qno 14
age = int(input('Enter your age: '))
experience = int(input('Enter your years of experience: '))
if age > 18 and experience >= 2:
    print("You are eligible for the job.")
else:
    print("You are not eligible for the job.")

#qno 15

temperature = int(input('Enter the temperature in Celsius: '))
if temperature > 30:
    print("It's hot,stay hydrated!")
elif temperature >= 15 and temperature <= 30:
    print("Enjoy the weather!")
else:
    print("It's cold,wear warm clothes!")

#qno 16

menu = input('Enter a menu item: ').capitalize()
if menu == 'Pizza':
    print("Price: $10")
elif menu == 'Burger':
    print("Price: $7")
elif menu == "Pasta":
    print("Price: $8")
else:
    print("Invalid menu item")


#qno 17
height = float(input('Enter your height in feet: '))
if height >= 6:
    print("You are selected.")
else:
    print("You are not selected.")

#qno 18

age = int(input('Enter your age: '))
if age >= 18:
    print("You are allowed to watch the movie.")
else:
    print("You are not allowed to watch the movie.")


#qno 19
username = 'admin'
password = 'password123'
input_username = input('Enter your username: ')
input_password = input('Enter your password: ')
if input_username == username and input_password == password:
    print("Access Granted.")
else:
    print("Access Denied.")

#qno 20
month = int(input('Enter a month number (1-12): '))
if month == 1 or month == 2 or month == 12:
    print("It's winter.")
elif month == 3 or month == 4 or month == 5:
    print("It's spring.")
elif month == 6 or month == 7 or month == 8:
    print("It's summer.")
elif month == 9 or month == 10 or month == 11:
    print("It's autumn.")
else:
    print("Invalid month number.")

