class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        for i in range(len(nums)):
            target = -nums[i]
            l = i + 1
            r = len(nums) - 1
            if i > 0 and nums[i] == nums[i-1]:
                continue
            while l < r:
                while l < r and l != i + 1 and nums[l] == nums[l - 1]:
                    l += 1
                while l < r and r != len(nums) - 1 and nums[r] == nums[r + 1]:
                    r -= 1
                if l < r and nums[l]+nums[r] == target:
                    result.append([nums[l], nums[r], nums[i]])
                    l += 1
                    r -= 1
                elif nums[l]+nums[r] < target:
                    l += 1
                else:
                    r -= 1
        return result