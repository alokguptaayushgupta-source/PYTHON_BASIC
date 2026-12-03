# * 1 * 2 * 3 * 4 * 5 *


print("*" , end=" ")
for i in range(1,6):
    print(i , "*" , end=" ")



for i in range(1,6):
    print("*",i,end=" ")
print("*",end="")


for i in range(1,7):
    print("*",end=" ")
    if i != 6:
        print(i,end=" ")