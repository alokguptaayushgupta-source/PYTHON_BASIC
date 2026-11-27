n = 28
m = 1
i = 2

while i*i<=n:
    if n % i == 0:
        m += i
        r = n // i
        if r != i:
            m += r
    i += 1 
print(m)