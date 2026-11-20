def n_one_n(n):
    if n==0:
        return
    print(n)
    n_one_n(n-1)
    print(n)
n_one_n(6)



