print('''8. Remove duplicates
Remove duplicate elements while maintaining order.
Input:
7
1 2 2 3 1 4 3
Output:
1 2 3 4
''')
print()

#nums = set(map(int, input('Input: ').split()))
#print(nums)

nums = list(map(int, input('Input: ').split()))

unique = []

for num in nums:
    if num not in unique:
        unique.append(num)

print(*unique)
