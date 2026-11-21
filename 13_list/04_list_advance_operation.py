
# list comprehension

square_list = [i*i for i in range(1,11)]

print(square_list)



# apply map function of the list
result = map(lambda x: x*x, square_list )

print(list(result))

# apply function on list