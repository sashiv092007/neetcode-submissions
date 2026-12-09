class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        n = len(s)
        r = len(s) - 1
        while r < n and s[r] == " ":
            r -= 1
        l = r
        if s == "a":
            return 1    
        while l < n and s[l] != " ":
            l -= 1
        return r - l       