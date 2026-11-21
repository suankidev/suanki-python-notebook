

from functools import reduce

number = [12, 24, 5, 6, 7, 8, 3]


def reduce_number(x, y):
    return x + y


result = reduce(reduce_number, number)
result_by_lambda = reduce( lambda x,y: x+y, number)

print(result)
print(result_by_lambda)