print('''8. Find LCM of Two Numbers
Accept two integers and calculate their least common multiple without using math.lcm().
Explanation: Start checking multiples of the larger number until a number divisible by both inputs is found.
Input
Expected Output
4, 6
12
5, 10
10
''')
print()

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a == 0 or b == 0:
    lcm = 0
else:
    a = abs(a)
    b = abs(b)

    if a > b:
        lcm = a
    else:
        lcm = b

    while True:
        if lcm % a == 0 and lcm % b == 0:
            break

        lcm += max(a, b)

print("LCM:", lcm)