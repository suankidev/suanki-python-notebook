
class Employee:
    company = "HP"

    def get_salary(self):
        return 34000
    
    def __str__(self) -> str:
        return Employee.company


'''self is reference to specific instance of class'''


e1 = Employee() # return __strt__
e2 = Employee() # return __str__

print(e1)
print(e2)
print(Employee.company)


