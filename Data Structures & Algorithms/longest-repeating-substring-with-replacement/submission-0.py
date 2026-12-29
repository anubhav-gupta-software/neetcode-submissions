class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        max_len = 0
        freq = {}
        left = 0
        max_num = 0

        for i in range(len(s)):
            freq[s[i]] = freq.get(s[i], 0) + 1
            max_num = max(max_num, freq[s[i]])
            if i - left + 1 - max_num > k:
                freq[s[left]] -= 1
                left += 1  

            max_len = max(i - left + 1, max_len)
        return max_len
