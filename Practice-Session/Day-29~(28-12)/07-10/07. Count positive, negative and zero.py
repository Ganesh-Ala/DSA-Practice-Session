print('''7. Count positive, negative and zero
Count positive, negative and zero values.
Input:
7-2 0 5 -1 8 0 -4
Output:
Positive: 2
Negative: 3
Zero: 2
''')
print()

nums = list(map(int,input('Enter Numbers: ').split()))

positive = 0
negative = 0
zero = 0

for num in nums:
    if num > 0:
        positive += 1
    elif num < 0:
        negative += 1
    else:
        zero += 1

print('Positive: ', positive)
print('Negative: ', negative)
print('Zero: ', zero)

