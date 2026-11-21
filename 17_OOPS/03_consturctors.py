


class Employee:

    def __init__(self, salary:int, name:str, band:int) -> None:
        self.salary = salary
        self.name = name
        self.band = band

    def get_salary(self) -> int:
        return self.salary
    
    def get_info(self) -> None:
        print(f"The name of the employee is {self.name}, salary is {self.salary}")


print("="*50)

e1 = Employee(34000, "John Doe", 4)
e1.get_info()

print("="*50)

