print('''11. Count Uppercase and Lowercase Characters
Accept a string and count uppercase and lowercase alphabets separately.
Explanation: Traverse each character and use isupper() and islower() to classify it.
Input
Expected Output
PyThOn
Uppercase: 3, Lowercase: 3
HELLOworld
Uppercase: 5, Lowercase: 5
''')
print()

word = input('Input: ')

uppercase = 0
lowercase = 0

for ch in word:
    if ch.isupper():
        uppercase += 1

    elif ch.islower():
        lowercase += 1

print('Uppercase:', uppercase)
print('Lowercase:', lowercase)