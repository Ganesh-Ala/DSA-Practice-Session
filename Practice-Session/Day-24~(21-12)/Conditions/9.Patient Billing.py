print('''9. Hospital Patient Billing and Consultation System 
Question: Develop a hospital billing application. 

Accept the following details: 
• Patient name 
• Patient age 
• Consultation type (General or Specialist) 
• Number of laboratory tests 
• Cost per laboratory test 
• Number of hospital room days 
• Room type (General, Semi-Private or Private) 

Apply the following charges: 
Consultation Charges: 
• General consultation – ₹300. 
• Specialist consultation – ₹700. 

Room Charges Per Day: 
• General – ₹500. 
• Semi-Private – ₹1,000. 
• Private – ₹2,000. 

Additional Conditions: 
• Patients aged 60 years or above receive a 10% discount on consultation charges. 
• Laboratory charges are calculated based on the number of tests and cost per test. 
• Room charges depend on room type and number of days. 

Calculate the total consultation charges, laboratory charges, room charges, discount and final hospital 
bill. 

Display a complete patient billing statement. 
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

name = input("Enter Patient Name: ")
age = int(input("Enter Patient Age: "))

consultation_type = input("Consultation Type (General or Specialist): ").title()
if consultation_type == "General":
    consultation_charge = 300
elif consultation_type == "Specialist":
    consultation_charge = 700
else:
    consultation_charge = 0
    print("Invalid consultation type")

number_of_tests = int(input("Enter Number of Laboratory Tests: "))
cost_per_test = float(input("Enter Cost Per Test: "))
laboratory_charge = number_of_tests * cost_per_test

room_type = input("Room Type (General, Semi-Private or Private): ").title()
room_days = int(input("Enter Number of Room Days: "))
if room_type == "General":
    room_charge = room_days * 500
elif room_type == "Semi-private":
    room_charge = room_days * 1000
elif room_type == "Private":
    room_charge = room_days * 2000
else:
    room_charge = 0
    print("Invalid room type")

if age >= 60:
    discount = consultation_charge * 0.10
else:
    discount = 0

final_bill = consultation_charge + laboratory_charge + room_charge - discount

print("\n--- Patient Billing Statement ---")
print(f"Patient Name: {name}")
print(f"Patient Age: {age}")
print(f"Consultation Charge: ₹{consultation_charge:.2f}")
print(f"Laboratory Charge: ₹{laboratory_charge:.2f}")
print(f"Room Charge: ₹{room_charge:.2f}")
print(f"Consultation Discount: ₹{discount:.2f}")
print(f"Final Hospital Bill: ₹{final_bill:.2f}")

