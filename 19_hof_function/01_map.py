

numbers = [1,2,3,4,5,6,7]


def square(x):
    return x*x

new_number = list(map(lambda x: x*2, numbers))
new_number_v1 = list(map(square, numbers))

print(numbers)
print(new_number)
print(new_number_v1)