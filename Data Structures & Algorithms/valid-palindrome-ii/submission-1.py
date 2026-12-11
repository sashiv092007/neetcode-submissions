class Solution:
    def validPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1
        while l < r:
            if s[l] != s[r]:
                skL = s[l + 1 : r + 1]
                skR = s[l : r]
                return skL == skL[::-1] or skR == skR[::-1]
            l, r = l + 1, r - 1
        return True        