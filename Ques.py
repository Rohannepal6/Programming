#Write a Python program that calculates a customer's final bill based on their spending and membership status.
#The program should follow the exact logic shown in the flowchart
total_spent = float(input("Enter the total amount spent: "))
is_member = input("Are you a member? (yes/no): ").lower()
if total_spent > 5000 and is_member == "yes":
    discount = total_spent * 0.30
    final_bill = total_spent - discount
    print("Your final bill after discount is: Rs.", final_bill)
elif total_spent > 5000 and is_member == "no":
    discount = total_spent * 0.30
    final_bill = total_spent - discount
    print("Your final bill after discount is: Rs.", final_bill)
else:
    print("No discount applied. Your total bill is: Rs.", total_spent)

