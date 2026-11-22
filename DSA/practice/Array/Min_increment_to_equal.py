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