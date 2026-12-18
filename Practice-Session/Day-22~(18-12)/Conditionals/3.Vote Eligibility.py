print('''3. Voting Eligibility Checker 
Question: Develop a voting eligibility application. 
Accept the following details from the user: 
• Person's name 
• Age 
• Country 
Check whether the person is eligible to vote based on the age requirement of 18 years or above. 
Display the person's name and eligibility status. 
Concepts to Use: 
• input() function 
• int() type conversion 
• if-else statement 
• Comparison operators 
• String variables 
• F-string formatting 
''')
print()

name = input("Enter Your Name: ")
age = int(input("Enter Your Age: "))
country = input("Enter Your Country Name: ")

if age >= 18:
    print(f"{name} is Eligible to Vote.")
else:
    print("Not Eligible to Vote.")