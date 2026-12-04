#!/usr/bin/env python3




"""
66. Plus One
Solved
Easy
Topics
premium lock iconCompanies

You are given a large integer represented as an integer array digits, 
where each digits[i] is the ith digit of the integer. 
The digits are ordered from most significant to least significant in left-to-right order.
The large integer does not contain any leading 0's.

Increment the large integer by one and return the resulting array of digits.

 

Example 1:

Input: digits = [1, 2, 3]

Output: [1,2,4]

Explanation:

The array represents the integer 123. Incrementing by one gives 123 + 1 = 124. 
The last digit is less than 9, so only it changes.

Example 2:

Input: digits = [4, 3, 2, 1]

Output: [4,3,2,2]

Explanation:

The array represents the integer 4321. Incrementing by one gives 4321 + 1 = 4322. 
The leading digits are untouched.

Example 3:

Input: digits = [9, 9, 9, 9]

Output: [1,0,0,0,0]

Explanation:

The array represents the integer 9999. Incrementing by one gives 9999 + 1 = 10000. Every 9 becomes 0 and carries one to the left, and the final carry adds a new leading 1, so the result is one digit longer.

Example 4:

Input: digits = [9]

Output: [1,0]

Explanation:

​​​​​​​The array represents the integer 9. 
Incrementing by one gives 9 + 1 = 10. 
This is the smallest case where the result is longer than the input.

 

Constraints:

    1 <= digits.length <= 100
    0 <= digits[i] <= 9
    digits does not contain any leading 0's.


"""


class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        num = int("".join(map(str, digits)))
        num+=1
        digits = [int(d) for d in str(num)]
        return digits


"""
# LeetCode 66: Plus One

### Approach: Integer Conversion

**Idea:** Convert the digit array into an integer, increment it by one, 
and convert the result back into a list of digits.

### Algorithm
1. Use `map(str, digits)` to convert each digit into a string.
2. Use `"".join()` to combine the digits into one string.
3. Convert the string into an integer using `int()`.
4. Increment the integer by one.
5. Convert the resulting integer back into a string.
6. Use list comprehension to convert each character into an integer.
7. Return the updated digit array.

### Example

**Input:** `digits = [1, 2, 3]`

| Operation | Result |
|---|---|
| Convert digits to string | `"123"` |
| Convert string to integer | `123` |
| Increment by one | `124` |
| Convert integer to string | `"124"` |
| Convert into digit array | `[1, 2, 4]` |

**Output:** `[1, 2, 4]`

### Key Points
- `map(str, digits)` converts individual digits into strings.
- `"".join()` combines strings without separators.
- `int()` converts the combined string into an integer.
- `str()` converts the result back into a string.
- List comprehension converts individual characters into integers.
- Python supports arbitrarily large integers, but modern Python may impose a configurable limit 
  on decimal string-to-integer conversions. Therefore, this approach has a limitation for sufficiently long inputs.

### Complexity
Let `n` be the number of digits.

- **Time:** O(n) for digit conversion and processing.
- **Auxiliary Space:** O(n) for the intermediate string and resulting list.

### Pattern to Remember
**Digit array → Integer conversion → Arithmetic operation → Digit array.**

**Alternative approach to learn:** Carry propagation from right to left, 
  which avoids converting the entire array into an integer.
"""