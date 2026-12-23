class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        start = 0
        end = len(nums) - 1
        while start < end - 1:
            mid = (start + end) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] > target:
                end = mid
            else:
                start = mid
        #print(start, end)
        if target <= nums[start]:
            return start
        if target <= nums[end]:
            return end
        return end + 1