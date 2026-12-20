class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        area = 0
        while left < right:
            localArea = min(heights[left], heights[right]) * (right - left)
            if localArea > area:
                area = localArea
            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1

        return area