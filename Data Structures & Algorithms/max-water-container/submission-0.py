class Solution:
    def maxArea(self, height: list[int]) -> int:
        max_water = 0
        i, j = 0, len(height) - 1
        while i < j:
            max_water = max(max_water, min(height[i], height[j]) * (j - i))
            if height[i] < height[j]:
                i += 1
            else:
                j -= 1
        
        return max_water