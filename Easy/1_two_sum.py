"""
Problem: 1. Two Sum
Difficulty: Easy
Link: https://leetcode.com/problems/two-sum/

Description:
Given an array of integers nums and an integer target, return indices of 
the two numbers such that they add up to target.

You may assume that each input would have exactly one solution, and you 
may not use the same element twice.

You can return the answer in any order.

Example 1:
    Input: nums = [2,7,11,15], target = 9
    Output: [0,1]
    Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].

Example 2:
    Input: nums = [3,2,4], target = 6
    Output: [1,2]

Approach:
Use a hash map to store numbers we've seen and their indices. For each number,
check if (target - number) exists in the hash map. This allows us to solve
the problem in a single pass through the array.

Time Complexity: O(n) - where n is the length of the input array
Space Complexity: O(n) - for the hash map storing up to n elements
"""

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        Find two numbers in the array that add up to target.
        
        Args:
            nums: List of integers
            target: Target sum
            
        Returns:
            List containing indices of the two numbers
        """
        # Dictionary to store number -> index mapping
        seen = {}
        
        # Iterate through the array
        for i, num in enumerate(nums):
            # Calculate what number we need to reach the target
            complement = target - num
            
            # If we've seen the complement before, we found our answer
            if complement in seen:
                return [seen[complement], i]
            
            # Store this number and its index for future lookups
            seen[num] = i
        
        # No solution found (shouldn't happen based on problem constraints)
        return []
