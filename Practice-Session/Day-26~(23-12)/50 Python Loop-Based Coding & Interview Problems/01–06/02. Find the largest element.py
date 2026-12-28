print('''2. Find the largest element
Find the largest element without using max().
Input:
5
10 25 7 40 18
Output:
40
''')
print()

nums = [10, 25, 7, 40, 18]
max_num = nums[0]

for num in nums:
    if max_num < num:
        max_num = num
print(max_num)