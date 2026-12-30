print('''2. Sum of Even and Odd Numbers
Accept N and calculate the sum of even numbers and odd numbers separately between 1 and N.
Explanation: Use a loop to visit every number. Check divisibility by 2 and update the corresponding sum.
Input
Expected Output
10
Even Sum: 30, Odd Sum: 25
5
Even Sum: 6, Odd Sum: 9
''')
print()

n = int(input('Input: '))

even_sum = 0
odd_sum = 0

for num in range(1, n+1):
    if num % 2 == 0:
        even_sum += num
    else:
        odd_sum += num

print('Even Sum: ', even_sum)
print('Odd Sum: ', odd_sum)