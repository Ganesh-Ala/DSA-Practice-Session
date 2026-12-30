print('''12. Reverse a string
Reverse a string without using slicing.
Input:
python
Output:
nohtyp
''')
print()

string = input('Input: ')

reverse = " "

for char in string:
        reverse =  char + reverse
print(reverse)