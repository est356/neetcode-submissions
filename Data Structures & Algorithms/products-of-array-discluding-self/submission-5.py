class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = 1
        zero = False
        arr = [0] * len(nums)
        for num in nums:
            if num != 0 or zero:
                result *= num
            else:
                zero = True
        
        for i in range(len(nums)):
            if zero:
                if nums[i] != 0:
                    arr[i] = 0
                else:
                    arr[i] = result
            else:
                arr[i] = int(result / nums[i])
        return arr