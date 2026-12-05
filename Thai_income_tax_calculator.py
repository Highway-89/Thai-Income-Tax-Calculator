#Thai income tax calculator
#Not a finished project. The number might be wrong.
user_input = input("Please enter your yearly income (or salary * months): ")
if "*" in user_input:
    parts = user_input.split("*")
    income = float(parts[0]) * float(parts[1])
else:
    income = float(user_input)
#Deduction
#Personal expense is half of the income but not more than 100,000 THB.
personal_expense = income / 2
if personal_expense > 100000:
    personal_expense = 100000
else:
    personal_expense = income / 2

personal_deduction = 60000
#Social Security based on Thai law.
SSO = 0
if income < 204000:
    SSO = 0
else:
    SSO = 12 * 875
#To calculate progressive tax, the amount to use should be the net income minus previous tax base, not the amount after the deduction.
total_deduction = personal_expense + personal_deduction + SSO
net_income = income - total_deduction
if net_income < 150000:
    print("There's no income tax")
elif 150001 < net_income < 300000:
    print("Your tax base is 5%")
    print (f"Your income tax is {(net_income - 150000) * 0.05:,.2f}")
elif 300001 < net_income < 500000:
    print("Your tax base is 10%")
    print(f"Your income tax is {(net_income - 300000) * 0.1:,.2f}")
elif 500001 < net_income <750000:
    print("Your tax base is 15%")
    print(f"Your income tax is {(net_income - 500000) * 0.15:,.2f}")
elif 750001 < net_income < 1000000:
    print("Your tax base is 20%")
    print(f"Your income tax is {(net_income - 750000) * 0.20:,.2f}")
elif 1000000 < net_income < 2000000:
    print("Your tax base is 25%")
    print(f"Your income tax is {(net_income - 1000000) * 0.25:,.2f}")
elif 2000001 < net_income < 5000000:
    print("Your tax base is 30%")
    print(f"Your income tax is {(net_income - 2000000) * 0.30:,.2f}")
else:
    print("Your tax base is 35%")
    print(f"Your income tax is {(net_income - 5000000) * 0.35:,.2f}")
#This infomation is for manually calculation to recalculate and recheck if the code is calculate right.
print(f"Your net income is {net_income:,.2f}")
print(f"Your total deduction is {total_deduction:,.2f}")
print(f"Your personal expense is {personal_expense:,.2f}")
