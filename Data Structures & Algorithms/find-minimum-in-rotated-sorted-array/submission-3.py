class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1
        minVal = math.inf
        
        while l <= r:
            mid = (l + r) // 2
            minVal = min(minVal, nums[mid])
            if nums[l] <= nums[mid] and nums[l] > nums[r]:
                l = mid + 1
            else:
                r = mid - 1
        return minVal