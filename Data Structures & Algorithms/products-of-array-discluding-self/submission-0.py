class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        numZeroes = 0
        for num in nums:
            if num == 0:
                numZeroes += 1
        if numZeroes > 1:
            return [0] * len(nums)
        if numZeroes == 1:
            ans = [0] * len(nums)
            total = 1
            zeroIndex = -1
            for i, num in enumerate(nums):
                if num != 0:
                    total *= num
                    ans[i] = 0
                else:
                    zeroIndex = i
            ans[zeroIndex] = int(total)
            return ans
        else:
            ans = []
            total = 1
            for i in nums:
                total *= i
            for i in nums:
                ans.append(int(total/i))
            return ans