class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for s in strs:  
            result += s
            result += "\n"
        return result
    def decode(self, s: str) -> List[str]:
        result = []
        word = ""
        for i in range(len(s)):
            if s[i] != "\n":
                word += s[i]
            else:
                result.append(word)
                word = ""
        return result