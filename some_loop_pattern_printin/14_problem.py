# *
# **
# ***
# ****
# *****
# ****
# ***
# **
# *

n = 1
for i in range(1,10):
    if i>5:
        print((5-n) * "*")
        n+=1
    else:
        print(i*"*")


for i in range(1,6):
    for j in range(i):
        print("*",end="")
    print()
for i in range(1,5):
    for j in range(5-i):
        print("*",end="")
    print()


