#Qno 1
age = int(input("Enter your age: "))
height = int(input("Enter your height in cm: "))
if age>=12 and height >= 140:
    print("You can ride the rollercoaster.")
else:
    print("You can't ride the rollercoaster.")


#Qno 2
1 == "Red"
2 == 'Yellow'
3 == 'Green'
light = int(input("Enter the traffic light(1-3): "))
match light:
    case 1:
        print("Stop")
    case 2:
        print("Get Ready")
    case 3:
        print("Go")
    case _: print("Write Valid Traffic Light.")


#Qno 3
number = int(input("Enter the number between 1 to 4: "))
match number:
    case 1:
        print("Spring")
    case 2:
        print("Summer")
    case 3:
        print("Autumn")
    case 4:
        print("Winter")
    case _: print("Invalid month number")


#Qno 4
username = "admin"
password = "pass123"
user = input("Enter the username: ")
new_password = input("Enter the password:")
if user == username and new_password == password:
    print("Valid login")
elif user != username and new_password == password:
    print("Wrong username")
elif user == username and new_password != password:
    print("Wrong password")
else:
    print("Provide correct username and password.")


#Qno 5
age = int(input("Enter your age: "))
monthly_income = int(input("Enter your monthly income: "))
credit_score = int(input("Enter your credit score: "))
if age >= 21 and age <= 60 and monthly_income >= 30000 and credit_score >= 700:
    print ("You are eligible for loan.")
elif age < 21 and age > 60 and monthly_income >= 30000 and credit_score >= 700:
    print("You are too young for loan.")
elif age >= 21 and age <= 60 and monthly_income < 30000 and credit_score >= 700:
    print("Your monthly income is too low for loan.")
elif age >= 21 and age <= 60 and monthly_income >= 30000 and credit_score < 700:
    print("Your credit score is too low for loan.")
else:
    print("You do not meet any criteria for loan.")


#Qno 6
age = int(input("Enter your age: "))
membership_card = input("Do you have membership card? (yes/no?): ")
if age < 12 and membership_card == "yes" or membership_card == "no":
    print("Your ticket is free.")
elif age >=12 and age <= 60 and membership_card == "yes":
    print("The cost of ticket is Rs. 150.")
elif age >=12 and age <= 60 and membership_card == "no":
    print("The cost of ticket is Rs. 200.")
elif age > 60:
    print("You are qualified for senior citizen discount.")
    print("Your ticket costs Rs. 100.")
else:
    print("Please input your correct data.")


#Qno 7
service = int(input("Enter your year of service: "))

if service > 5:
    print("You are eligible for bonus.")
    salary = float(input("Enter your salary: "))
    bonus = 5/100
    net_bonus = salary * bonus
    print(f'Your net bonus is: {net_bonus}')
else:
    print("You are not qualified for bonus.")


#Qno 8
import math

radius = float(input("Enter the radius of the circle: "))
area = math.pi * radius * radius
print(f'The area of the circle is {area}')


#Qno 9
age = int(input("Enter your age: "))
gender = input("Enter your gender: ")
days = int(input("Enter number of days you have worked: "))
wage_per_day = 0

if age >= 18 and age < 30 and gender == 'male':
    wage_per_day = 700
    
elif age >= 18 and age < 30 and gender == 'female':
    wage_per_day = 750
   
elif age >= 30 and age <= 40 and gender == 'male':
    wage_per_day = 800

elif age >= 30 and age <= 40 and gender == 'female':
    wage_per_day = 850
   
else:
    print("You are not allowed to work.")

if wage_per_day > 0:
    total_wage = wage_per_day * days
    print(f'Total Wages for {days} days: {total_wage}')


#Qno 10
number = int(input('Enter a number: '))
if number % 3 == 0 and number % 5 == 0:
    print("Fizz Buzz")
elif number % 5 == 0 and not number%3==0:
    print("Buzz")
elif number % 3 == 0 and not number % 5 ==0:
    print("Fizz")
else:
    print(number)






