nums = [1,15,6,3]
sun = 0
nun = 0
for i in nums:
     sun += i
     while i > 0:
          nun += i%10
          i //= 10
print(sun - nun)
