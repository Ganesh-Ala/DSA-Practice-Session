print('''9. Find duplicate elements
Print all elements that occur more than once.
Input:
8
1 2 3 2 4 5 1 3
Output:
1 2 3
''')
print()

nums = list(map(int, input('Input: ').split()))

duplicates = []
unique = []

for num in nums:
    if num not in unique:
        unique.append(num)
    elif num not in duplicates:
        duplicates.append(num)

print(*duplicates)
