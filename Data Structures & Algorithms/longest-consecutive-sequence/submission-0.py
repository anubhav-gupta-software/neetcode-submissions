class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        count = set(nums)
        max_count = 0
        for num in count:
            if num - 1 in count:
                continue
            local_count = 1
            new_num = num + 1
            while new_num in count:
                new_num += 1
                local_count += 1
            max_count = max(max_count, local_count)
        return max_count