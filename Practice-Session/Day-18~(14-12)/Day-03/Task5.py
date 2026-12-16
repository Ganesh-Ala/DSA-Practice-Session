print('''5. Character and Word Counter
Question: Write a Python program to accept a sentence from the user and calculate the following:
• Total number of characters.
• Total number of words.
• Total number of spaces.
• Total number of vowels.
• Total number of consonants.
• Total number of digits.
Concepts to Use:
• Strings
• len() function
• split() method
• count() method
• String iteration using for loop
• Membership operators (in)
• String methods such as lower() and isdigit()
• Conditional statements
''')
print()

sentence = input("Enter a Sentence: ").lower()
print(len(sentence))
print(len(sentence.split()))
print(sentence.count(" "))
print("aeiou" in len(sentence))
