print('''1. Sum of all elements
Find the sum of all elements in a list.
Input:
5
1 2 3 4 5
Output:
15
''')
print()

length = int(input("Enter Length of Numbers: "))
nums = list(map(int, input().split()))
sum = 0

for i in range(length):
    sum += nums[i]
print(sum)