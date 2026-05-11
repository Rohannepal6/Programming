#Qno 10
weight=float(input("enter your weight in kg"))
height=float(input("enter your height in meters"))
bmi=weight/(height**2)
print("Your BMI is:",bmi)
if weight<18.5:
    print("You are underweight")
elif weight>=18.5 and weight<25:
    print("You are normal weight")
elif weight>=25 and weight<30:
    print("You are overweight")
else:
    print("You are obese")   

#You are developing a simple ticket booking system for a movie theatre.
#The ticket price depends on the age of the person and
#whether they have a membership card. If the person is under 12, the
#ticket is free. If the person is between 12 and 60: If they have a
#membership card, the ticket costs Rs. 150. If not, the ticket costs Rs.200
#If the person is above 60, they get a senior citizen discount,and the ticket costs Rs.100
# #Write a Python program using nested if-else to calculate and print the ticket price based on the user's age and membership status.
age = int(input("Enter your age: "))
membership_card=input("Do you have a membership card? (yes/no):") .lower()
if age < 12:
    print("Your ticket is free.")
elif age >= 12 and age <= 60:
    if membership_card == "yes":
        print("The cost of ticket is Rs. 150")
    elif membership_card == "no":
        print("The cost of ticket is Rs. 200")
    elif age >60:
        print("You are qualified for senior citizen discount.")
        print("Your ticket costs Rs. 100")
        
        