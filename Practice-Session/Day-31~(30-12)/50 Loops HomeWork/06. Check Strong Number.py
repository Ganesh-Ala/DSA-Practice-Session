print('''6. Check Strong Number
Accept a number and check whether it is a strong number. A strong number is equal to the sum of the factorials of its digits.
Explanation: Extract each digit, calculate its factorial using an inner loop, and add the factorials. Compare the final sum with the original number.
Input
Expected Output
145
Strong Number
123
Not a Strong Number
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