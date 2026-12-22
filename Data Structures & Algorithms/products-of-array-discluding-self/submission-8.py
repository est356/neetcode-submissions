class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        rightMultiple = [1] * len(nums)
        arr = [1] * len(nums)
        result = 1
        resultR = 1
        for i in range(len(nums)-1):
            result *= nums[i]
            arr[i+1] = result
        
        for i in range(len(nums)-1):
            resultR *= nums[len(nums)-1-i]
            arr[len(nums)-2-i] *= resultR
            


        return arr