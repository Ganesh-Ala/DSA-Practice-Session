print('''10. Rotate list left by one position
Rotate the list left by one position.
Input:
5
10 20 30 40 50
Output:
20 30 40 50 10
''')
print()

nums = list(map(int, input('Input: ').split()))

first = nums.pop(0)
nums.append(first)

print(*nums)