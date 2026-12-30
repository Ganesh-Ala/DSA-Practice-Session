print('''11. Count vowels and consonants
Count vowels and consonants in a string.
Input:
programming
Output:
Vowels: 3
Consonants: 8
''')
print()

word = input('Input: ')

vowel = 0
consonant = 0

for char in word:
    if char in 'aeiou':
        vowel += 1
    else:
        consonant += 1

print('Vowel: ', vowel)
print('Consonant: ', consonant)