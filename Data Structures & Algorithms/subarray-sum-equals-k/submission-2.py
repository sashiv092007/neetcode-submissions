class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        hashmap = {0:1}
        curr_sum = 0
        count = 0
        for num in nums:
            curr_sum += num
            diff = curr_sum - k
            count += hashmap.get(diff, 0)
            hashmap[curr_sum] = hashmap.get(curr_sum, 0) + 1
        return count