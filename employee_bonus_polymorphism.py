class Employee:
    def __init__(self,name,emp_id,salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary
    
    def calculate_bonus(self):
        return 0

class Developer(Employee):
    def calculate_bonus(self):
        return self.salary * 0.10

class Manager(Employee):
    def calculate_bonus(self):
        return self.salary * 0.20
def display(employee):
    bonus = employee.calculate_bonus()
    print(employee.name,"bonus: ",bonus)

e1 = Developer("John",101,50000)
e2 = Manager("David",102,80000)
display(e1)
display(e2)
