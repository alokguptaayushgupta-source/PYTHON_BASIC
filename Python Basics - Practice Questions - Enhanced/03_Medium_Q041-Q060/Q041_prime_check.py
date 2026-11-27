"""
Question Q041: Prime check

Problem statement:
Input n and determine whether it is prime using a loop and conditions. Treat numbers below 2 as not prime.

Example 1:
Input: 7
Output: Prime

Example 2:
Input: 12
Output: Not prime

Example 1:
Input: 7
Output: Prime

Example 2:
Input: 12
Output: Not prime

How to think about it:
1. Identify the input, expected output, and any special cases.
2. Work through Example 1 manually before writing code.
3. Break the task into small steps; use conditions, loops, arithmetic, or digit extraction as needed.
4. Check the result against both examples and add your own edge case.

Hints (not a full solution):
- Focus on the exact condition that makes a value count as valid.
- For digit problems, consider repeated use of n % 10 and n // 10.
- For range/sequence problems, decide clearly where the loop starts and ends.
- For patterns, think of each row separately and count what must be printed.

Test cases to try:
- The smallest valid input.
- A typical input like Example 1.
- A boundary or special case (zero, repeated digits, negative value, or no match, where applicable).

My approach (write this in your own words after thinking):
-

Complexity:
- Time: estimate how many times your loop runs.
- Space: note whether you use only a few variables or store a collection.
"""

# YOUR SOLUTION STARTS HERE
n = int(input("Enter a number: "))
p = 0
for i in range(1,n):
    if(n%i==0):
        p += 1
if(p>=2 or n<2):
    print("not prime")
else:
    print("prime")