print('''1. Print Numbers in Reverse Order
Accept an integer N and print all numbers from N to 1 using a loop.
Explanation: Start from N and decrease the value by 1 in each iteration until it reaches 1.
Input
Expected Output
5
5 4 3 2 1
3
3 2 1
''')
print()

n = int(input('Input: '))

for num in range(n, 0, -1):
    print(num, end=' ')

print()