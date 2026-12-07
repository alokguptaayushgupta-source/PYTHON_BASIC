



for i in range (10):
    if i%2==0:
        print("skip")
        continue
    print(i)



n = 5
for n in range(1 , 1000):
    print(n)





number = (12,25,37,48,59,60)
for i in number:
    if i==37:
        print(i)
        break


p = 9
if p%10==0:
    print(100-p)
else:
    print(100-((10-(p%10))+p))


m =3
n=10
o = 0 
p = 0
for i in range(1,n+1):
    if i%m==0:
        o += i
    if i%m!=0:
        p += i
print(p-o)


i = 7
print(i//10)


accounts = [[1,2,3],[3,2,1]]
for i in accounts:
    total = 0
    for j in i:
        total += j
    print(total)

nums = [2,5,1,3,4,7]
n = len(nums)
first = nums[:n//2]
print(first)


candies = [2,3,5,1,3]
value = 0 
n = max(candies)
print(n)


command = "G()(al)"
command = command.replace("()","o")
command = command.replace("(al)","al")
command = command.replace("G","G")

print(command)


operations = ["X++","++X","--X","X--"]
X = 0
for i in operations:
    if(i=="++X"):
        X += 1
    elif(i=="X++"):
        X += 1
    elif(i=="--X"):
        X -= 1
    else:
        X -= 1
print(X)


n = []
nums = [0,2,1,5,3,4]
for i in nums:
    n.append([nums[i]])
    print(i)



grid = [[1,1,0,0],[0,0,1,0],[0,0,1,0],[0,0,0,1]]
m = len(grid)
n = len(grid[0])
row = [0] * m
col = [0] * n
for i in range(m):
    for j in range(n):
        if grid[i][j] == 1:
            row[i] += 1
            col[j] +=1
val = 0
for i in range(m):
    for j in range(n):
        if grid[i][j] == 1:
            if row[i] > 1 or col[j] > 1:
                val += 1
print(val)



name = "anuj"
if name =="alok" or "alo":
    print("lol")
else:
    print("chol")



n = 18
i = n
while i >= 5:
    n=n-n%5
    break
while n>=5:
    print(n)
    n = n-5



n = int(input())
print("*",end="")
for i in range(1,n):
    print(i , end="")
    if n != i:
        print("*",end="")

def is_prime(n):
  if n <= 1:
    return False

  divisor_count = 0
  for i in range(1, n + 1):
    if n % i == 0:
      divisor_count += 1

  return divisor_count == 2


num = int(input("Enter a number: "))
is_prime_num = is_prime(num)
print(f"The number is prime or not : {is_prime_num}")



i = 6
print(i++ + ++i + ++i)



name = "Alok"
if name == "Anuj" or "Aman":
    print("lolo")
else:
    print("colo")

x = 121344
num = str(x)
print(num[::-1])

a = "GreeksForGreeks"
print('"'+ a +'"')
