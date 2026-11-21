thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

x = thisdict.get("model")
print(x)


x = thisdict.keys()

print(x)


car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = car.keys()

print(x) #before the change

car["color"] = "white"

print(x) #after the change

x = thisdict.values()

print(x)


x = thisdict.items()

print(x, type(x))


thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}


if "model" in thisdict:
  print("Yes, 'model' is one of the keys in the thisdict dictionary")