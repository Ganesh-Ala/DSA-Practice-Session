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

original_num = num
sum_of_factorials = 0

if num < 0:

    print('Not a Strong Number')

else:

    if num == 0:
        sum_of_factorials = 1

    else:
        while num > 0:

            digit = num % 10

            factorial = 1

            for i in range(1, digit + 1):
                factorial *= i

            sum_of_factorials += factorial

            num //= 10

    if sum_of_factorials == original_num:
        print('Strong Number')

    else:
        print('Not a Strong Number')
