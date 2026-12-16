"""
643. Maximum Average Subarray I
You are given an integer array nums consisting of n elements, and an integer k.

Find a contiguous subarray whose length is equal to k that has the maximum average value and return this value. Any answer with a calculation error less than 10-5 will be accepted.

Complexity:
Time - O(n)
Space - O(1)
"""


class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        maxSum = 0

        for i in range(k):
            maxSum += nums[i]

        tempSum = maxSum

        for i in range(k, len(nums)):
            tempSum += nums[i] - nums[i - k]
            maxSum = max(tempSum, maxSum)

        return maxSum / k
