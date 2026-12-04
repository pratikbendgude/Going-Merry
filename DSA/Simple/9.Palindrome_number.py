#!/usr/bin/env python3


"""
9. Palindrome Number
Solved
Easy
Topics
premium lock iconCompanies
Hint

Given an integer x, return true if x is a palindrome, and false otherwise.

 

Example 1:

Input:x = 121
Output: true
Explanation: 121 reads as 121 from left to right and from right to left.

Example 2:

Input:x = -121
Output: false
Explanation: From left to right, it reads -121. From right to left, it becomes 121-. 
Therefore it is not a palindrome.

Example 3:

Input:x = 10
Output: false
Explanation: Reads 01 from right to left. Therefore it is not a palindrome.

 

Constraints:

    -231 <= x <= 231 - 1

"""

class Solution:
    def isPalindrome(self, x: int) -> bool:
        num = str(x)
        left = 0
        right = len(num)-1
        while left<=right:
            if num[left]!=num[right]:
                return False
            left+=1
            right-=1
        return True


"""
# LeetCode 9: Palindrome Number

### Approach: Two Pointers (String Conversion)

**Idea:** Convert the integer into a string and compare characters from both ends,
 moving towards the centre.

### Algorithm
1. Convert the integer into a string using `str(x)`.
2. Initialize two pointers:
   - `left = 0`
   - `right = len(num) - 1`
3. Run a loop while `left <= right`.
4. Compare `num[left]` and `num[right]`.
   - If they differ, return `False`.
   - Otherwise, move `left` forward and `right` backward.
5. If all comparisons match, return `True`.

### Example

**Input:** `x = 121`

`num = "121"`

| Iteration | left | right | Comparison | Result |
|---|---:|---:|---|---|
| 1 | 0 | 2 | '1' == '1' | Continue |
| 2 | 1 | 1 | '2' == '2' | Continue |

All characters match.

**Output:** `True`

### Key Points
- `str(x)` converts the integer into a string.
- `left` starts at the first character.
- `right` starts at the last character.
- Compare `num[left]` with `num[right]`, not with the index itself.
- Move both pointers towards the centre.
- Return `False` immediately if a mismatch occurs.
- Negative numbers are automatically handled because `'-'` won't match the corresponding 
  character at the other end.
- Single-digit numbers, including `0`, are palindromes.

### Complexity
Let `n` be the number of digits.

- **Time:** O(n) — at most half the digits are compared.
- **Auxiliary Space:** O(n) — string conversion creates a new string.

### Pattern to Remember
**Palindrome checking → Two Pointers from Opposite Ends.**

**Alternative approach to learn:** 
   Reverse the integer mathematically using `% 10` and `// 10`,
   without converting it into a string.
"""