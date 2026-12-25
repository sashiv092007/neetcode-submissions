class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        maxx = 0
        hashmap = {}
        for r in range(len(s)):
            curr = s[r]
            if curr in hashmap and hashmap[curr] >= left:
                left = hashmap[curr] + 1
            hashmap[curr] = r
            curr_element = r - left + 1
            maxx = max(maxx, curr_element)
        return maxx         
        