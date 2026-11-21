


def info(name, age, salary):
    print(f"welcome {name} your age is {age} and salary is {salary}")

def info_v1(**kwargs):
    for i, j in kwargs.items():
        print(i,j)



dict = {
    "name": "Sujeet",
    "age": 22,
    "salary" : 237293
}

info(**dict)
info_v1(name="Sujeet",age="22", salary=247293)

print("="*10)
def info_v3(*args, **kwargs):
    print(args)
    print(kwargs)



info_v3(4,5,6, name="Rajoo", salary=23920)