# *********
#  *******
#   *****
#    ***
#     *

n = 0
for i in range(1,10):
    for j in range(i):
        print(" ",end="")
    for j in range(i+n,10):
        print("*",end="")
    print()
    n += 1



m = 9
for i in range(5):
    print(i*" ",m*"*",i*" ")
    m -= 2