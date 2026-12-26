class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        minValue = math.inf
        while l <= r:
            mid = (l + r) // 2
            minValue = min(minValue, nums[mid])
            if nums[l] <= nums[mid] and nums[l] > nums[r]:
                l = mid + 1
            else:
                r = mid - 1
        return minValue
