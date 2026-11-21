


class Employee:
    compnay = "HP"

    def __init__(self, name, salary) -> None:
        self.name = name
        self.salary = salary

    # instance method (default)
    def print_info(self):
        info = f"Then name is {self.name} and the salary is {self.salary}"
        print(info)
    
    ## static method does not know about instance method and variable
    @staticmethod
    def increasedSalary( salary):
        return salary + salary / 20
    
    @classmethod
    def print_company(cls):
        print(cls.compnay)

    
    @classmethod
    def change_company(cls, cmpny):
        cls.compnay = cmpny


e1 = Employee("Jack", 200000000)
e2 = Employee("Jill", 900000000)

e1.print_info()

print(Employee.increasedSalary(e1.salary))

e1.print_company()

e1.change_company("ACER")

## all of them now would be 'ACER'
e1.print_company()
e2.print_company()
print(Employee.compnay)