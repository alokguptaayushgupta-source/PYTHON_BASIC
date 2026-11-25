def one_n(n):
    if n==0:
        return
    one_n(n-1)
    print(n)
one_n(9)

