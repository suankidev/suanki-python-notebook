
class Animal:
    location = "Australia"
    
    def __init__(self, name) -> None:
        self.name = name
    

    def speak(self) -> None:
        print("Generic animal sound")


class Dog(Animal):
    pass

class Cat(Animal):
    def speak(self) -> None:
        return super().speak()
    
class Mouse(Animal):
    def speak(self) -> None:
        print("chi chi chi animal sound")

animal = Animal("Dog")
dog = Dog("Dog")
cat = Cat("Cat")
mouse = Mouse("Mouse")


animal.speak()
dog.speak()
cat.speak()
mouse.speak()
print(mouse.location)