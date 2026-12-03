#!/usr/bin/env python3



"""
35. Search Insert Position
Solved
Easy
Topics
premium lock iconCompanies

Given a sorted array of distinct integers and a target value, return the index if the target is found. 
If not, return the index where it would be if it were inserted in order.

You must write an algorithm with O(log n) runtime complexity.

 

Example 1:

Input: nums = [1,3,5,6], target = 5
Output: 2

Example 2:

Input: nums = [1,3,5,6], target = 2
Output: 1

Example 3:

Input: nums = [1,3,5,6], target = 7
Output: 4

 

Constraints:

    1 <= nums.length <= 104
    -104 <= nums[i] <= 104
    nums contains distinct values sorted in ascending order.
    -104 <= target <= 104


"""

class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left=0
        right=len(nums)-1
        while left<=right:
            mid = (left+right)//2
            if nums[mid]==target:
                return mid
            elif nums[mid]<target:
                left = mid+1
            else:
                right = mid-1
        return left



"""
# LeetCode 35: Search Insert Position

### Approach: Binary Search

**Idea:** Since the array is sorted and contains distinct elements, 
use Binary Search to find the target or determine its correct insertion position.

### Algorithm
1. Initialize `left = 0` and `right = len(nums) - 1`.
2. Run a `while` loop while `left <= right`.
3. Calculate the middle index:
   `mid = (left + right) // 2`
4. Compare `nums[mid]` with `target`:
   - If equal: Return `mid`.
   - If `nums[mid] < target`: Search the right half using `left = mid + 1`.
   - If `nums[mid] > target`: Search the left half using `right = mid - 1`.
5. If the loop terminates without finding the target, return `left`.

### Example

**Input:** `nums = [1, 3, 5, 6]`, `target = 2`

| Iteration | left | right | mid | nums[mid] | Action |
|---|---:|---:|---:|---:|---|
| 1 | 0 | 3 | 1 | 3 | Search left |
| 2 | 0 | 0 | 0 | 1 | Search right |

After iteration 2:
- `left = 1`
- `right = 0`
- Loop terminates.

**Output:** `1`

### Key Points
- Binary Search works on sorted arrays.
- `left` represents the beginning of the search range.
- `right` represents the end of the search range.
- `mid` represents the middle index.
- Use `left = mid + 1` when searching right.
- Use `right = mid - 1` when searching left.
- Loop condition: `left <= right`.
- If the target isn't found, return `left`, not `mid`.
- `left` points to the correct insertion position when the search ends.

### Complexity
- **Time:** O(log n) — search space is halved each iteration.
- **Auxiliary Space:** O(1) — iterative implementation.

### Pattern to Remember
**Sorted array + O(log n) requirement → Binary Search.**

**Important distinction:**
- Exact search: Return the target's index.
- Search Insert Position: Return the target's index if found, otherwise return the final `left` position.
"""