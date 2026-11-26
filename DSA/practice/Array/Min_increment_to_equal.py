#!/usr/bin/env python3



"""[Naive Approach] Try Every Element as the Target - O(n^2) Time and O(1) Space"""

def minOps(arr, k):
    ans = float("inf")

    for target in arr:
        operations = 0
        valid = True

        for x in arr:
            if x > target or (target - x) % k != 0:
                valid = False
                break

            operations += (target - x) // k

        if valid:
            ans = min(ans, operations)

    return -1 if ans == float("inf") else ans


if __name__ == "__main__":
    arr = [4, 4, 4, 2]
    k = 2

    print(minOps(arr, k))


"""[Expected Approach] Make Every Element Equal to the Maximum - O(n) Time and O(1) Space
    The idea is to make every element equal to the maximum element of the array. Since we are only allowed to increment elements, no element can be reduced, so the final value cannot be smaller than the current maximum. 

    Find the maximum element in the array.
    Traverse the array.
    For each element, check whether the difference between the maximum element and the current element is divisible by k.
    If any difference is not divisible by k, return -1.
    Otherwise, add the required operations for the current element.
    Return the total number of operations
"""

def minOps(arr, k):
    maxVal = max(arr)
    operations = 0

    for x in arr:
        if (maxVal - x) % k != 0:
            return -1

        operations += (maxVal - x) // k

    return operations


if __name__ == "__main__":
    arr = [4, 4, 4, 2]
    k = 2

    print(minOps(arr, k))