class Solution:
    def trap(self, height: List[int]) -> int:
        leftMax = [0] * len(height)
        rightMax = [0]* len(height)
        area = 0
        localLeftMax = height[0]
        localRightMax = height[-1]

        for i in range(len(height)):
            localLeftMax = max(localLeftMax, height[i])
            leftMax[i] = localLeftMax
            localRightMax = max(localRightMax, height[len(height) - 1 - i])
            rightMax[len(height) - 1 - i] = localRightMax
        
        for i in range(len(height)):
            area += (min(leftMax[i], rightMax[i]) - height[i])
        return area
