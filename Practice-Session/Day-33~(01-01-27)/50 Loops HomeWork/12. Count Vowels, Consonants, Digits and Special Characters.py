print('''12. Count Vowels, Consonants, Digits and Special Characters
Accept a string and count all four categories.
Explanation: Use a loop and combine isalpha(), isdigit(), and membership checks against aeiou. Classify remaining characters as special characters, including spaces.
Input
Expected Output
Hello123@
Vowels: 2, Consonants: 3, Digits: 3, Special: 1
Python45#
Vowels: 1, Consonants: 5, Digits: 2, Special: 1
''')
print()

word = input("Input: ")

vowel = 0
consonant = 0
digit = 0
symbol = 0

for ch in word:

    if ch.isalpha():

        if ch.lower() in 'aeiou':
            vowel += 1
        else:
            consonant += 1

    elif ch.isdigit():
        digit += 1

    else:
        symbol += 1

print(f"Vowels: {vowel}, Consonants: {consonant}, Digits: {digit}, Special: {symbol}")