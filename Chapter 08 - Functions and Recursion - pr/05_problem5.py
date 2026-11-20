def one_n(i,n):
    if i>n:
        return
    print(i)
    one_n(i+1,n)
one_n(1,6)
