print('''8. Online Shopping Discount and Delivery System 
Question: Develop an online shopping discount calculation application. 
Accept the following details: 
• Customer name 
• Product name 
• Product price 
• Quantity 
• Customer membership type (Regular, Silver or Gold) 
• Delivery location (Local or Other City) 
Apply the following discount conditions: 
• Regular customers – No membership discount. 
• Silver members – 5% discount. 
• Gold members – 10% discount. 
Apply an additional 5% discount if the total purchase amount before membership discount is ₹5,000 or above. 
Delivery charges: 
• Local delivery – ₹50. 
• Other City delivery – ₹100. 
• Free delivery if the final purchase amount after discounts is ₹5,000 or above. 
Calculate and display the original amount, applicable discounts, delivery charges and final payable 
amount. 
Concepts to Use: 
• input() function 
• int() and float() type conversion 
• if-elif-else statement 
• Nested conditional statements 
• Logical operators 
• Comparison operators 
• Arithmetic operators 
• F-string formatting
''')
print()

customer_name = input("Enter Your Name: ")
product_name = input("Enter Product Name: ")
price = float(input("Enter Product Price: "))
quantity = int(input("Enter Quantity: "))
membership = input("Enter Membership Type (Regular, Silver, Gold): ").title()
location = input("Enter Delivery Location (Local, Other City): ").title()

original_amount = price * quantity

if membership == "Silver":
    membership_discount = original_amount * 0.05
elif membership == "Gold":
    membership_discount = original_amount * 0.10
else:
    membership_discount = 0

if original_amount >= 5000:
    additional_discount = original_amount * 0.05
else:
    additional_discount = 0

discounted_amount = original_amount - membership_discount - additional_discount

if discounted_amount >= 5000:
    delivery_charge = 0
elif location == "Local":
    delivery_charge = 50
else:
    delivery_charge = 100

final_amount = discounted_amount + delivery_charge

print(f"\nCustomer: {customer_name}")
print(f"Product: {product_name}")
print(f"Original Amount: ₹{original_amount:.2f}")
print(f"Membership Discount: ₹{membership_discount:.2f}")
print(f"Additional Discount: ₹{additional_discount:.2f}")
print(f"Delivery Charges: ₹{delivery_charge:.2f}")
print(f"Final Payable Amount: ₹{final_amount:.2f}")