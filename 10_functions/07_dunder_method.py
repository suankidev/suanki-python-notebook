class Employee:
    company = "HP"

    def __init__(self, name, salary) -> None:
        self.name = name
        self.salary = salary
    
    def __str__(self):
        return f"The name {self.name} and the salray is {self.salary}"
    
    ## mostly used for debuuging
    def __repr__(self):
        return f"name: {self.name}\nsalray: {self.salary}"
    
    def __len__(self):
        return len(self.name)


e = Employee("Harry", 379438)

print(e.name, e.salary)

print(e)
print(repr(e))

print(len(e))