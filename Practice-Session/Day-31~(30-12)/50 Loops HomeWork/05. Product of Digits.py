print('''5. Product of Digits
Accept an integer and calculate the product of all its digits.
Explanation: Extract every digit and multiply it into a variable initialized to 1. Handle zero separately.
Input
Expected Output
234
24
105
0
''')
print()

num = int(input('Input: '))

product = 1

if num == 0:
    product = 0
else:
    while num > 0:
        digit = num % 10
        product *= digit
        num //= 10

print(product)