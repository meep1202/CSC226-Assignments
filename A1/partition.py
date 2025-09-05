# partition.py
# CSC 226 - Summer 2025
# 
#
# B. Bird - 2025-05-12

import sys

# Do not change the function name or signature, since we will mark your submission by importing
# this file as a module and calling the partition function.
def partition(A):
    '''
    Determine whether the integer values in A can be partitioned into 
    two lists L and R such that sum(L) == sum(R).

    Parameters:
     A - List of integers
    Returns:
     - If a partition exists, return a pair (L, R) of lists such that every 
       element of A is in exactly one of L or R and sum(L) == sum(R)
     - If no partition exists, return None
    '''

    A.sort(reverse=True) # sort largest to smallest
    halfsum = sum(A)
    if halfsum % 2 == 1: # heuristic 1
        return None
    
    halfsum //= 2
    if A[0] > halfsum: # heuristic 2
        return None
    
    o = 0
    left = []
    sumleft = 0
    for i in range(pow(2, len(A))):
        savei = i
        left.clear()
        sumleft = 0
        while i > 0:
            if i % 2 == 1:
                left.append(A[o])
                sumleft += A[o]
                if sumleft > halfsum: # heuristic 3
                    break
            o += 1
            i = i // 2

        o = 0
        if sumleft == halfsum: # heuristic 4
            savei = pow(2, len(A)) - savei - 1
            right = []
            while savei > 0:
                if savei % 2 == 1:
                    right.append(A[o])
                o += 1
                savei = savei // 2
            return left, right
    return None

# heuristic 1: checking if sum is odd and therefore impossible to balance. Skips some sequences immediately.
# heuristic 2: checking if the largest number is greater than half the total sum. Skips some sequences immediately.
# heuristic 3: skipping iteration upon exceeding half the total sum. Skips iterations with larger starting numbers.
# heuristic 4: using one list and checking its sum against half the total sum. 