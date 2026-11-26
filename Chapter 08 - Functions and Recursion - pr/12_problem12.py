from functools import reduce

number = [1, 2, 34, 5, 6]
a = reduce(lambda b, c: b + c, number)
print(a)