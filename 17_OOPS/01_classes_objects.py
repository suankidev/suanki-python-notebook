'''
Class: A blueprint that has properites and behaviour
object: Specific instance created from class

 
4-piller of OOPs

Abstraction
Encapsulation
Inheritance
Polymorphism
'''

class Animal:
    pass




cat = Animal()


print(cat)


## constructor 
class Car:

    def __init__(self, name, brand):
        self.name =  name
        self.brand = brand


vw_taigun = Car('Taigun','Volkswagen')

print(vw_taigun.name)
print(vw_taigun.brand)

print("="*50)
#### 

class Employee:
    company = "HP"

    def get_salary(self):
        return 34000
    


e = Employee()

print(e.get_salary())
print(e.company)


print("="*50)

e2 = Employee()

print(e2.get_salary())
print(e2.company)


