class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l = 0
        r = 0
        s = ""
        x = min(len(word1), len(word2))
        while l < x and r < x:
            s += word1[l]
            s += word2[r]
            l += 1
            r += 1
        if len(word1) > len(word2):
            s += word1[x:]
        if len(word2) > len(word1):
            s += word2[x:]
        return s    
