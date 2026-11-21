## string are immutable

name = "Sujeet"

''' You can't do this'''

# name[0] = "R" 



print(len(name))

for i in range(0,len(name)):
    print(name[i])


print("Upper case: {}".format(name.upper()))
print("Lower case: {}".format(name.lower()))
print("Original strin not changed: {}".format(name))
print("Capitalized: {}".format(name.capitalize()))
print("title: {}".format(name.title()))

name = "  Test This   "
print("lstrip:{}\nrstrip:{}".format(name.lstrip(),name.rstrip()))


# find first occurance index
print("find method:{}".format(name.find("This")))
print("find method:{}".format(name.find("T")))

#replace all occurances

print("replace T with S :{}".format(name.replace('T','S')))



text = "Apples, Bananas, Pineapples"

print(text.split())

splitted_text = text.split()

print(",".join(splitted_text))



### check string properties

a = "python123"

print(a.isalnum())
print(a.isdigit())
print(a.isalpha())
print(a.isupper())



## ascii value

print(ord('A'))
print(chr(65))