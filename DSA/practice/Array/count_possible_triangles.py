#!/usr/bin/env python3




"""[Naive Approach] Checking all Triplets - O(n^3) Time and O(1) Space"""

def countTriangles(arr):
    res = 0

    # The three loops select three 
    # different values from array
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            for k in range(j + 1, len(arr)):

                # Sum of two sides is greater than the third
                if arr[i] + arr[j] > arr[k] and \
                   arr[i] + arr[k] > arr[j] and \
                   arr[k] + arr[j] > arr[i]:
                    res += 1
    return res


if __name__ == "__main__":
    arr = [4, 6, 3, 7]
    print(countTriangles(arr))