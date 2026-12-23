print('''4. Count even and odd numbers
Count how many even and odd numbers are present.
Input:
6
1 2 3 4 5 6
Output:
Even: 3
Odd: 3
''')
print()


nums = [1, 2, 3, 4, 5, 6]

even = 0
odd = 0

for num in range(len(nums)):
    if nums[num] % 2 == 0:
        even += 1
    else:
        odd += 1

print(f"Even: {even}")
print(f"Odd: {odd}")