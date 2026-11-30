
# LOAN APPROVAL SYSTEM

max_loan = 0
base_fee = 0

# Check basic qualifications
if owner_age >= 21 and years_in_business >= 2.0 and has_defaults == False:

    print("BASELINE PASSED")

    # TIER 1: HIGH CREDIT SCORE
    if credit_score >= 720:

        max_loan = revenue * 3
        print("MAXIMUM LOANABLE AMOUNT IS SET TO", max_loan)
        print("HIGH CREDIT SCORE")

        if revenue >= 50000:
            print("REVENUE IS HIGHER THAN 50K")
            base_fee = max_loan * 0.015

        else:
            base_fee = max_loan * 0.02

    # TIER 2: MODERATE CREDIT SCORE
    elif credit_score >= 620:

        print("CREDIT SCORE WITHIN RANGE OF 620 TO 719")

        max_loan = revenue * 1.5
        print("MAXIMUM LOAN FOR THIS CREDIT SCORE IS", max_loan)

        if years_in_business >= 5:
            print("BUSINESS YEARS ARE MORE THAN 5 YEARS")
            base_fee = max_loan * 0.02

        else:
            base_fee = max_loan * 0.025

    # TIER 3: LOW CREDIT SCORE
    else:
        print("DECLINED: CREDIT SCORE TOO LOW!")

    # COLLATERAL VALIDATION
    if max_loan > 0:

        if collateral_value >= max_loan:
            print("ACCEPTED:", collateral,
                  "with a value of", collateral_value)
        else:
            print("REJECTED: INSUFFICIENT COLLATERAL VALUE")
            print("Collateral:", collateral)
            print("Collateral Value:", collateral_value)

    # ADDITIONAL CHARGES
    surge_fee_rate = base_fee
    print("ADDITIONAL CHARGE:", surge_fee_rate)

else:
    print("BASELINE FAILED")
    print("LOAN APPLICATION REJECTED")
