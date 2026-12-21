class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            l = i + 1
            r = len(nums) - 1
            while l < r:

                target = 0 - nums[i]

                while l < r and l > i + 1 and nums[l] == nums[l-1]:
                    l += 1
                while l < r and r < len(nums) - 1 and nums[r] == nums[r+1]:
                    r -= 1

                if nums[l] + nums[r] < target:
                    l+=1
                elif nums[l] + nums[r] > target:
                    r -= 1
                elif l < r:
                    result.append([nums[l], nums[r], nums[i]])

                    l += 1
                    r -= 1
        return result
