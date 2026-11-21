'''
index()	    Returns the index of the first element with the specified value
insert()	Adds an element at the specified position

'''

fruits = ['apple','banana','orange']

print(fruits.index('apple'))
print(fruits.index('orange'))

fruits.insert(0, 'Avacado')

print(fruits)


'''
pop() 	    Removes the element at the specified position
remove()	Removes the item with the specified value
reverse()	Reverses the order of the list
sort()	    Sort the list in ascending order and return None.
'''

fruits = ['apple','banana','orange']
result = fruits.pop(0)

print(result)
print(fruits)

sip_number = ['10000','45000','2300', '8900','5000']


print(sip_number)
sip_number.reverse()

print(sip_number)


sip_number.sort()
print(sip_number)