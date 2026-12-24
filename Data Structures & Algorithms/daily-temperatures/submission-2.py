class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)
        if not temperatures:
            return stack
        if len(temperatures) == 1:
            return [0]
        stack.append((temperatures[0], 0))

        for i in range(1, len(temperatures)): 
            while stack and temperatures[i] > stack[-1][0]:
                val = stack.pop()
                result[val[1]] = i - val[1]
            stack.append((temperatures[i], i))
        return result
