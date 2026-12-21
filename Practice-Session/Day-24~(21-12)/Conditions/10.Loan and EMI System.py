print('''10. Smart Loan Eligibility and EMI Estimation System 
Question: Develop a loan eligibility and EMI estimation application. 
Accept the following details: 
• Applicant name 
• Applicant age 
• Monthly salary 
• Existing monthly loan commitments 
• Requested loan amount 
• Credit score 
Apply the following eligibility conditions: 
1. Applicant must be at least 21 years old and not older than 60 years. 
2. Monthly salary must be ₹25,000 or above. 
3. Credit score must be 650 or above. 
4. Existing monthly loan commitments must not exceed 40% of the monthly salary. 
5. Requested loan amount must not exceed 20 times the monthly salary. 
If all conditions are satisfied: 
• Display the loan approval message. 
• Calculate an estimated monthly EMI using a simple fixed repayment estimate: divide the 
requested loan amount by 60 months. 
• Display the estimated monthly EMI. 
Otherwise, display the reason for loan rejection. 
Concepts to Use: 
• input() function 
• int() and float() type conversion 
• if-elif-else statement 
• Nested conditional statements 
• Logical operators (and, or) 
• Comparison operators 
• Arithmetic operators 
• F-string formatting 
''')
print()


print("\n--- Loan Eligibility and EMI Estimation System ---")

name = input("Enter Applicant Name: ")
age = int(input("Enter Applicant Age: "))
salary = float(input("Enter Monthly Salary: "))
commitments = float(input("Enter Existing Monthly Loan Commitments: "))
loan_amount = float(input("Enter Requested Loan Amount: "))
credit_score = int(input("Enter Credit Score: "))

# Validate input values
if age <= 0 or salary <= 0 or commitments < 0 or loan_amount <= 0 or credit_score < 0:
    print("\nInvalid input. Please enter valid values.")

else:
    # Check eligibility conditions
    if age < 21 or age > 60:
        print("\nLoan Rejected: Applicant age must be between 21 and 60.")

    elif salary < 25000:
        print("\nLoan Rejected: Monthly salary must be at least Rs. 25,000.")

    elif credit_score < 650:
        print("\nLoan Rejected: Credit score must be at least 650.")

    elif commitments > salary * 0.40:
        print("\nLoan Rejected: Existing commitments exceed 40% of salary.")

    elif loan_amount > salary * 20:
        print("\nLoan Rejected: Requested loan exceeds 20 times monthly salary.")

    else:
        emi = loan_amount / 60

        print("\n--- Loan Approval Details ---")
        print(f"Applicant Name: {name}")
        print(f"Monthly Salary: Rs. {salary:.2f}")
        print(f"Requested Loan: Rs. {loan_amount:.2f}")
        print(f"Credit Score: {credit_score}")
        print("Loan Status: APPROVED")
        print(f"Estimated Monthly EMI: Rs. {emi:.2f}")
        print("Estimated Repayment Period: 60 Months")
