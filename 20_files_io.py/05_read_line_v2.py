

'''reading file line by line'''

with open("20_files_io.py/resources/2010-summary.csv","r") as file:
    counter=1
    for line in file:
        print(counter,line)
        counter +=1



print("="*20)

with open("20_files_io.py/resources/2010-summary.csv","r") as file:
    line1 = file.readline()
    line2 = file.readline()
    print(line1)
    print(line2)


print("="*20)

''' reading line by line'''
with open("20_files_io.py/resources/2010-summary.csv","r") as file:
    while data := file.readline():
        print(data)





   
print("="*20)


with open("20_files_io.py/resources/2010-summary.csv","r") as file:
    for i in file:
        removed_new_line = i.strip()
        list_of_row_value = removed_new_line.split(",")
        print(list_of_row_value)



   