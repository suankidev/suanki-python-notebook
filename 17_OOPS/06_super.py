class Animal:
    location = "Gorakhpur"

    def __init__(self, name) -> None:
        self.name = name

    def speak(self):
        print("Speaking now....", end=' ')



class Bird(Animal):
    def __init__(self, name, wingspan) -> None:
        super().__init__(name)
        self.wingspan = wingspan
    
    def speak(self):
        super().speak()
        print("Chi..chu..chi.chi")
    


b = Bird("Vulture", .2)

print(b.name)
print(b.location)
print(b.wingspan)
b.speak()