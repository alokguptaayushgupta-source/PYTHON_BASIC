# ABCDE
# ABCD
# ABC
# AB
# A

for i in range(1,6):
    for j in range(6-i):
        print(chr(j+65),end="")
    print()


n=5
for i in range(65,70):
    for j in range(65,65+n):
        print(chr(j),end="")
    n-=1
    print()
