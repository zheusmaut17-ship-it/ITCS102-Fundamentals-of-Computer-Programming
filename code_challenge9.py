
# TARGET 1: LOAN CALCULATOR

loan_amount = float(input("Enter the loan amount ---> "))
loan_years = int(input("Enter the loan period in years ---> "))

interest_rate = 0.00256

total_months = loan_years * 12
monthly_principal = loan_amount / total_months
remaining_balance = loan_amount

print("\nMonth\tPayment\t\tInterest\tPrincipal\tRemaining Loan")

for month in range(1, total_months + 1):
    interest = remaining_balance * interest_rate
    monthly_payment = monthly_principal + interest
    remaining_balance -= monthly_principal

    if month == total_months:
        remaining_balance = 0

    print(
        str(month) + "\t" +
        format(monthly_payment, ".2f") + "\t\t" +
        format(interest, ".2f") + "\t\t" +
        format(monthly_principal, ".2f") + "\t\t" +
        format(remaining_balance, ".2f")
    )


# CHALLENGE 2: HOLLOW PYRAMID

rows = int(input("\nEnter number of rows: "))

for row in range(rows):
    for space in range(rows - row - 1):
        print(" ", end="")

    for column in range(2 * row + 1):
        if column == 0 or column == 2 * row or row == rows - 1:
            print("*", end="")
        else:
            print(" ", end="")

    print()


# CHALLENGE 3: STAR PATTERN

rows = int(input("\nEnter number of rows: "))

for row in range(rows):
    for column in range(rows):
        if row == 0 or row == rows - 1 or column == rows - row - 1:
            print("*", end="")
        else:
            print(" ", end="")

    print()
