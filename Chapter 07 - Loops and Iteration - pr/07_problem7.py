n = int(input("Enter a number: "))

for i in range(1,n+1):
    print("  "* (n-i),end="")
    print(" *"* (2*i-1),end="")
    print("")


x = 0
n = [[-1],[2,3],[1,-1,-3]]
for i in n:
    m = (min(i))
    x += m
print(x)


s = ["h","e","l","l","o"]
n = len(s)
m = 0
for i in range(s[0],s[-1]):
    print(i)


s = ['h','e','l','l','o','w']
n = 0
m = len(s)-1
while n<m:
    s[n],s[m]=s[m],s[n]
    n += 1
    m -= 1



z = "hello"
print(z.split())


v = 0
s = [[1,5],[7,3],[3,5]]
m = max(s)
for i in m:
     v += i
print(v)

sum = ""
bol = 0
word1 = "abc"
word2 = "pqr"
m = max(len(word1),len(word2))
print(m)




nums = [1,2,3,1,1,3]
sum = 0
bum = 0
for i in range(len(nums)):
     sum += 1
     for j in range(sum,len(nums)):
          if(nums[i] == nums[j]):
               bum += 1
print(bum)



nums = [2,1,3]
n = max(nums)
mum = 0
while len(nums)==bum:   
    if nums[i] < 3 :
        nums[i] += 1
    else:
         mum += 1
print(mum)


n = 4
if n <= 1:
    print(n)
            
a,b = 0,1
for i in range(n - 1):
    value = a+b
    a = b
    b = value
            
print(b)


import math
num = 16
root = math.isqrt(num)
print(root)



s = "ahbgdhrdffc"
t = "abc"
i, j = 0, 0
while i < len(t) and j < len(s):
    if t[i] == s[j]:
        i += 1
    j += 1
print(i == len(t))



nums = [1,15,6,3]
sun = 0
nun = 0
for i in nums:
     sun += i
     while i > 0:
          nun += i%10
          i //= 10
print(sun - nun)



