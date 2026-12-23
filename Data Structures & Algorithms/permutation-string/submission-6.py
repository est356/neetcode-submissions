class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        l = 0
        r = 1
        freq = [0] * 26
        freq2 = [0] * 26
        freq2[ord(s2[l]) - ord('a')] += 1
        for c in s1:
            freq[ord(c) - ord('a')] += 1
        if freq == freq2:
            return True
        while r < len(s2):
            
            freq2[ord(s2[r]) - ord('a')] += 1
            if r - l + 1 > len(s1):
                freq2[ord(s2[l]) - ord('a')] -= 1
                l += 1
            
            if r - l + 1 == len(s1) and freq == freq2:
                return True
            r += 1
        return False
