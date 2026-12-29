class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        values = {}
        for i in range(len(nums)):
            required = target - nums[i]
            if required in values:
                return [values[required], i]
            values[nums[i]] = i
