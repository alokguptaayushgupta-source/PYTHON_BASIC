# *********
#  *******
#   *****
#    ***
#     *
#     *
#    ***
#   *****
#  *******
# *********


n = 9
m = 1
o = 4
for i in range(10):
    if i<5:
        print(i*" ",n*"*")
        n-=2
    else:
        print(o*" ",m*"*")
        m+=2
        o-=1



for i in range(1,6):
    for j in range(i-1):
        print(" ",end="")
    for j in range(9-2*(i-1)):
        print("*",end="")
    print()
for i in range(1,6):
    for j in range(5-i):
        print(" ",end="")
    for j in range((2*i)-1):
        print("*",end="")
    print()