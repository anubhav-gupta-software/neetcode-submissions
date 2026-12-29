class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = Counter(nums)
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, freq in count.items():
            buckets[freq].append(num)

        ans = []
        for i in range(len(nums), 0, -1):
            for num in buckets[i]:
                ans.append(num)
                k -= 1
                if k == 0:
                    return ans
        
        return ans