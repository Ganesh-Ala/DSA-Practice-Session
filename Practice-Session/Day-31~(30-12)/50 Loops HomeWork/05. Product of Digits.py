print('''5. Product of Digits
Accept a number and find the product of its digits.
Explanation: Extract each digit using the modulus operator (% 10), multiply it with the product, and remove the last digit using integer division (// 10).
Input
Expected Output
234
24
105
0
''')
print()

num = abs(int(input('Input: ')))

product = 1

if num == 0:
    product = 0
else:
    while num > 0:
        digit = num % 10
        product *= digit
        num //= 10

print(product)