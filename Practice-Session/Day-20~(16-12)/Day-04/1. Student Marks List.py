print('''Question: Write a Python program to create a list containing the marks of five subjects. Display the 
following: 
• Complete marks list. 
• First subject mark. 
• Last subject mark. 
• Total marks. 
• Average marks. 
• Highest and lowest marks. 
Concepts to Use: 
• Lists 
• List creation 
• List indexing 
• len() function 
• sum() function 
• max() function 
• min() function 
• Arithmetic operators 
• print() function 
''')
print()

marks = []
for i in range(6):
    mark = int(input("Enter Your Marks"))
    marks.append(mark)
print("Complete Marks List: ", marks)