class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        Z = len(nums) // 2
        c = Counter(nums)

        for x, f in c.items():
            if f > Z:
                return x 