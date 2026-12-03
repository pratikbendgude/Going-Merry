#!/usr/bin/env python3

"""27. Remove Element
Given an integer array nums and an integer val, remove all occurrences of val in nums in-place. 
The order of the elements may be changed. 
Then return the number of elements in nums which are not equal to val.

Consider the number of elements in nums which are not equal to val be k, to get accepted, 
you need to do the following things:

    Change the array nums such that the first k elements of nums contain the elements which are not equal to val.
    The remaining elements of nums are not important as well as the size of nums.
    Return k.

"""

class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k=0
        for i in nums:
            if i==val:
                continue
            else:
                nums[k]=i
                k+=1
        
        return k


"""
# LeetCode 27: Remove Element

### Approach: Two Pointers (Overwrite)

**Idea:** Traverse the array and overwrite elements equal to `val` with valid elements. 
Keep track of the number of valid elements using `k`.

### Algorithm
1. Initialize `k = 0` to track the position for the next valid element.
2. Traverse the array using a `for` loop.
3. If the current element equals `val`, skip it.
4. Otherwise:
   - Place the current element at `nums[k]`.
   - Increment `k`.
5. Return `k`.

### Example

**Input:** `nums = [0,1,2,2,3,0,4,2]`, `val = 2`

| Current element | Action | Array |
|---|---|---|
| 0 | Keep at index 0 | `[0,1,2,2,3,0,4,2]` |
| 1 | Keep at index 1 | `[0,1,2,2,3,0,4,2]` |
| 2 | Skip | No change |
| 2 | Skip | No change |
| 3 | Place at index 2 | `[0,1,3,2,3,0,4,2]` |
| 0 | Place at index 3 | `[0,1,3,0,3,0,4,2]` |
| 4 | Place at index 4 | `[0,1,3,0,4,0,4,2]` |
| 
"""