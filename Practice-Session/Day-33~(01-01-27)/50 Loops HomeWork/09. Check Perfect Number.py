print('''9. Check Perfect Number
Accept a number and determine whether it is a perfect number. A perfect number equals the sum of its positive proper divisors.
Explanation: Use a loop to find all divisors except the number itself. Add them and compare the sum with the original number.
Input
Expected Output
6
Perfect Number
12
Not a Perfect Number
''')
print()

num = int(input("Enter a number: "))

total = 0

if num > 1:
    for n in range(1, num):
        if num % n == 0:
            total += n

if total == num and num > 1:
    print("Perfect Number")
else:
    print("Not a Perfect Number")