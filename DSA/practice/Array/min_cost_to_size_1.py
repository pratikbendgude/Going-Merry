#!/usr/bin/env python3

"""[Naive Approach] Simulate Every Possible Choice - O(n!) Time and O(n^2) Space"""


def cost(arr):
    
    # Base case: if array size is 1 or less, no operations needed
    if len(arr) <= 1:
        return 0

    n = len(arr)
    minTotalCost = int(1e9)

    # Try all possible pairs (i, j)
    for i in range(n):
        for j in range(i + 1, n):
            
            # Cost of operation is the smaller of the two elements
            opCost = min(arr[i], arr[j])
            
            # Remove the larger element
            removeIdx = i if arr[i] >= arr[j] else j

            # Create the new array for the next step
            next_a = [arr[k] for k in range(n) if k != removeIdx]

            # Recurse and find total cost for this choice
            totalCost = opCost + cost(next_a)
            minTotalCost = min(minTotalCost, totalCost)

    return minTotalCost


# Driver code
if __name__ == "__main__":
    a = [4, 3, 2]
    print(cost(a))



"""[Expected Approach] Greedy Approach - Time O(n) and Space O(1)

    The idea is to always pick the minimum value as part of the pair and remove larger value. 
    This minimizes cost of reducing array to size 1.
"""

# Function to check if two arrays are disjoint
def cost(arr: list[int]) -> int:
    n = len(arr)

    # Minimum cost is n-1 multiplied with minimum element.
    return ((n - 1) * min(arr))


# driver code
if __name__ == "__main__":
    arr = [ 4, 3, 2 ]
    print(cost(arr))