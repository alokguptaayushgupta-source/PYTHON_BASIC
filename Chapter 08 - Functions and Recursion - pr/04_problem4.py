def pyttern(x):
    if x==0:
        return
    print ("*" * x)
    pyttern(x-1)
pyttern(6)