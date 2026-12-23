print('''6. Find second largest element
Find the second largest distinct element.
Input:
6
10 40 20 40 30 50
Output:
40
''')
print()

lst = [10, 40, 20, 40, 30, 50]
sec_larg = lst[0]

for num in lst:
    if num > sec_larg:
        sec_larg = num

largest = sec_larg
sec_larg = None

for num in lst:
    if num != largest and (sec_larg is None or num > sec_larg):
        sec_larg = num

print(sec_larg)
    