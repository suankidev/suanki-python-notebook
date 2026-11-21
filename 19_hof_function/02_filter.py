


def is_greater_than_9(x):
    if x > 9:
        return True
    else:
        return False




numbers =  [ 2,34,5,2,6,78,3,4,6,6]


filtered_numbers = list( filter(is_greater_than_9, numbers) )

print(numbers)
print(filtered_numbers)


filtered_numbers = list ( filter(lambda x: x > 9, numbers))

print(filtered_numbers)



fruits = [
 'apple',
 'orange',
 None,
 True,
 'avacado'
]

## take only string from fruits list

def filter_fruit(x):
    if isinstance(x, str ):
        return True
    else:
       return False


result = list( filter(filter_fruit, fruits))

print(result)