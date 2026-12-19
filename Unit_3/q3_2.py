# Name: Bipin Pandey
# Roll No: 10409
# Unit / Question: Unit 3, Q3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:<6}{self.name:<10}{self.department:<10}"
              f"{type(self).__name__:<18}{self.calculate_salary():>10.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.bonus = bonus

    def calculate_salary(self):
        hra = 0.20 * self.base_salary
        da = 0.10 * self.base_salary
        return self.base_salary + hra + da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.rate, self.hours = rate, hours

    def calculate_salary(self):
        return self.rate * self.hours

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance  # 0 to 1

    def calculate_salary(self):
        return self.base_salary * self.attendance

staff = [
    FullTimeEmployee("E01", "Asha", "CSE", 40000, 3000),
    PartTimeEmployee("E02", "Ravi", "Maths", 500, 60),
    Intern("E03", "Neha", "IT", 10000, 0.9),
]
print("Monthly Payroll Report")
for person in staff:
    person.display_info()
print("Total expenditure:", sum(p.calculate_salary() for p in staff))
