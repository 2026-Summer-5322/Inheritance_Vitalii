import EmployeeClass as ec

name = input('Enter employee name: ')
number = input('Enter employee number: ')
shift = int(input('Enter shift (1 for Day, 2 for Night): '))
pay_rate = float(input('Enter hourly pay rate: $'))

worker = ec.ProductionWorker(name, number, shift, pay_rate)

print()
print('Employee Name:', worker.get_name())
print('Employee Number:', worker.get_number())
print('Shift:', worker.get_shift_name())
print(f'Hourly Pay Rate: ${worker.get_pay_rate():.2f}')
