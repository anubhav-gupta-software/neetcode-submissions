class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_sum = nums[0]
        max_local_sum = nums[0]
        for i in range(1, len(nums)):
            max_local_sum = max(nums[i], max_local_sum + nums[i])
            max_sum = max(max_sum, max_local_sum)

        return max_sum