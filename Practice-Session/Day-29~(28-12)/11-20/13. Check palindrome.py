print('''13. Check palindrome
Check whether a string is a palindrome.
Input:
madam
Output:
Palindrome
''')
print()

word = input('Input: ')

palin = ""

for char in word:
    palin = char + palin

if palin == word:
    print("Yes, a Palindrome")
else:
    print("Not a Palindrome")