class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        leftMultiple = [1] * len(nums)
        rightMultiple = [1] * len(nums)
        arr = [0] * len(nums)
        result = 1
        resultR = 1
        for i in range(len(nums)-1):
            result *= nums[i]
            leftMultiple[i+1] = result
        
        for i in range(len(nums)-1):
            resultR *= nums[len(nums)-1-i]
            rightMultiple[len(nums)-2-i] = resultR
            
        for i in range(len(nums)):
            arr[i] = leftMultiple[i] * rightMultiple[i]

        return arr