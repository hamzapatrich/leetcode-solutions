from typing import List
"""
    desc : Given an array of integers nums and an integer target, 
        return indices of the two numbers such that they add up to target.

        You may assume that each input would have exactly one solution,
    and you may not use the same element twice.
"""

def twoSum(nums: List[int], target: int) -> List[int]:
    """
    Find indices of two numbers in nums that add up to target.

    Args:
        nums (List[int]): List of integers.
        target (int): Target sum.

    Returns:
        List[int]: Indices of the two numbers.

    Complexity:
        Time: O(n)
        Space: O(n)
    """
    seen = {} #map index to value
    for index ,num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement],index]
        seen[num] = index
    return []