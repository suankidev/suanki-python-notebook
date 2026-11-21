


'''
rt: read text file ,t can be omiited 
'''

print("="*10)
f = open("20_files_io.py/resources/2010-summary.csv", "r")

content = f.read()

print(content)

f.close()

print("="*10)
