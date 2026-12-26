class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            pivot = (l + r) // 2
            if nums[pivot] == target:
                return pivot
            elif nums[l] <= nums[pivot] and nums[l] > nums[r]:
                l = pivot + 1
            else:
                r = pivot - 1
        print(pivot)
        def binarySearch(l: int, r: int) -> int:
            while l <= r:
                mid = (l + r) // 2
                if nums[mid] == target:
                    return mid
                elif nums[mid] > target:
                    r = mid - 1
                else:
                    l = mid + 1
            
            return -1

        if binarySearch(0, pivot) != -1:
            return binarySearch(0, pivot)
        else:
            return binarySearch(pivot, len(nums) - 1)
