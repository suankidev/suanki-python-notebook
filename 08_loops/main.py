for i in range(1,6):
    print(i)


print(":while loop:")
i = 1
while(i<6):
    print(i)
    i+=1



print("## Brake and continue in the loop")


for i in range(1,21):
    if i == 5:
        continue
    if i == 11:
        break

    print(i)