print('''4. Student Grade Calculation System 
Question: Develop a student grade calculation application. 
Accept the student's name and marks in five subjects. 
Calculate the total marks and percentage. 
Assign grades based on the following conditions: 
• 90% and above – Grade A 
• 80% to below 90% – Grade B 
• 70% to below 80% – Grade C 
• 60% to below 70% – Grade D 
• 40% to below 60% – Grade E 
• Below 40% – Fail 
Display the student's name, total marks, percentage and final grade. 
Concepts to Use: 
• input() function 
• int() type conversion 
• Arithmetic operators 
• if-elif-else statement 
• Comparison operators 
• F-string formatting
''')
print()

name = input("Enter Student Name: ")

marks = (
          int(input("Enter Subject 1 Marks: ")),
          int(input("Enter Subject 2 Marks: ")),
          int(input("Enter Subject 3 Marks: ")),
          int(input("Enter Subject 4 Marks: ")),
          int(input("Enter Subject 5 Marks: "))
        )

total = sum(marks)
average = total / len(marks)

if average >= 90:
    print("Grade A")
elif average >= 80:
    print("Grade B")
elif average >= 70:
    print("Grade C")
elif average >= 60:
    print("Grade D")
elif average >= 40:
    print("Grade E")
else:
    print("Fail")

print(f"Student Name is {name}.")
print(f"Total Marks are {total}")
print(f"Percentage is {average}")
