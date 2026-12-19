class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        x = []
        y = []
        for num in nums:
            if num > 0:
                x.append(num)
            if num < 0:
                y.append(num)
        i = 0
        while 2 * i < len(nums):
            nums[2 * i] = x[i]
            nums[2 * i + 1] = y[i]
            i += 1
        return nums                
