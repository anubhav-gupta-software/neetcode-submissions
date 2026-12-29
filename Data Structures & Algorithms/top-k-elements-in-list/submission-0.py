import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = Counter(nums)
        l = [(-freq, number) for number, freq in count.items()]
        heapq.heapify(l)
        ans = []
        for i in range(k):
            ans.append(heapq.heappop(l)[1])
        return ans