class Employee:
    def __init__(self, name, number):
        self.name = name
        self.number = number

    def get_name(self):
        return self.name

    def get_number(self):
        return self.number

    def set_name(self, name):
        self.name = name

    def set_number(self, number):
        self.number = number


class ProductionWorker(Employee):
    def __init__(self, name, number, shift, pay_rate):
        Employee.__init__(self, name, number)
        self.shift = shift
        self.pay_rate = pay_rate

    def get_shift(self):
        return self.shift

    def get_pay_rate(self):
        return self.pay_rate

    def set_shift(self, shift):
        self.shift = shift

    def set_pay_rate(self, pay_rate):
        self.pay_rate = pay_rate

    def get_shift_name(self):
        if self.shift == 1:
            return 'Day'
        elif self.shift == 2:
            return 'Night'
        else:
            return 'Unknown'


class ShiftSupervisor(Employee):
    def __init__(self, name, number, salary, bonus):
        Employee.__init__(self, name, number)
        self.salary = salary
        self.bonus = bonus

    def get_salary(self):
        return self.salary

    def get_bonus(self):
        return self.bonus

    def set_salary(self, salary):
        self.salary = salary

    def set_bonus(self, bonus):
        self.bonus = bonus
