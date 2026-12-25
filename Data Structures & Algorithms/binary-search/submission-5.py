class Solution:
    def search(self, nums: List[int], target: int) -> int:
        return self.binarySearch(nums, target, 0, len(nums)-1)
        
    def binarySearch(self, nums: List[int], target: int, left: int, right: int):
        mid = int((left + right) / 2)
        if left > right:
            return -1
        if nums[mid] == target:
            return mid
        elif nums[mid] > target:
            return self.binarySearch(nums, target, 0,mid - 1)
        else:
            return self.binarySearch(nums, target, mid+1, right)