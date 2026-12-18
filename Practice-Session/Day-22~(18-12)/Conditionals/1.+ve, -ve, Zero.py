print('''1. Positive, Negative or Zero Checker 
Question: Write a Python program to accept a number from the user and identify whether the entered 
number is positive, negative or zero. 
Display an appropriate message based on the entered number. 
Concepts to Use: 
• input() function 
• int() type conversion 
• if statement 
• if-else statement 
• if-elif-else statement 
• Comparison operators 
• Indentation 
''')
print()

num = int(input("Enter a Number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")

else:
    print("Zero")