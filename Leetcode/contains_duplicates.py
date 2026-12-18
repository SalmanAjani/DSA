"""
217. Contains Duplicate
Given an integer array nums, return true if any value appears at least twice in the array, and return false if every element is distinct.

Solutions Time & Space Complexity:
Set => T: O(n), S: O(n)
Frequency => T: O(n), S: O(n)
Sorting + Adjacent Points => T: O(n logn), S: O(1)
"""


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return len(set(nums)) != len(nums)

        # lookup = {}
        # for val in nums:
        #     lookup[val] = lookup.get(val, 0) + 1
        # for val in lookup:
        #     if lookup[val] > 1:
        #         return True
        # return False

        # count = {}
        # for val in nums:
        #     if val in count:
        #         return True
        #     count[val] = 1
        # return False

        # nums = sorted(nums)
        # for i in range(len(nums) - 1):
        #     if nums[i] == nums[i + 1]:
        #         return True
        # return False
