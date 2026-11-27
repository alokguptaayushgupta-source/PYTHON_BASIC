# * * * * *
# * * * * *
# * * * * *
# * * * * *
# * * * * *
# * * * * *

n = int(input("Enter a number : "))
for i in range(n+1):
    print(n * "* ")


for i in range(n+1):
    for i in range(n):
        print("*",end=" ")
    print()