'''
Python – 50 Loop-Based Programming Problems
50 Problems  |  100 Test Cases  |  Basic to Advanced
Topics covered: variables, data types, operators, strings and string methods, conditional statements, lists and list methods, tuples, sets, dictionaries, for loops, while loops, nested loops, break and continue.
Important rule: Every problem requires at least one loop. Avoid built-in shortcuts such as sum(), max(), min(), sorted() and count() where the question asks you to implement the logic manually.
Student instructions
Read the problem and explanation before writing the program.
Use for, while or nested loops as appropriate.
Use conditional statements wherever required.
Test every program with both supplied test cases.
Handle relevant boundary cases such as zero, negative values and empty strings.

Section 1 – Basic Loops and Number Operations




2. Sum of Even and Odd Numbers
Accept N and calculate the sum of even numbers and odd numbers separately between 1 and N.
Explanation: Use a loop to visit every number. Check divisibility by 2 and update the corresponding sum.
Input
Expected Output
10
Even Sum: 30, Odd Sum: 25
5
Even Sum: 6, Odd Sum: 9


3. Multiplication Table with Conditions
Accept a number N and print its multiplication table from 1 to 10. Display only the results that are even.
Explanation: Generate each multiplication result inside a loop. Use an if condition to check whether the result is even.
Input
Expected Output
5
10 20 30 40 50
3
6 12 18 24 30


4. Count Digits Greater Than 5
Accept an integer and count how many digits are greater than 5.
Explanation: Extract the last digit using % 10, check whether it is greater than 5, and remove it using // 10.
Input
Expected Output
786542
3
12345
0


5. Product of Digits
Accept an integer and calculate the product of all its digits.
Explanation: Extract every digit and multiply it into a variable initialized to 1. Handle zero separately.
Input
Expected Output
234
24
105
0


6. Check Strong Number
Accept a number and check whether it is a strong number. A strong number is equal to the sum of the factorials of its digits.
Explanation: Extract each digit, calculate its factorial using an inner loop, and add the factorials. Compare the final sum with the original number.
Input
Expected Output
145
Strong Number
123
Not a Strong Number


7. Find GCD of Two Numbers
Accept two integers and find their greatest common divisor without using math.gcd().
Explanation: Use a loop to check common divisors or implement the Euclidean algorithm using repeated remainder operations.
Input
Expected Output
12, 18
6
20, 30
10


8. Find LCM of Two Numbers
Accept two integers and calculate their least common multiple without using math.lcm().
Explanation: Start checking multiples of the larger number until a number divisible by both inputs is found.
Input
Expected Output
4, 6
12
5, 10
10


9. Check Perfect Number
Accept a number and determine whether it is a perfect number. A perfect number equals the sum of its positive proper divisors.
Explanation: Use a loop to find all divisors except the number itself. Add them and compare the sum with the original number.
Input
Expected Output
6
Perfect Number
12
Not a Perfect Number


10. Find Prime Numbers Between Two Numbers
Accept a starting number and ending number. Print all prime numbers in that range.
Explanation: Use an outer loop for the range and an inner loop to check whether each number has any divisor other than 1 and itself.
Input
Expected Output
1, 10
2 3 5 7
10, 20
11 13 17 19


Section 2 – String and String Method Problems
11. Count Uppercase and Lowercase Characters
Accept a string and count uppercase and lowercase alphabets separately.
Explanation: Traverse each character and use isupper() and islower() to classify it.
Input
Expected Output
PyThOn
Uppercase: 3, Lowercase: 3
HELLOworld
Uppercase: 5, Lowercase: 5


12. Count Vowels, Consonants, Digits and Special Characters
Accept a string and count all four categories.
Explanation: Use a loop and combine isalpha(), isdigit(), and membership checks against aeiou. Classify remaining characters as special characters, including spaces.
Input
Expected Output
Hello123@
Vowels: 2, Consonants: 3, Digits: 3, Special: 1
Python45#
Vowels: 1, Consonants: 5, Digits: 2, Special: 1


13. Reverse a String Without Slicing
Accept a string and reverse it without using slicing or reversed().
Explanation: Traverse the string from the last index to the first and concatenate each character into a new string.
Input
Expected Output
Python
nohtyP
Hello
olleH


14. Check Palindrome String
Accept a string and check whether it is a palindrome. Ignore uppercase and lowercase differences.
Explanation: Convert the string to lowercase and reverse it using a loop. Compare the original normalized string with the reversed string.
Input
Expected Output
Madam
Palindrome
Python
Not Palindrome


15. Character Frequency Without count()
Accept a string and a character. Count how many times the character occurs without using count().
Explanation: Traverse every character and increase a counter whenever it matches the search character.
Input
Expected Output
programming, m
2
banana, a
3


16. Remove Duplicate Characters
Accept a string and remove repeated characters while preserving their first occurrence.
Explanation: Traverse each character. Add it to a new string only when it has not already appeared in the result.
Input
Expected Output
programming
progamin
banana
ban


17. Count Words Without Using split()
Accept a sentence and count the number of words without using split().
Explanation: Use a loop to identify when a sequence of non-space characters begins. Multiple consecutive spaces should count as a single separator.
Input
Expected Output
Python is very easy
4
I love Python
3


18. Find the Longest Word Without max()
Accept a sentence and identify the longest word without using max().
Explanation: Traverse each character and build a word. Whenever a space is encountered, compare the current word length with the longest word found so far.
Input
Expected Output
Python is programming language
programming
I love databases
databases


19. Check Password Strength
Accept a password and validate: minimum 8 characters, at least one uppercase letter, one lowercase letter, one digit and one special character.
Explanation: Traverse each character and maintain separate Boolean flags for each requirement. Use conditions after the loop to determine the result.
Input
Expected Output
Python@123
Strong Password
python123
Weak Password


20. Find the First Repeated Character
Accept a string and identify the first character that appears more than once while scanning from left to right.
Explanation: For every character, compare it with previously visited characters using a nested loop. Stop when the first repeated character is found.
Input
Expected Output
programming
r
abcdefa
a


Section 3 – Lists and List Methods with Loops
21. Calculate List Sum and Average
Accept a list of numbers and calculate the sum and average without using sum().
Explanation: Traverse every element and add it to a total variable. Divide the total by the number of elements.
Input
Expected Output
[10, 20, 30, 40]
Sum: 100, Average: 25
[5, 15, 25]
Sum: 45, Average: 15


22. Find Largest and Smallest Elements
Accept a list and find the largest and smallest elements without using max() or min().
Explanation: Assume the first element is both largest and smallest. Compare all remaining elements and update the values.
Input
Expected Output
[10, 5, 20, 8, 2]
Largest: 20, Smallest: 2
[45, 12, 78, 34]
Largest: 78, Smallest: 12


23. Sort a List in Ascending Order Without sort()
Accept a list of integers and arrange them in ascending order.
Explanation: Use nested loops to compare elements. Swap their positions whenever an earlier element is greater than a later element.
Input
Expected Output
[5, 2, 8, 1]
[1, 2, 5, 8]
[9, 4, 6, 3]
[3, 4, 6, 9]


24. Find the Second Largest Element
Accept a list of unique numbers and find the second-largest element without using sorting or max().
Explanation: Maintain the largest and second-largest values. Update them as you traverse the list.
Input
Expected Output
[10, 20, 5, 8, 15]
15
[4, 9, 2, 7]
7


25. Remove Duplicate Elements from a List
Accept a list and create another list containing unique elements while preserving their original order.
Explanation: Traverse the original list and check whether each element already exists in the result list. Append only new elements.
Input
Expected Output
[1, 2, 2, 3, 1, 4]
[1, 2, 3, 4]
[5, 5, 6, 7, 6]
[5, 6, 7]


26. Separate Even and Odd Numbers
Accept a list and create two lists containing even and odd numbers separately.
Explanation: Traverse the list, check each element using % 2, and use append() to add it to the correct list.
Input
Expected Output
[1, 2, 3, 4, 5, 6]
Even: [2, 4, 6], Odd: [1, 3, 5]
[10, 15, 20, 25]
Even: [10, 20], Odd: [15, 25]


27. Find Frequency of Every Element
Accept a list and display the frequency of each unique element without using count().
Explanation: Use nested loops. The outer loop selects an element, and the inner loop counts its occurrences. Avoid displaying duplicate frequency records.
Input
Expected Output
[1, 2, 2, 3, 1, 2]
1: 2, 2: 3, 3: 1
[5, 5, 6, 7]
5: 2, 6: 1, 7: 1


28. Find Common Elements in Two Lists
Accept two lists and display their common elements without duplicates.
Explanation: Use nested loops to compare each element of the first list with elements of the second list. Add matching elements only once.
Input
Expected Output
[1, 2, 3, 4], [3, 4, 5, 6]
[3, 4]
[10, 20, 30], [20, 40, 50]
[20]


29. Rotate a List by K Positions
Accept a list and an integer K. Rotate the list to the right K times without using slicing.
Explanation: Repeat K times. Use pop() to remove the last element and insert() to place it at the beginning.
Input
Expected Output
[1, 2, 3, 4, 5], K = 2
[4, 5, 1, 2, 3]
[10, 20, 30, 40], K = 1
[40, 10, 20, 30]


30. Merge Two Lists Without Using +
Accept two lists and create a third list containing all elements of both lists.
Explanation: Use one loop for the first list and another for the second list. Append each element to the result list.
Input
Expected Output
[1, 2, 3], [4, 5, 6]
[1, 2, 3, 4, 5, 6]
[10, 20], [30, 40]
[10, 20, 30, 40]


Section 4 – Tuples, Sets and Dictionaries with Loops
31. Find Frequency of Tuple Elements
Accept a tuple and display the frequency of every unique element without using count().
Explanation: Use nested loops. Select each element and compare it with every element in the tuple to calculate its frequency.
Input
Expected Output
(1, 2, 2, 3, 1, 2)
1: 2, 2: 3, 3: 1
(5, 5, 6, 7)
5: 2, 6: 1, 7: 1


32. Find Common Elements Between Two Sets
Accept two sets and identify their common elements using a loop.
Explanation: Traverse the first set and check whether each element exists in the second set. Add matching elements to a result set.
Input
Expected Output
{1, 2, 3, 4}, {3, 4, 5, 6}
{3, 4}
{10, 20, 30}, {20, 40, 50}
{20}


33. Find Unique Elements from Two Lists Using a Set
Accept two lists and identify all distinct elements using a set and a loop.
Explanation: Traverse both lists and add each element to a set. Sets automatically eliminate duplicates.
Input
Expected Output
[1, 2, 3], [3, 4, 5]
{1, 2, 3, 4, 5}
[10, 10, 20], [20, 30, 30]
{10, 20, 30}


34. Count Word Frequency Using a Dictionary
Accept a sentence and count the frequency of every word using a dictionary.
Explanation: Convert the sentence to lowercase and split it into words. Traverse the words and update the dictionary values using conditions.
Input
Expected Output
python is easy python is useful
python: 2, is: 2, easy: 1, useful: 1
hello world hello
hello: 2, world: 1


35. Find the Student with Highest Marks
Accept a dictionary containing student names and marks. Find the student with the highest marks without using max().
Explanation: Traverse dictionary items using a loop. Maintain the highest mark and the corresponding student name.
Input
Expected Output
{"Ravi": 85, "Anu": 92, "Kiran": 78}
Anu: 92
{"A": 65, "B": 88, "C": 75}
B: 88


36. Create a Dictionary from Two Lists
Accept one list containing student names and another containing marks. Create a dictionary by matching elements at corresponding positions. Assume equal lengths.
Explanation: Use a loop with indexes. Use the student name as the key and the corresponding mark as its value.
Input
Expected Output
["Ravi", "Anu", "Kiran"], [80, 90, 75]
{"Ravi": 80, "Anu": 90, "Kiran": 75}
["A", "B"], [60, 85]
{"A": 60, "B": 85}


37. Find Products Below Minimum Stock
Given a dictionary containing product names and stock quantities, display products whose stock is below 10.
Explanation: Traverse dictionary items. Use an if condition to check the stock quantity and add matching products to a new dictionary.
Input
Expected Output
{"Laptop": 5, "Mouse": 20, "Keyboard": 8}
Laptop: 5, Keyboard: 8
{"Pen": 15, "Book": 4}
Book: 4


38. Calculate Total Marks and Average Using a Dictionary
Accept a dictionary containing subject names and marks. Calculate the total and average marks without using sum().
Explanation: Traverse the dictionary values using a loop. Add each mark to the total and divide by the number of subjects.
Input
Expected Output
{"Python": 90, "SQL": 80, "Java": 70}
Total: 240, Average: 80
{"Python": 75, "SQL": 85}
Total: 160, Average: 80


Section 5 – Nested Loops and Pattern Problems
39. Print a Right-Angled Triangle
Accept N and print a right-angled triangle of stars.
Explanation: Use an outer loop for rows and an inner loop to print stars. The number of stars equals the current row number.
Input
Expected Output
3
* / ** / ***
4
* / ** / *** / ****


40. Print an Inverted Triangle
Accept N and print stars in decreasing order.
Explanation: The outer loop starts from N and decreases to 1. The inner loop prints the corresponding number of stars.
Input
Expected Output
3
*** / ** / *
4
**** / *** / ** / *


41. Print a Number Triangle
Accept N and print a triangle where each row contains numbers from 1 to the row number.
Explanation: Use nested loops. The outer loop controls the rows, and the inner loop prints numbers from 1 to the current row number.
Input
Expected Output
3
1 / 12 / 123
4
1 / 12 / 123 / 1234


42. Print a Pyramid Pattern
Accept N and print a centered star pyramid.
Explanation: Use nested loops. In each row, first print the required spaces and then print the required odd number of stars.
Input
Expected Output
3
  * /  *** / *****
4
   * /  *** /  ***** / *******


43. Print a Multiplication Table Grid
Accept N and print multiplication tables from 1 to N, each from 1 to 10.
Explanation: Use two nested loops. The outer loop selects the multiplication table, while the inner loop calculates its multiples.
Input
Expected Output
2
Row 1: 1 2 3 4 5 6 7 8 9 10; Row 2: 2 4 6 8 10 12 14 16 18 20
3
Rows for tables 1, 2 and 3 through multiplier 10


44. Print Floyd's Triangle
Accept N and print a triangle containing consecutive numbers.
Explanation: Use nested loops and a separate counter initialized to 1. Increase the counter after every printed number.
Input
Expected Output
3
1 / 2 3 / 4 5 6
4
1 / 2 3 / 4 5 6 / 7 8 9 10


Section 6 – Loop Control and Real-Time Logic Problems
45. ATM PIN Verification
Create a PIN verification program. Correct PIN is 1234. Give a maximum of 3 attempts. Display Access Granted when correct; otherwise display Card Blocked after 3 incorrect attempts.
Explanation: Use a while loop to control attempts. Use break when the correct PIN is entered.
Input
Expected Output
1111, then 1234
Incorrect PIN; Access Granted
1111, 2222, 3333
Card Blocked


46. Skip Negative Numbers and Calculate Positive Sum
Accept N numbers and calculate the sum of positive numbers only. Skip negative numbers using continue. Ignore zero.
Explanation: Traverse the inputs using a loop. If a number is negative or zero, skip the remaining statements in that iteration. Add positive numbers to the total.
Input
Expected Output
10, -5, 20, -2, 5
35
-10, 5, 15, -3
20


47. Stop When a Duplicate Number Is Entered
Continuously accept numbers. Stop when a number that has already been entered is received. Display all previously entered unique numbers.
Explanation: Maintain a list of entered numbers. Before appending a new number, check whether it already exists. Use break when a duplicate is found.
Input
Expected Output
10, 20, 30, 20
[10, 20, 30]
5, 8, 9, 5
[5, 8, 9]


48. Shopping Cart Total
Accept product prices one by one. Stop accepting prices when the user enters 0. Calculate the total amount.
Explanation: Use a while loop to accept prices. Add each positive price to the total. Use break when zero is entered.
Input
Expected Output
100, 200, 50, 0
Total: 350
500, 250, 0
Total: 750


49. Login System with Username and Password Validation
Create a login system: username admin, password Python@123, maximum 3 attempts. Display Login Successful when both are correct; otherwise display Account Locked after 3 failed attempts.
Explanation: Use a while loop to control attempts. Use string comparison and conditional statements to validate both credentials. Use break when login succeeds.
Input
Expected Output
Wrong credentials, then admin / Python@123
Invalid Credentials; Login Successful
Three wrong attempts
Invalid Credentials (3 times); Account Locked


50. Student Result Management System
Accept names and marks of N students. Grades: 90–100 A, 75–89 B, 60–74 C, 40–59 D, below 40 Fail. Marks outside 0–100 are invalid. Display each result and final passed/failed counts; do not count invalid marks.
Explanation: Use a loop to accept each student's details. Use if-elif-else to assign grades and maintain pass and fail counters.
Input
Expected Output
Ravi–95, Anu–80, Kiran–35
Ravi: A, Anu: B, Kiran: Fail. Passed: 2, Failed: 1
A–60, B–45, C–110, D–30
A: C, B: D, C: Invalid Marks, D: Fail. Passed: 2, Failed: 1


Topic Coverage Checklist
Topic
Question Numbers
Basic for/while loops and number operations
1–10
Operators and conditional statements
1–12, 19
Strings and string methods
11–20
Lists and list methods
21–30
Tuples
31
Sets
32–33
Dictionaries
34–38
Nested loops and patterns
20, 23, 27, 28, 39–44
break and continue
45–49
Real-time combined logic
45–50

Suggested Evaluation – 100 Marks
50 questions × 2 marks = 100 marks
1 mark: correct logic and loop implementation.
1 mark: correct output for the test cases.
Teacher note: These are problem statements, explanations and test cases. Solutions are intentionally not included so students can implement the programs independently.
'''