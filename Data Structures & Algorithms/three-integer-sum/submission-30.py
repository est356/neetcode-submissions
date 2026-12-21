class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        output = []
        nums.sort()
        for i in range(len(nums)-2):
            left = i + 1
            right = len(nums) - 1
            if i > 0 and nums[i] == nums[i -1]:
                continue
            while left < right:
                while left < right and left > i + 1 and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and right < len(nums) - 1 and nums[right] == nums[right + 1]:
                    right -= 1
                if left < right and nums[left] + nums[right] == 0 - nums[i]:
                    output.append([nums[left], nums[right], nums[i]])
                    left += 1
                    right -= 1
                elif nums[left] + nums[right] < 0 - nums[i]:
                    left+=1
                else:
                    right-=1
        return output