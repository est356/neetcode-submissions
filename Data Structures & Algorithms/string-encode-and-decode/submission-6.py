class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for s in strs:  
            result += (str(len(s)) + "#" + s)
        return result
    def decode(self, s: str) -> List[str]:
        result = []
        j = 0
        i = 0
        while i < len(s):
            if s[i] == "#":
                length = s[j:i]
                print("i:", i)
                print("j:", j)
                print("substring:", s[j:i])
                j = i + int(length) + 1
                result.append(s[i + 1:j])
                i = j
            else:
                i+=1
        return result