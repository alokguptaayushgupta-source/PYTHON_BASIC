"""
Question Q092: Repeated subtraction square root

Problem statement:
Input a non-negative integer n. Use the fact that 1 + 3 + 5 + ... + (2k-1) = k^2 to determine whether n is a perfect square and, if so, find k.

Example 1:
Input: 25
Output: 5

Example 2:
Input: 26
Output: 5 (integer square root by repeated subtraction approach)

Example 1:
Input: 25
Output: 5

Example 2:
Input: 26
Output: 5 (integer square root by repeated subtraction approach)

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
