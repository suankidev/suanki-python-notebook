

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}


thisdict["year"] = 2018

## Update the "year" of the car by using the update() method:

thisdict.update({"year": 2020})

print(thisdict)


## removeing using pop()

result = thisdict.pop("model")

print(result)
print(thisdict)

## The popitem() method removes the last inserted item (in versions before 3.7, a random item is removed instead):


thisdict.popitem()
print(thisdict)


## del remove key

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

del thisdict["model"]

print(thisdict)

## clear the dictionary
thisdict.clear()

print(thisdict)