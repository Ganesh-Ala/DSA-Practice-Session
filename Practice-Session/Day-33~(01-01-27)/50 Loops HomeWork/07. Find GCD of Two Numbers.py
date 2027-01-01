print('''7. Find GCD of Two Numbers
Accept two integers and find their greatest common divisor without using math.gcd().
Explanation: Use a loop to check common divisors or implement the Euclidean algorithm using repeated remainder operations.
Input
Expected Output
12, 18
6
20, 30
10
''')
print()

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

while b != 0:
    remainder = a % b
    a = b
    b = remainder

print("GCD:", a)