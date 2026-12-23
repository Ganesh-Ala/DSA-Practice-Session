print('''5. Reverse a list
Reverse a list without using reverse() or slicing.
Input:
5
10 20 30 40 50
Output:
50 40 30 20 10
''')
print()

lst = [10, 20, 30, 40, 50]
res = []

for num in lst:
    res.insert(0, num)
print(res)

print(lst[::-1])