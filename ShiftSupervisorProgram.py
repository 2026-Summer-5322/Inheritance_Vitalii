import EmployeeClass as ec

name = input('Enter supervisor name: ')
number = input('Enter employee number: ')
salary = float(input('Enter annual salary: $'))
bonus = float(input('Enter annual production bonus: $'))

supervisor = ec.ShiftSupervisor(name, number, salary, bonus)

print()
print('Supervisor Name:', supervisor.get_name())
print('Employee Number:', supervisor.get_number())
print(f'Annual Salary: ${supervisor.get_salary():,.2f}')
print(f'Production Bonus: ${supervisor.get_bonus():,.2f}')
print(f'Total Compensation: ${supervisor.get_salary() + supervisor.get_bonus():,.2f}')
