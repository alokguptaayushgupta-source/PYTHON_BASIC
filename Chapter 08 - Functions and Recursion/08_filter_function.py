number = [1,2,3,4,5,6,7,8,9]
def a(num):
    return num%2==0
result = filter(a,number)
print(list(result))