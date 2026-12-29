class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        ch_ind = {}
        max_len = 0
        for i, ch in enumerate(s):
            if ch in ch_ind:
                left = max(left, ch_ind[ch] + 1)
                       
            ch_ind[ch] = i
            max_len = max(max_len, i - left + 1)
        return max_len