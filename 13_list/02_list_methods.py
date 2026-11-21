'''
Method	Description
append()	Adds an element at the end of the list
clear()	    Removes all the elements from the list
copy()	    Returns a copy of the list
count()	    Returns the number of elements with the specified value
extend()	Add the elements of a list (or any iterable), to the end of the current list
index()	    Returns the index of the first element with the specified value
insert()	Adds an element at the specified position
pop() 	    Removes the element at the specified position
remove()	Removes the item with the specified value
reverse()	Reverses the order of the list
sort()	    Sorts the list   
'''

marks = [54, 23, 64, 93, 32]

print(len(marks))


#append does not return None
result = marks.append(10)

# pointing to same object
marks_copy = marks
print(result, marks, id(marks)==id(marks_copy))

#modifying marks , to see marks_copy is modified ? Yes
marks.append(20)
print(marks_copy, marks, marks_copy == marks) # both are same list, so True

# modifying marks_copy , to see marks is modified ? Yes

marks_copy.append(50)

print(marks_copy, marks, marks == marks_copy) # both are same list, so True


print("=="*10)
'''
clear()	    Removes all the elements from the list
copy()	    Returns a copy of the list
'''
fruits = ['apple','banana','orange']

print(fruits)
fruits.clear()
print(fruits)

fruits = ['apple','banana','orange']
fruits_copy = fruits.copy()

# same, but unlike == , both pointing to different object
print(fruits, fruits_copy, id(fruits) == id(fruits_copy)) 


fruits.append("banana-2")

print(fruits, fruits_copy)


print("=="*10)

'''
count()	    Returns the number of elements with the specified value, case sensitive
extend()	Add the elements of a list (or any iterable), to the end of the current list
'''

fruits = [ 'Apple', 'Banana', 'Orange', 'Avacado', 'Orange', 'orange']


print(fruits.count('Orange'))



fruits.extend('Banana')

print(fruits)

fruits.extend(['Banana'])

print(fruits)