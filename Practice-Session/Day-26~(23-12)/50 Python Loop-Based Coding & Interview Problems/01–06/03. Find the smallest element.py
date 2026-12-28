print('''3. Find the smallest element
Find the smallest element without using min().
Input:
5
10 25 7 40 18
Output:
7
''')
print()

nums = [10, 25, 7, 40, 18]
small = nums[0]

for num in nums:
    if small > num:
        small = num
print(small)