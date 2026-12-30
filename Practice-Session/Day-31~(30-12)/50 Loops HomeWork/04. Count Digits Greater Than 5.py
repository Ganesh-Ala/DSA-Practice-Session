print('''4. Count Digits Greater Than 5
Accept an integer and count how many digits are greater than 5.
Explanation: Extract the last digit using % 10, check whether it is greater than 5, and remove it using // 10.
Input
Expected Output
786542
3
12345
0

''')
print()

num = abs(int(input('Input: ')))

count = 0

while num > 0:

    digit = num % 10

    if digit > 5:
        count += 1

    num //= 10

print(count)