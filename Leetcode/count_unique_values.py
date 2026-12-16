"""
26. Remove Duplicates from Sorted Array
You are given an integer array nums sorted in non-decreasing order. Let k be the number of distinct elements in nums.

Your task is to:
Modify nums in-place so that its first k elements contain each distinct value exactly once, in sorted order.
Return k.
Only the first k elements of nums are checked. The remaining elements can have any value, and you do not need to change the length of the array.

Solution without 2 pointers: Time - O(n), Space - O(1)
def countUniqueValues(arr):
    if len(arr) == 0:
        return 0

    total = 1
    for i in range(1, len(arr)):
        if arr[i] != arr[i - 1]:
            total += 1

    return total


Solution with 2 pointers: Time - O(n), Space - O(1)
"""


class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 0

        for i in range(1, len(nums)):
            if nums[k] != nums[i]:
                k += 1
                nums[k] = nums[i]

        return k + 1
