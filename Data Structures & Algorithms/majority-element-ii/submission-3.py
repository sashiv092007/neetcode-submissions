class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        threshold = len(nums) // 3
        counts = {}
        res = []
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        for key in counts:
            if counts[key] > threshold:
                res.append(key)
        return res                
               

             
        
        
             