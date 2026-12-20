class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}
        for word in strs:
            arr = [0] * 26
            for c in word:
                arr[ord(c)-ord('a')]+= 1
            arr = tuple(arr)
            if arr in map:
                map[arr].append(word)
            else:
                map[arr]= [word]
        result = []
        for values in map.values():
            result.append(values)
        return result
