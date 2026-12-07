# 1        1
# 22      22
# 333    333
# 4444  4444
# 5555555555



n = 8 
for i in range(1,6):
    for j in range(1,i+1):
        print(i,end="")
    print(n*" ",end="")
    n-=2
    for j in range(i,0,-1):
        print(i,end="")
    print()