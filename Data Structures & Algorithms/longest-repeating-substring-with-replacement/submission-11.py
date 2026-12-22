class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        map = {}
        l = 0
        r = 1
        result = 1
        map[s[l]] = map.get(s[l], 0) + 1
        while l < r and r < len(s):
            map[s[r]] = map.get(s[r], 0) + 1
            maxFreq = max(map.values())  

            while l < r and (r - l + 1) - maxFreq > k:
                map[s[l]] -= 1
                l += 1
            result = max(result, r - l + 1) 
            r += 1
        return result