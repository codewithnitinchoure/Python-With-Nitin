# Create a class named Employee.

# Requirements:
# 1. Constructor: name, salary.
# 2. Create a method calculate_bonus().
# 3. Apply these conditions:
#    - Salary >= 50000 → Bonus = 20% of salary.
#    - Salary >= 30000 → Bonus = 10% of salary.
#    - Salary below 30000 → Bonus = 5% of salary.
# 4. Create a method display_details() to display name, salary, and bonus.
# 5. Create two employee objects.


class Employee():

    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def calculate_bonus(self):
        if self.salary >= 50000:
            self.bonus = self.salary * 20/100
        elif self.salary >= 30000:
            self.bonus = self.salary * 10/100
        elif self.salary <= 30000:
            self.bonus = self.salary * 5/100


    def display_details(self):
        print("Name:",self.name)
        print("salary:",self.salary)
        print("bouns",self.bonus)


s = Employee("Nitin Choure",950000)
s.calculate_bonus()
s.display_details()

n = Employee("Kiran patil", 350000)
n.calculate_bonus()
n.display_details()

