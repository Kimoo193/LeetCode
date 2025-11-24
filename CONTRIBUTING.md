# Contributing Guide

This guide explains how to add new LeetCode solutions to this repository.

## Adding a New Solution

1. **Choose the appropriate difficulty folder** (Easy, Medium, or Hard)

2. **Name your file** using the format: `<number>_<problem_name>.<extension>`
   - Example: `1_two_sum.py`
   - Use lowercase and underscores for problem names
   - Choose the file extension based on your programming language (`.py`, `.java`, `.cpp`, `.js`, etc.)

3. **Include problem metadata** at the top of your file:
   ```python
   """
   Problem: 1. Two Sum
   Difficulty: Easy
   Link: https://leetcode.com/problems/two-sum/
   
   Description:
   Given an array of integers nums and an integer target, return indices of 
   the two numbers such that they add up to target.
   
   Approach:
   Use a hash map to store numbers we've seen and their indices. For each number,
   check if (target - number) exists in the hash map.
   
   Time Complexity: O(n)
   Space Complexity: O(n)
   """
   ```

4. **Write your solution code** below the metadata

5. **Update the README** in the difficulty folder to list your new solution

## Code Quality

- Write clean, readable code
- Add comments for complex logic
- Include complexity analysis
- Test your solution on LeetCode before committing

## Supported Languages

You can use any programming language, but common choices include:
- Python (`.py`)
- Java (`.java`)
- C++ (`.cpp`)
- JavaScript (`.js`)
- Go (`.go`)
- TypeScript (`.ts`)

## Example Solution

```python
"""
Problem: 1. Two Sum
Difficulty: Easy
Link: https://leetcode.com/problems/two-sum/

Description:
Given an array of integers nums and an integer target, return indices of 
the two numbers such that they add up to target.

Approach:
Use a hash map to store numbers we've seen and their indices.

Time Complexity: O(n)
Space Complexity: O(n)
"""

def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []
```
