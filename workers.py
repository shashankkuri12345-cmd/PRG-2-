name = input("Enter employee name: ")
wage = float(input("Enter daily wage: "))
days = int(input("Enter working days: "))

total_wages = (wage * days) + 200

print("Employee Name:", name)
print("Daily Wage:", wage)
print("Working Days:", days)
print("Total Wages: Rs.", total_wages)