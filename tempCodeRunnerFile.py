
n = int(input())
print("*",end="")
for i in range(1,n):
    print(i , end="")
    if n != i:
        print("*",end="")