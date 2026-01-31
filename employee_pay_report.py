import csv

employee_file = csv.reader(open('employee_data.csv', 'r'), delimiter=',')

next(employee_file)

for rec in employee_file:
    print(f'First Name: {rec[1]}')
    print(f'Last Name: {rec[2]}')
    print(f'Salary: ${float(rec[3]):,.2f}')

    bonus = float(rec[3]) * float(rec[4])
    print(f"Bonus amount: {bonus:,.2f}")

    total_pay = float
    (rec[3]) + bonus

    print(f"Total pay: {total_pay:,.2f}")

    input()
