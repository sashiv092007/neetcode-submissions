class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        sum2 = 0
        n = len(nums)
        sum1 = (n * (n + 1)) / 2
        for i in nums:
            sum2 += i
        return int(sum1 - sum2)       
