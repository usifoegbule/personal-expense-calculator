# Personal Expense Calculator
# Created by Usifo Egbule

print("================================")
print("     PERSONAL EXPENSE CALCULATOR")
print("================================")

income = float(input("Enter your monthly income (£): "))
rent = float(input("Enter your monthly rent (£): "))
food = float(input("Enter your monthly food expenses (£): "))
transport = float(input("Enter your transport expenses (£): "))
other = float(input("Enter other monthly expenses (£): "))

total_expenses = rent + food + transport + other
balance = income - total_expenses
Calculate the money remaining after all monthly expenses
print("\n========== MONTHLY SUMMARY ==========")
print(f"Monthly income: £{income:.2f}")
print(f"Total expenses: £{total_expenses:.2f}")
print(f"Remaining balance: £{balance:.2f}")

if balance > 0:
    print("You have money remaining. Well done!")
elif balance == 0:
    print("Your income has been fully spent.")
else:
    print("Warning: Your expenses exceed your income!")

print("=====================================")
