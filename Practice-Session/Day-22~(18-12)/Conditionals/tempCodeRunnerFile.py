print('''2. Even or Odd Number Checker 
Question: Develop a Python program to accept an integer from the user and check whether the number 
is even or odd. 
Display the result with an appropriate message. 
Concepts to Use: 
• input() function 
• int() type conversion 
• if-else statement 
• Modulus operator (%) 
• Comparison operator (==) 
• Indentation 
''')
print()

num = int(input("Enter a Number: "))
if num == 0:
    print("Zero")
elif num % 2 == 0:
    print(f"{num} is Even")
else:
    print(f"{num} is Odd")