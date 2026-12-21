print('''7. ATM Withdrawal Validation System 
Question: Develop an ATM withdrawal validation application. 
Accept the following details: 
• Account holder name 
• Account balance 
• Withdrawal amount 
• ATM PIN 
Assume the correct ATM PIN is 1234. 
Apply the following conditions: 
1. If the entered PIN is incorrect, display an invalid PIN message. 
2. If the withdrawal amount is less than or equal to zero, display an invalid amount message. 
3. If the withdrawal amount exceeds the account balance, display insufficient balance. 
4. If the withdrawal amount is a multiple of ₹100 and all other conditions are satisfied, process the withdrawal. 
5. Otherwise, display an appropriate withdrawal amount error. 
Display the transaction status and remaining account balance. 
Concepts to Use: 
• input() function 
• int() and float() type conversion 
• if-elif-else statement 
• Nested conditional statements 
• Logical operators (and, or) 
• Comparison operators 
• Modulus operator (%) 
• Arithmetic operators 
• F-string formatting
''')
print()

name = input("Enter Your Name: ")
balance = int(input("Enter Account Balance: "))
withdrawal = int(input("Enter Withdrawal Amount: "))
pin = int(input("Enter Your PIN: "))

if pin != 1234:
    status = "Invalid PIN"
elif withdrawal <= 0:
    status = "Invalid Amount"
elif withdrawal > balance:
    status = "Insufficient Balance"
elif withdrawal % 100 != 0:
    status = "Withdrawal amount must be a multiple of ₹100"
else:
    balance -= withdrawal
    status = "Withdrawal Successful"

print(f"Account Holder: {name}")
print(f"Transaction Status: {status}")
print(f"Remaining Balance: ₹{balance}")