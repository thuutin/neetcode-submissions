class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        S = sum(nums)

        SUB_SUM = S // k
        if S % k != 0:
            return False
        if max(nums) > SUB_SUM:
            return False
        group_sum = [0] * k
        nums.sort(reverse=True)

        def backtrack(i, good):
            if i >= len(nums):
                return good == k
            skip = set()
            for g in range(k):
                if group_sum[g] + nums[i] <= SUB_SUM and group_sum[g] not in skip:
                    group_sum[g] += nums[i]
                    if group_sum[g] == SUB_SUM:
                        good += 1
                    if backtrack(i + 1, good):
                        return True
                    group_sum[g] -= nums[i]
                    if group_sum[g] != SUB_SUM and group_sum[g] + nums[i] == SUB_SUM: 
                        good -= 1
                    skip.add(group_sum[g])
            return False
        return backtrack(0, 0)