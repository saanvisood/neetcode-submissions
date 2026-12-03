class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 1: return 1
        
        substr_set = set()
        l = 0
        length = 0
        best_length = 0

        for r in range(len(s)):
            while s[r] in substr_set:
                substr_set.remove(s[l])
                l += 1
            
            length = (r - l) + 1
            best_length = max(best_length, length)
            substr_set.add(s[r])

        return best_length