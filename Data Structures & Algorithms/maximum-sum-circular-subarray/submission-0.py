class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        pre = [nums[0]]
        max_pre = pre[:]
        suf = [nums[-1]]
        max_sum = nums[0]
        max_trailing_sum = nums[0]
        for i in range(1, len(nums)):
            max_trailing_sum = max(max_trailing_sum + nums[i], nums[i])
            max_sum = max(max_sum, max_trailing_sum)
            pre.append(pre[-1] + nums[i])
            max_pre.append(max(max_pre[-1], pre[-1]))
        for i in range(len(nums) - 2, -1, -1):
            suf.append(suf[-1] + nums[i])
        suf.reverse()
        max_suff = suf[-1]
        #print(max_sum)
        #print(pre)
        
        #print(max_pre)
        #print(suf)
        
        for i in range(len(nums) - 1, 0, -1):
            left = len(nums) - i
            max_suff = max(max_suff, suf[i])
            right = len(nums) - left
            max_sum = max(max_sum, max_pre[right - 1] + max_suff)
        return max_sum


            