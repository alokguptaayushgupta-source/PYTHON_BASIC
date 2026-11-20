def n_one(n):
    if n<1:
        return
    print(n)
    n_one(n-1)
n_one(6)
