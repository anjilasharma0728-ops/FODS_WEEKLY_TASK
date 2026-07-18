gross_salary = float(input("Enter Gross Salary (£): "))

if gross_salary <= 12500:
    tax = 0

elif gross_salary <= 50000:
    tax = gross_salary * 0.20

elif gross_salary <= 125000:
    tax = gross_salary * 0.40

else:
    tax = gross_salary * 0.45

net_salary = gross_salary - tax

print("\nGross Salary =", gross_salary)
print("Tax =", tax)
print("Net Salary =", net_salary)