class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        hashmap = {}
        for num in nums:
            hashmap[num] = hashmap.get(num, 0) + 1
        res = []
        for i in range(len(nums)):
            hashmap[nums[i]] -= 1
            if i and nums[i] == nums[i - 1]:
                continue
            for j in range(i + 1, len(nums)):
                hashmap[nums[j]] -= 1
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                target = -(nums[i] + nums[j])
                if hashmap.get(target, 0) > 0:
                    res.append([nums[i], nums[j], target])
            for j in range(i + 1, len(nums)):
                hashmap[nums[j]] += 1
        return res                   
