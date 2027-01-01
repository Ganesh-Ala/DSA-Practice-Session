print('''10. Find Prime Numbers Between Two Numbers
Accept a starting number and ending number. Print all prime numbers in that range.
Explanation: Use an outer loop for the range and an inner loop to check whether each number has any divisor other than 1 and itself.
Input
Expected Output
1, 10
2 3 5 7
10, 20
11 13 17 19
''')
print()

num1 = int(input('Input 1: '))
num2 = int(input('Input 2: '))

for n1 in range(num1, num2 + 1):

    if n1 > 1:
        prime = True

        for n2 in range(2, n1):
            if n1 % n2 == 0:
                prime = False
                break

        if prime:
            print(n1, end=' ')