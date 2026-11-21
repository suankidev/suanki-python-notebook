from typing import Any


class Employee:

    def __init__(self, name, salary) -> None:
        self.name = name
        self.salary = salary

    def get_name(self,) -> Any:
        return self.name
    
    def set_name(self, name):
        self.name = name
    

    


e = Employee("Jack", 34000)
e.projects = 6

print(e.projects)

print(e.get_name())
e.set_name("Sujeet")

print(e.get_name())



print("="*50)
###### but we want to access name with just e.get_name and e.set_name = "sujeet"

class Employee:
    def __init__(self, name: str, salary: int) -> None:
        self.name = name
        # Prefix with an underscore to denote an internal/private variable
        self._salary = salary 

    # GETTER: The @property decorator turns this method into a getter
    @property
    def salary(self) -> int:
        return self._salary

    # SETTER: The @<attribute_name>.setter decorator creates the setter
    @salary.setter
    def salary(self, new_salary: int) -> None:
        if new_salary < 0:
            raise ValueError("Salary cannot be negative!")
        self._salary = new_salary



e = Employee("Jack", 34000)


print(e.salary)  # Output: 34000


e.salary = 40000 
print(e.salary)  # Output: 40000

# This will trigger the ValueError in the setter validation
# e.salary = -5000