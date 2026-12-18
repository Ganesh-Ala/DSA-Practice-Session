print('''5. Electricity Bill Calculator 
Question: Develop an electricity bill calculation application. 
Accept the following details: 
• Customer name 
• Customer ID 
• Number of electricity units consumed 
Calculate the electricity bill using the following rates: 
• First 100 units – ₹2 per unit 
• Next 100 units (101–200) – ₹3 per unit 
• Next 100 units (201–300) – ₹5 per unit 
• Above 300 units – ₹7 per unit 
Apply the rates progressively to each slab. 
Display the customer details, consumed units and total electricity bill. 
Concepts to Use: 
• input() function 
• int() type conversion 
• if-elif-else statement 
• Nested conditional statements 
• Comparison operators 
• Arithmetic operators 
• F-string formatting 
''')
print()

name = input("Enter Your Name: ")
id = int(input("Enter Your ID: "))
units = int(input("Enter No.of Units Consumed: "))
