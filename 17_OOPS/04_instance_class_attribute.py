



class Employee:
    # this is class attribute
    company = "Asus"

    def __init__(self, salary:int, name:str, band:int, company:str) -> None:
        ''' these are instant specific attributes'''
        self.salary = salary
        self.name = name
        self.band = band
        self.company = company
        self.sub_company = "sub" + company

    def get_salary(self) -> int:
        return self.salary
    
    def get_info(self) -> None:
        print(f"The name of the employee is {self.name}, salary is {self.salary}")


print("="*50)

e1 = Employee(34000, "John Doe", 4, "Tesla")
e1.get_info()
print(e1.company) ## this will print instance attribute whenever present
print(Employee.company) ## class attribute directly accessed 
print("="*50)
## object introspect

print(dir(e1)) # print all the attributes and method present for object


print("="*50)



