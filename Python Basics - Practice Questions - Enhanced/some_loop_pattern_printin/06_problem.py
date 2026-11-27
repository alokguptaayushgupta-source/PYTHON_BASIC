# 1 * 2 * 3 * 4 * 5

print(1,end=" ")
for i in range(2,6):
    print("*",i,end=" ")

for i in range(1,5):
    print(i,"*",end=" ")
print(5)

for i in range(1,6):
    print(i,end=" ")
    if i!=5:
        print("*",end=" ")