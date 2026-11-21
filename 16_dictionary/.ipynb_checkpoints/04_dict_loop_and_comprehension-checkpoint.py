


thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

print("="*20)

for x in thisdict:
    print(thisdict[x])

print("="*20)

for x in thisdict.values():
    print(x)


print("="*20)

for x in thisdict.keys():
    print(x)


print("="*20)

for x, y in thisdict.items():
  print(x, y)
