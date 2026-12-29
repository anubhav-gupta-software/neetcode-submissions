class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        dup = set()
        for num in nums:
            if num in dup:
                return True
            dup.add(num)
        
        return False