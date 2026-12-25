class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = []

        for i in range(len(position)):
            pair.append((position[i], speed[i]))

        pair.sort(reverse=True)

        stack = []
        result = 0
        timeOne = (target-pair[0][0])/pair[0][1]
        stack.append(timeOne)
        for i in range(1, len(pair)):
            time = (target-pair[i][0])/pair[i][1]
            if time > stack[-1]:
                stack.append(time)
        return len(stack)
            
