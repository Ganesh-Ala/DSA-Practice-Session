print('''3. Multiplication Table with Conditions
Accept a number N and print its multiplication table from 1 to 10. Display only the results that are even.
Explanation: Generate each multiplication result inside a loop. Use an if condition to check whether the result is even.
Input
Expected Output
5
10 20 30 40 50
3
6 12 18 24 30
''')
print()

num = int(input('Input: '))

for n in range(1, 11):
    if (num * n) % 2 == 0:
        print(f"{num} * {n} = {num*n}")