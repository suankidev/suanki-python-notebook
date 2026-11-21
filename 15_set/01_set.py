'''
A set is a collection which is unordered, unchangeable*, and unindexed.

* Note: Set items are unchangeable, 
but you can remove items and add new items.
'''

s = {10,20,90,40}

print(type(s))

# not subscriptable , no slicing is allowed b/c not ordered collection


print(id(s))
s.add(10)

print(id(s))

s.remove(40)

print(s)

## remove throw error when element is not preesnt..to be safe use discard


s.discard(900)