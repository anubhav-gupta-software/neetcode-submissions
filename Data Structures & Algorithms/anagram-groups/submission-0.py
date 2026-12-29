class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        freq = {}
        for word in strs:
            count = [0] * 26
            for ch in word:
                count[ord(ch) - ord('a')] += 1
            key = tuple(count)
            if key in freq:
                freq[key].append(word)
            else:
                freq[key] = [word]
    
        answer = []
        for word in freq.values():
            answer.append(word)
        
        return answer
        